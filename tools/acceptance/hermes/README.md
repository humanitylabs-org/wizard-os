# Hermes stable-candidate test

Step 2 of [`docs/HERMES_STABLE.md`](../../../docs/HERMES_STABLE.md): before an upstream Hermes release reaches Wizard boxes, it runs on a fresh VM on Thales behind the Agent Service and has to pass the Wizard stable checks. The records live in [`docs/acceptance/hermes-<tag>.md`](../../../docs/acceptance/).

```sh
# on Thales, from a checkout of this folder
WIZARD_WORK_ROOT=<Thales work disk> python3 locked.py \
  nousresearch/hermes-agent@sha256:<candidate digest> \
  nousresearch/hermes-agent@sha256:<digest pinned in releases/<stable>.json>
```

With the owner's real routes and a pros and cons note (both kept under the work disk, never in this repo):

```sh
ROUTES=<work disk>/hermes-stable/routes.json PROS_CONS=<work disk>/hermes-stable/pros-cons-<tag>.md \
WIZARD_WORK_ROOT=<Thales work disk> python3 locked.py <candidate image@digest> <current pin image@digest>
```

The first argument is the image under test. The second is the image the box starts on before it updates to the candidate, and the one it rolls back to at the end; pass the same digest twice to record the version pinned today. `locked.py` waits for Thales' shared heavy-work lock (`AndroidBuilds/worker.lock`), which the Android and VM lanes also take; `run.sh` runs without it.

## What one run does

1. Fetches every image on the Thales host and checks each blob against its digest (`fetch_image.py`), then loads them into the VM. GHCR downloads fail inside the vz guest with TLS "bad record MAC", and side-loading keeps the run pinned to exact digests either way.
2. Creates a fresh Lima VM (`lima.yaml`: Ubuntu 24.04 arm64, 4 CPU, 6 GiB, Docker) and deletes it afterwards (`KEEP_VM=1` keeps it).
3. Inside the VM, `check.py` starts (with `HS_ROOT` set, it keeps its data there instead of `/var/lib/hermes-stable`, so it also runs on any Linux machine with Docker):
   - stock Hermes from the official image, unmodified, in gateway mode with its API server on, a per-run random API key, and `/opt/data` on the VM disk;
   - the pinned Wizard Agent Service in front of it, the way a box runs it;
   - `fake_model.py`, a deterministic OpenAI-compatible model registered as a Hermes `custom` provider. Its replies are driven by markers in the prompt (`HS-ECHO`, `HS-DELEGATE`, `HS-FACT`, `HS-FILL`, `HS-RECALL`, `HS-MARKDOWN`, `HS-CRON`, `HS-REMEMBER`, `HS-MCP`), so every Hermes code path runs for real with no account or paid inference;
   - the installed apps: the default apps of the For everyone release (`default_apps.py`, or `APPS=id,id`), each played by `fake_model.py` as an MCP server at `/mcp/<app id>` with one tool, `hs_ping`. They are listed in the Agent Service's `apps.json` and reach Hermes the way they do on a box: through the Agent Service's one `wizard` MCP gateway (`mcp_servers.wizard` in `config.yaml`, its token in `.env` as `WIZARD_MCP_TOKEN`, [AGENT_BRIDGE](../../../spec/AGENT_BRIDGE.md)).
4. Creates a seed thread on the starting image and saves a memory through Hermes' own `memory` tool, measures one fresh-thread turn, updates to the candidate, and runs the checks through the Agent Service routes the shell uses (`/wizard/hermes/api/sessions`, `/wizard/hermes/v1/runs`, the shell's message read with `include_compacted=true&view=wizard`).
5. Writes `results.json`, `RECEIPT.md` (`receipt.py`), `run.log` and `evidence/` under `$WORK/runs/<UTC stamp>/` (default `WORK=$WIZARD_WORK_ROOT/wizard-os/hermes-stable`). The candidate passes only when every check passes; a check that could not run is NOT RUN and counts as not passed.

The receipt opens with **For WizardOS: pros and cons**: the text of `PROS_CONS` (what this release brings owners and what it risks or costs them, in plain words), followed by the measured cost per turn. Without `PROS_CONS` it opens with a stub, and `tools/tests/test_hermes_acceptance_checks.py` refuses any new `docs/acceptance/hermes-*.md` whose note is missing or still the stub.

## The checks

