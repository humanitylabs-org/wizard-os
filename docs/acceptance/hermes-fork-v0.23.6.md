# Hermes v0.23.6 built in the WizardOS fork: acceptance (17 Dec 2026)

The fork build record for the Hermes pin WizardOS ships today ([wizard-os#726](https://github.com/humanitylabs-org/wizard-os/issues/726),
DECISIONS #120: the fork is plain upstream, built in `humanitylabs-org/hermes-agent` only so the build and its
provenance are ours). It is the `test_record` of `releases/candidates/<base>-hermes-fork.<n>.json`. Nothing installs
it: the shared Hermes lock still pins the official image.

| | |
|---|---|
| Upstream | `v0.23.6`, commit `a6d60eda2aa6d0bf59189a79647ca8e35600a141` (the tag the Hermes lock pins since 9 Dec, [hermes-v0.23.6.md](hermes-v0.23.6.md)) |
| Fork | `humanitylabs-org/hermes-agent` `main` holds that commit (merge commit, [hermes-agent#2](https://github.com/humanitylabs-org/hermes-agent/pull/2)); no Wizard edits |
| Fork image | `ghcr.io/humanitylabs-org/hermes-agent:sha-a6d60eda2aa6d0bf59189a79647ca8e35600a141` at `sha256:bd3eeb4d358df073f5b20b3763e06eedf6229ec6fcbf8cecdd99d7a59d3d1b5a`, public |
| Built by | [run 50112790237](https://github.com/humanitylabs-org/hermes-agent/actions/runs/50112790237) of the fork's `wizard-image.yml` (= `tools/hermes-fork/image.yml`), linux/amd64 and linux/arm64 on native runners |
| Provenance | `org.opencontainers.image.revision` = `a6d60eda…` on both architectures (`docker buildx imagetools inspect`); install stamp `baseVersion`/`displayVersion` `0.23.6`, distance 0, the same identity as the official image's stamp |
| Compared with | the official `docker.io/nousresearch/hermes-agent:v0.23.6` at `sha256:0baca7f8…` (the lock's `hermes.image`) |

## Acceptance: the seven stable checks

Run on the builder machine (x86_64, Docker) on 17 Dec with `tools/acceptance/hermes/check.py` at this commit, the
same way [hermes-v0.23.6.md](hermes-v0.23.6.md) was made. Local changes only: the data folder comes from `HS_ROOT`
instead of `/var/lib/hermes-stable`, no `chown` (the runner already is uid 1000), and the container, network and
port names carry `726` so they don't collide with other runs on the machine. The box starts on the official
v0.23.6 image, updates to the fork image, runs the checks, and rolls back. Agent Service and shell are the ones in
release 0.3.852 (`3ba46327…`, `9bcea9a0…`); the model is the deterministic `fake_model.py`.

**Result: all seven pass.**

| Check | Result | What happened |
|---|---|---|
| A thread sends and receives | PASS | `ECHO t1`; the thread reads back through the Agent Service. |
| A helper's result comes back to the thread that started it | PASS | Background helper; its result landed in the parent thread and the parent replied `PARENT-SAW CHILD-RESULT h1`. |
| Markdown replies render | PASS | Stored verbatim; the shell's `chat-kit.js` rendered heading, bold, list, code, table, link. |
| A long conversation keeps its reasoning after compaction | PASS | Compacted twice, used by the model from the next ordinary turn on; the recall turn reached alpha, bravo, charlie only through the summary. |
| The database is intact before and after a restart | PASS | `integrity_check` ok before and after; 6 sessions / 76 messages before and after. |
| A scheduled job fires | PASS | `every 1m` job's model call arrived 109 s after creation. |
| An update followed by a rollback both work, with history intact | PASS | official v0.23.6 → fork v0.23.6 → official v0.23.6 over the same data: integrity ok, the seed thread and the thread written on the fork image read back identically. |

Files: [`hermes-fork-v0.23.6/results.json`](hermes-fork-v0.23.6/results.json), [`run.log`](hermes-fork-v0.23.6/run.log).

## Found on the way: the version stamp

The first fork build ([run 50107935624](https://github.com/humanitylabs-org/hermes-agent/actions/runs/50107935624),
`sha256:ef3801aa…`) also passed all seven checks, but Hermes reported itself as `vgit.a6d60ed` instead of `v0.23.6`:
the workflow wrote the install stamp without the release version that upstream's own `docker.yml` passes. The
workflow now stamps `--base-version/--display-version <tag> --distance 0` ([hermes-agent#3](https://github.com/humanitylabs-org/hermes-agent/pull/3)),
and the image above was rebuilt with it. The tag `sha-a6d60eda…` now names the rebuilt digest; pin by digest.

## Rollback

The candidate's rollback is the official v0.23.6 image the lock pins today (the last check above rolled back to it
over the same data with history intact). The v0.23.3 fork build (`sha-caafe538…`, [run 46451944359](https://github.com/humanitylabs-org/hermes-agent/actions/runs/46451944359),
built before the stamp fix) stays in the package as the older pin's fork build.
