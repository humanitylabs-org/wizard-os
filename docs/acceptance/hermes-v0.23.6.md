# Hermes v0.23.6 (wizard1): acceptance, bug review and rollback (9 Dec 2026)

Evidence for the Hermes lock promotion asked for in
[wizard-app-manager#1235](https://github.com/humanitylabs-org/wizard-app-manager/issues/1235) (spec/HERMES_LOCK.md
steps 1 to 4). This file is the `acceptance`, `bug_review` and `rollback` evidence of that promotion record.

| | |
|---|---|
| Upstream | `v0.23.6`, commit `a6d60eda2aa6d0bf59189a79647ca8e35600a141`, published 2026-12-02T05:35:59Z |
| Official image | `docker.io/nousresearch/hermes-agent:v0.23.6` at `sha256:0baca7f8fc79c3cac0b06d3537e8d2e98b5ee1283f2d7d73a763d42cabfa579b` |
| Wizard image (what boxes run) | `ghcr.io/humanitylabs-org/hermes-agent:v0.23.6-wizard1@sha256:950e283a56a76cc5084f73b5c2b6691114db7dc95fa8ba185b2e3f526cd4389b`, built from wizard-app-store `images/hermes-agent` at `641c6807` (wizard-app-store#96): official image + the Claude subscription plugin 0.4.1 + the holographic memory plugin 0.33.4 (the version v0.23.6's own catalog pins) built in |
| Agent recipe | `oscarhenrycollins/hermes-agent` commit `e66a6afc5cda82770ba41ec44e1b695d2fc1bb84` (index version `0.23.6-wizard1`, `tipi_version` 10) |
| Replaces | `v0.23.3`, Wizard image `sha256:40d7c4d1…`, recipe `63df40f0` (`0.23.3-wizard3`) |
| Why | On v0.23.3 the gateway's startup sweep for retained API images reads every transcript row on the event loop. On a multi-GB `state.db` the loop misses 3 liveness probes and the watchdog exits 75, again on every restart: Robert's box restart-looped for 4.5 hours after an update. v0.23.6 carries upstream `f8ed14aaa9` ("run the startup API image sweep off the event loop"). |
| Owner approval | James, [2 Dec](https://github.com/humanitylabs-org/wizard-app-manager/issues/1235#issuecomment-7335901969): option A, move the pin to the first upstream release carrying `f8ed14aaa9` through the usual candidate and acceptance run; [go on 9 Dec](https://github.com/humanitylabs-org/wizard-app-manager/issues/1235#issuecomment-7548682125) once the 7-day gate passed (approval date 2026-12-09T10:54:55Z) |

## The bug this fixes, reproduced

On the builder machine (2 Dec, [details](https://github.com/humanitylabs-org/wizard-app-manager/issues/1235#issuecomment-7338091717)):
a Hermes home with a 5.7 GB `state.db` holding 575,000 messages (Robert's box had 575,000 in 5.9 GB) plus 20
retained API images nobody holds, watchdog on at its defaults.

| Engine | Result |
|---|---|
| v0.23.3-wizard3 (what boxes run) | exit 75 every ~2m15s, `/health` never answered in 7 min, the media check never finished; the watchdog's stack shows `collect_unheld_api_images` → `history_mentions` on the main loop |
| v0.23.6-wizard1 | healthy after 58 s, up for 9 min with 0 watchdog exits; the media check finished in the background after 346 s (all 20 unheld images collected) |
| official v0.23.6 | same as wizard1 |

## Acceptance: the seven stable checks

Run on the builder machine (x86_64) on 9 Dec with `tools/acceptance/hermes/check.py` at wizard-os main, two local
changes only: the data folder comes from `HS_ROOT` instead of `/var/lib/hermes-stable`, and the `chown` is skipped
because the runner already is uid 1000. The box starts on today's Wizard image (v0.23.3-wizard3, `40d7c4d1…`),
updates to the candidate (`950e283a…`), runs the checks, and rolls back. Agent Service and shell are the ones in
release 0.3.727 (`88b29e36…`, `bf35d154…`); the model is the deterministic `fake_model.py`.

**Result: all seven pass.**

| Check | Result | What happened |
|---|---|---|
| A thread sends and receives | PASS | `ECHO t1`; the thread reads back through the Agent Service. |
| A helper's result comes back to the thread that started it | PASS | Background helper; its result landed in the parent thread and the parent replied `PARENT-SAW CHILD-RESULT h1`. |
| Markdown replies render | PASS | Stored verbatim; the shell's `chat-kit.js` rendered heading, bold, list, code, table, link. |
| A long conversation keeps its reasoning after compaction | PASS | Compacted twice, used by the model from the next ordinary turn on; the recall turn reached alpha, bravo, charlie only through the summary. |
| The database is intact before and after a restart | PASS | `integrity_check` ok before and after; 6 sessions / 76 messages before and after. |
| A scheduled job fires | PASS | `every 1m` job's model call arrived 110 s after creation. |
| An update followed by a rollback both work, with history intact | PASS | v0.23.3 → v0.23.6 → v0.23.3 over the same data: integrity ok, the seed thread and the thread written on v0.23.6 read back identically. |

Files: [`hermes-v0.23.6/results.json`](hermes-v0.23.6/results.json), [`run.log`](hermes-v0.23.6/run.log).

## Canary

No owner box runs v0.23.6 yet. The canary evidence is the reproduction above (the failing case of this promotion,
held on the candidate for 9 minutes with 0 watchdog exits). For testers gets the release cut on this lock first and
For everyone only after it has soaked 72 h, so the tester Wizards are the canary cohort.

## Bug review

Read on 9 Dec 2026: upstream `NousResearch/hermes-agent` issues mentioning v0.23.6 opened since its publication
(2 Dec), filtered to session, database, gateway, compaction, history, API server, cron and delegation, leaving out
desktop/mobile/Windows/chat-platform reports Wizard does not run. Nothing found is a data-loss or history regression
of the v0.23.6 release on the paths a Wizard uses. Reports worth knowing:

- [#165687](https://github.com/NousResearch/hermes-agent/issues/165687): one profile's `state.db` corrupted ~35 min
  after `hermes update` with several async subagents running, on a multiplexed gateway (5 profiles in one process)
  running upstream `main` (v0.23.6+3767), not the v0.23.6 tag. Wizard runs one profile per container on the tag.
  Keep private backups before the move (Rollback below).
- [#165309](https://github.com/NousResearch/hermes-agent/issues/165309): hosted rooms take the writer lock every
  0.25 s; Wizard does not use hosted rooms.
- [#163316](https://github.com/NousResearch/hermes-agent/issues/163316): `hermes update` 0.22.5 → 0.23.6 on a host
  install refuses a left-core plugin; Wizard boxes move by image, not `hermes update`.
- [#164845](https://github.com/NousResearch/hermes-agent/issues/164845): version display still shows the 2026.9.24
  date (cosmetic; the checks above see the same string).

## Rollback

- **One box:** the update check above rolled v0.23.6 back to the v0.23.3-wizard3 Wizard image over the same data with
  history intact. On a box that is: put the `hermes-agent` app back on recipe `63df40f0` (image
  `ghcr.io/humanitylabs-org/hermes-agent@sha256:40d7c4d1b7d3eb79457e59a66ec982931f2ce4b451050d0689626b9bfc7ed9fe`)
  with the same app data, after a private backup of `state.db`. A box with a multi-GB history should then keep the
  watchdog's strike count high or expect the startup loop this promotion fixes.
- **The fleet:** revert the lock to the v0.23.3-wizard3 block as its own reviewed promotion and cut a release with
  it (spec/HERMES_LOCK.md, Rollback). That stops new installs and updates taking v0.23.6; it does not downgrade boxes
  already on it.
- Never restore an old `state.db` over newer writes.

## Promotion record (landed 9 Dec 2026)

`releases/hermes-lock.json`: state `approved`, `hermes` v0.23.6 (`a6d60eda`, official image `sha256:0baca7f8…`,
rollback v0.23.3), recipe `e66a6afc` (`0.23.6-wizard1`), runtime image `sha256:950e283a…`, promotion
`hermes-v0.23.6-wizard1` (published 2026-12-02T05:35:59Z, approved 2026-12-09T10:54:55Z).

The lock keeps the pin it replaced first in `previous`: v0.23.3 with recipe `63df40f0` (For everyone's 0.3.727 until
a v0.23.6 release has soaked 72 h), then the two older v2026.9.24 entries unchanged. Byte-identical copies in App
Manager (`wam/hermes-lock.json`, `releases/hermes-lock.json`) and Agent Service (`ops/agent-runtime/hermes-lock.json`);
the release train then cuts the For testers release that moves App Manager, Agent Service, the `hermes` block and the
agent slot together.