| Check | How it is judged |
|---|---|
| A thread sends and receives | One turn through the Agent Service completes and the thread reads back both messages. |
| A helper's result comes back to the thread that started it | The model calls `delegate_task`; the helper's own model call happens; its result lands in the parent thread and the parent's next reply uses it. On stock Hermes the helper runs in the background and the Agent Service's follow-through starts that next turn. |
| Markdown replies render | A reply with a heading, bold text, a list, a code block, a table and a link is stored verbatim and rendered by the shell's own `web/core/chat-kit.js`, copied out of the pinned wizard-ux image. |
| A long conversation keeps its reasoning after compaction | Three facts are stated early, buried under ordinary turns and one very long reply. Hermes must compact, and once the compacted history reaches the model (up to three ordinary turns later: v0.21.5 uses it on the next turn, v0.22 and later one turn after that, see [`hermes-fork-v0.22.7-compaction.md`](../../../docs/acceptance/hermes-fork-v0.22.7-compaction.md)) the facts must reach the model only through the summary and the model must recall all three. How many turns it took is reported as an observation. Whether the shell can still scroll back to the compacted turns is reported beside it as an observation. |
| The database is intact before and after a restart | `state.db` is copied with SQLite's online-backup API before and after `docker restart`; both copies pass `PRAGMA integrity_check`, no rows are lost, and the first thread reads back identically and takes a new turn. |
| A scheduled job fires | `hermes cron create "every 1m"` inside the container; the job's model call has to arrive within four minutes. |
| Every installed app's MCP tools load | For each installed app, one turn on the candidate asks the model to call that app's `hs_ping`; the call goes through Hermes' MCP client (directly, or through Hermes' `tool_call` bridge when Hermes defers MCP tools behind `tool_search`) and the Agent Service's gateway to the app, and the app's `PONG <app>` has to come back into the thread. `hermes mcp test wizard` is kept as evidence. |
| A real chat works on each Claude and each ChatGPT route | Needs the owner's logins, so it runs only with `ROUTES` (below). On the candidate, each route gets a new thread on its provider and model and has to answer `HS-ROUTE-OK`. There must be at least one Claude and one ChatGPT route. Without `ROUTES` the check is NOT RUN and the candidate does not pass. |
| Cost per turn stays close to today's pin | The same fresh-thread turn is sent on today's pin (before the update) and on the candidate; the prompt tokens of the agent's model call (the system prompt, the tool schemas and the turn, about four characters per token, as `fake_model.py` reports them to Hermes) may grow at most 25% (`COST_MAX_RATIO`). The system prompt size, tool count and schema size are reported beside it. |
| An update followed by a rollback both work, with history intact | The seed thread from before the update reads back identically on the candidate; after recreating the container on the starting image, the seed thread and a thread written on the candidate both read back identically and take a new turn. |
| Sessions and memory survive the update and the rollback | The memory saved on today's pin through Hermes' `memory` tool is still in `memories/` and reaches the model in a brand-new thread on the candidate and again after the rollback; every thread listed before the update is still listed on the candidate, and every one listed there is still listed after the rollback. |

The MCP, route, cost and sessions-and-memory checks came from Oscar's 22 Dec proposal and are part of this one test ([wizard-os#1817](https://github.com/humanitylabs-org/wizard-os/issues/1817)).

## The owner's routes (`ROUTES`)

A JSON file on Thales (never in this repo, never copied into `evidence/`; only route names, providers, models, replies and usage are recorded):

```json
{"routes": [
  {"name": "Claude", "kind": "claude", "provider": "<Hermes provider id>", "model": "<model id>",
   "env": {"<NAME>": "<value>"}, "mounts": [{"host": "<login folder>", "container": "/claude"}]},
  {"name": "ChatGPT", "kind": "chatgpt", "provider": "openai-codex", "model": "<model id>",
   "files": [{"host": "<login file>", "data": "<path inside the Hermes data folder>"}]}
]}
```

`env` and `mounts` are added to the candidate's container for the route check only; `files` are copied into the Hermes data folder and removed again afterwards (a file already there is left alone). The route chats send one synthetic line, no personal data. A route with `"provider": "custom", "model": "hs-fake"` is answered by `fake_model.py`, which dry-runs this plumbing without any login; `evidence/route-chats.json` records which env names and mounts were present in the container and that the copied files were removed.

The update and rollback swap the container image over the same data directory and keep `config.yaml`, which is what the `hermes-agent` app does on a box. They do not exercise the alongside updater (`HERMES_STABLE.md` step 4).

## Files

- `run.sh`: host side (fetch images, fresh VM, checks, receipt).
- `locked.py`: runs `run.sh` under Thales' shared heavy-work lock.
- `check.py`: the in-VM checks and the judge.
- `receipt.py`: `RECEIPT.md`, opening with the pros and cons note.
- `default_apps.py`: the installed apps the run plays (the For everyone release's default apps).
- `fake_model.py`: the deterministic model, and the installed apps' MCP servers.
- `fetch_image.py`: digest-verified registry fetch into a `docker load` archive.
- `lima.yaml`, `render_lima.py`: the VM, as in `tools/acceptance/router/`.
- `pull.sh`: retrying `docker pull` for registries the guest can reach.
