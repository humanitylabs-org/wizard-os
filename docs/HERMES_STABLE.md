# Wizard stable: which Hermes version every Wizard box runs

**Status:** direction approved by James on 21 Oct 2026 (DECISIONS #74); on 15 Nov 2026 James decided that WizardOS maintains its own Hermes fork and Hermes never updates automatically (DECISIONS #116, which replaces DECISIONS #74's "never a fork"). On 23 Dec 2026 James handed the go and the final yes on every Hermes version bump to Miguel or Jan, either one (DECISIONS #123, [wizard-os#1817](https://github.com/humanitylabs-org/wizard-os/issues/1817)); James is no longer asked at any step.
**Owner:** the builder (`wizardos-builder[bot]`): the fork build, the acceptance run, the candidate record and the pin bump. **Deciders:** Miguel (`mistermizel`) or Jan (`JanMesaric`). The `hermes-agent` app repo owner reviews the image change in step 5.

**Shared lock implementation:** [contract](../spec/HERMES_LOCK.md) and
[baseline/discovery evidence](HERMES_LOCK_EVIDENCE.md). This freezes the existing
exact September pin; it does not declare the latest release safe or authorize a
downgrade of alongside installations. Hermes automatic changes stay paused,
independently of unrelated Wizard app updates. A recommendation precedes admin
approval and an explicit coordinated promotion; elapsed release age alone is
never approval.

## The idea in one paragraph

Hermes ships a new release roughly every few days, and some of them break things. In October, 0.22.x had open reports of lost and duplicated conversations, and one update restored a three-week-old copy of someone's chat history. So Hermes never updates itself on a Wizard box. **The WizardOS Hermes fork ([`humanitylabs-org/hermes-agent`](https://github.com/humanitylabs-org/hermes-agent)) is the Wizard Hermes track** (James, 15 Nov 2026, DECISIONS #116; moved and narrowed 25 and 30 Nov 2026, DECISIONS #120). It carries **no changes to Hermes**: each WizardOS update pins one plain upstream release, built in the fork only so the build is ours and its provenance (source revision, digest, CI run, test record, rollback) is recorded. Rolling back is one step.

**Standing rule (James, 30 Nov 2026):** every Hermes pin bump includes its fork build and candidate record, done by the builder as part of the same item, so no pin ships without it: run the fork's `wizard-image.yml` for the new tag, run the acceptance checks on that image (update from the current pin, then roll back), write the candidate with `tools/hermes_fork_candidate.py`, and merge it into `releases/candidates/` before or with the release that moves the pin. `tools/check_release.py` refuses a release after 0.3.515 whose Hermes pin differs from the release before it unless `releases/candidates/` holds a candidate for that same upstream tag and commit, built in the fork from exactly that commit.

## The path of a new Hermes version

1. **Weekly gate.** The Sunday job (`07dec4c126fb`, [HERMES_WEEKLY_GATE](HERMES_WEEKLY_GATE.md)) names the newest upstream final release that qualifies and what blocks it.
2. **Our test.** The candidate (the fork's plain build of the upstream tag, DECISIONS #120) passes a fresh-VM acceptance run (the checks below) and an isolated rehearsal of the session API against a copy of a real `state.db`. Its record in `docs/acceptance/` opens with a short pros and cons note for WizardOS.
3. **Miguel or Jan say go.** The Sunday check (Archimedes' weekly job) files a "Hermes <tag> is ready to test" item in wizard-os once a candidate passes our test, labelled `builder:blocked` and assigned to Miguel and Jan. Only a go from Miguel or Jan on that item counts; nothing moves past our test without it.
4. **For testers.** After the go the builder bumps the pin onto For testers (Telos first, then Miguel and the other testers).
5. **A few days of soak** on those boxes.
6. **Official WizardOS update (For everyone)**, on Miguel's or Jan's yes on the same item: the fork's `main` moves to the candidate, and a new install snapshot pins it. Before that yes, the fork image runs only from a **candidate snapshot** (`releases/candidates/`, never named by latest or stable; format and tools in [`releases/README.md`](../releases/README.md#hermes-fork-candidates-wizard-os723)).

**The 7-day wait stands.** A candidate is public upstream for at least seven full days before it can pass the gate. Whether a release that brings something WizardOS needs (for example support for a new Claude model) may skip that wait once it passes the full test is for Miguel or Jan to decide on [wizard-os#1817](https://github.com/humanitylabs-org/wizard-os/issues/1817); until one of them says so, there is no fast route.

## Done when

1. Every install snapshot (`releases/<version>.json`) names one Hermes release: the upstream tag and commit, the container image digest, the date it passed our tests, and the release to roll back to. `tools/check_release.py` rejects a snapshot that is missing any of these.
2. A fresh install gets exactly that Hermes. An alongside install (a box that already ran Hermes) is told when its Hermes differs from Wizard stable, and the owner can move to Wizard stable with one command. That command takes a backup first and rolls back automatically if the update fails.
3. Every candidate release has a test record in `docs/acceptance/` from a fresh Thales VM. The record opens with a pros and cons note for WizardOS and covers the checks listed below, including an update and a rollback.
4. The weekly release check posts one message saying whether there is a candidate and what is blocking it. Promoting a candidate to Wizard stable needs one "yes" from Miguel or Jan (DECISIONS #123).

## Where things stand (checked 23 Dec 2026)

Every box runs Hermes **v0.23.6** (commit `a6d60eda2aa6d0bf59189a79647ca8e35600a141`, official image `sha256:0baca7f8fc79c3cac0b06d3537e8d2e98b5ee1283f2d7d73a763d42cabfa579b`), shipped as the `hermes-agent` app `0.23.6-wizard2`, pinned in [`releases/hermes-lock.json`](../releases/hermes-lock.json) and in both the For everyone and the For testers release. Its record is [hermes-v0.23.6.md](acceptance/hermes-v0.23.6.md); it rolls back to v0.23.3. The fork build of the same tag is [hermes-fork-v0.23.6.md](acceptance/hermes-fork-v0.23.6.md) (candidate `releases/candidates/0.3.854-hermes-fork.1.json`). The 3 Nov discovery record is kept as history in [hermes-candidates-2026-11-03.md](acceptance/hermes-candidates-2026-11-03.md).

## Rules for Wizard stable

- **Which releases can be candidates:** a final upstream tag (never a test build), public for at least seven days, with no open upstream reports against it about session storage, compaction, the database or the gateway. A candidate for container installs also needs a published final image.
- **The test run on Thales:** start a fresh VM on the candidate, behind the Agent Service, and check that:
  - a thread sends and receives;
  - a helper's result comes back to the thread that started it;
  - Markdown replies render;
  - a long conversation keeps its reasoning after compaction;
  - the database is intact before and after a restart;
  - a scheduled job fires;
  - every installed app's MCP tools load (each default app's tool, called through the Agent Service's `wizard` gateway);
  - a real chat works on each Claude and each ChatGPT route (the owner's logins, given to the run on Thales; without them the check is NOT RUN and the candidate does not pass);
  - cost per turn: the same turn costs at most 25% more prompt tokens on the candidate than on today's pin;
  - an update followed by a rollback both work, and history is still there afterwards;
  - sessions and memory survive the update and the rollback.

  The last four came from Oscar's 22 Dec proposal for a Hermes bump process; they are part of this one process, not a second one (wizard-os#1817). How each is judged: [`tools/acceptance/hermes/README.md`](../tools/acceptance/hermes/README.md).
- **The order a release reaches boxes:** the path above: weekly gate, our test, Miguel's or Jan's go, For testers (Telos, then Miguel and the other testers), a few days of soak, then the official WizardOS update on Miguel's or Jan's yes.
- **Local Wizard edits:** they live on the fork as commits on top of the upstream release, each with its own tests, never as uncommitted changes on a box. Each candidate is checked with those edits applied, and their tests run again. An edit upstream has taken over is dropped from the fork. Where one is useful upstream too, offer it there as a pull request. A Hermes feature we don't want on Wizard boxes is still switched off in settings rather than cut out of the code.
- **Box working trees match the fork.** A box's `~/.hermes/hermes-agent` is a checkout of the fork's `main` with an empty `git status`. Restarting a gateway is the box owner's agent's job, on a quiet gateway.

## Steps

1. **Record the pin.** Done 21 Oct: every snapshot from 0.3.23 on needs a `hermes` block (0.3.22 was cut the same minute without one) (see `releases/README.md`), and `check_release.py` validates it. Older snapshots are history and stay as they are. The first 0.3.23 carries the September pin as `"test_record": "none: carried over…"`. *Check:* `python3 -m unittest tools/tests/test_check_release.py -v`; the online check proves the tag's commit upstream, the image digest on Docker Hub, and that the `hermes-agent` app really builds from that digest.
2. **Test a candidate on Thales.** One script starts a fresh VM on a given tag or image, runs the checks above and writes the record to `docs/acceptance/hermes-<tag>.md`. Reuse the VM setup from the Connection Router test. *Check:* one full run against the version pinned today, and one against the next candidate. Done 22 Oct: `tools/acceptance/hermes/`; [v2026.9.24](acceptance/hermes-v2026.9.24.md) (today's pin) and [v0.21.6](acceptance/hermes-v0.21.6.md) both pass all seven checks, with update from the pin and rollback to it. The v0.21.6 image is built from `a28a5d03`, 39 commits before its tag's commit; it is not promotable as that tag. Newly tested snapshots separately record `hermes.image.commit`, and the online checker requires both Linux image revisions to equal the tag commit.
3. **Weekly candidate report.** Extend the existing Sunday cron job "Weekly Hermes release stability gate" so that it also reads the snapshot pin, checks Docker Hub for a final image and names the candidate. It posts one message in the Hermes release-check thread. *Check:* that Sunday's post names the candidate and what is blocking it. **Staged 23 Oct:** `tools/hermes_candidate_report.py` performs read-only snapshot/tag/image/issue discovery; [the existing-job prompt addition](HERMES_WEEKLY_GATE.md) is ready. The live job was not changed under the overnight no-live-Hermes rule, and no post has been sent.
4. **One-command update for alongside boxes.** Turn James's overnight update script into `wizard hermes update --stable`: backup, wait until quiet, exact tag, check, automatic rollback. It never runs plain `hermes update`. *Check:* a test box goes through an update and a forced rollback with its history intact. Built 23 Oct as `wizard hermes status` / `wizard hermes update --stable` in `tools/wizard` (behaviour, exit codes and receipt: [WIZARD_CLI](../spec/WIZARD_CLI.md#updating-this-boxs-hermes-alongside-mode)); record: [acceptance/hermes-update-stable.md](acceptance/hermes-update-stable.md). Moving to a version is still the owner's command; promoting a version to Wizard stable needs Miguel's or Jan's yes (DECISIONS #123).
5. **Move fresh installs off the September image.** Point the `hermes-agent` app at the first candidate that passes and has an image. The v0.21.6 image is blocked by source/tag mismatch; v0.22.2 has a final image but lacks revision provenance and fresh acceptance and has open risk reports requiring review. No promotion approval is ready ([23 Oct evidence](HERMES_WEEKLY_GATE.md)). Then cut a new snapshot. *Check:* a fresh install on Thales reports the new version, and its test record is linked from the snapshot.

**Later:** an update prompt in the Wizard UX for alongside owners; Wizard stable for other agent runtimes (Pi).
