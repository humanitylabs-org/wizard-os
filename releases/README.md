# Install snapshots

A release JSON records compatible **component revisions**, image digests, and expected
catalog defaults. Its version names an install snapshot, not a shared UX, Service,
Android, or Mac version. Existing release files are historical identities; create a
new file rather than rewriting one.

## Curator custody (DECISIONS #83)

Builders retain their repositories and publisher identities. AI Wizards keeps
**matching pinned bytes**, not a build service:

* Source: the public
  [WAM `curator-source-mirrors` release](https://github.com/humanitylabs-org/wizard-app-manager/releases/tag/curator-source-mirrors),
  with append-only `<owner>--<repo>--<40-hex-commit>.bundle` assets. A standalone
  Git bundle contains the exact commit and its reachable objects, not an archive
  merely claiming that SHA. Never delete or replace an asset when a default
  changes. This prerelease is **not a WAM binary/latest release**. Private source
  repositories are refused, rather than accidentally made public. Bundles avoid
  pushing unrelated builders' workflow trees into the manager's Git history.
* Images already at `ghcr.io/humanitylabs-org/*` are in org custody. Other
  digest-pinned Compose images are copied, without rebuilding or changing their
  multi-platform manifest, to
  `ghcr.io/humanitylabs-org/wizard-app-manager:curator-sha256-<64-hex>`.
  These are custody tags, **not App Manager binaries/releases**: production WAM
  `latest`/version tags are untouched. Reusing the existing public package avoids
  a new private-by-default package or registry account/permission setup.
  Install fallback uses that ref **with the original `@sha256:…` appended**.
  Anonymous manifest retrieval is part of commissioning.
* `default-mirrors.yml` runs every six hours and on dispatch, **main only**, on
  the WAM repo-scoped Thales runner. It executes WAM's reviewed
  `tools/mirror_defaults.py` against WAM's public release mirror and defaults.
  The inventory is the union of `stable`/`latest` default commits and the current
  indexed pinned publications for every default slot (including on-demand apps).
  An unpublished on-demand recommendation has no commit to copy and is reported
  explicitly; an unresolved ordinary default fails the job. Older copies remain.
  All Compose services/sidecars are included. Source-sidecar code stays in Git.
* Authentication: WAM's own job-scoped workflow token has contents/package-write
  permission. No personal/org-wide token, deploy key, or new Actions secret is
  needed. The dedicated WAM runner hook admits only this main-branch
  scheduled/manual workflow, never pull requests or forks. Temporary registry
  credentials are removed even after failure. This avoids the org's deliberate
  deploy-key restriction rather than relaxing it.
* Each job uploads `default-app-custody/mirrors.json` (30-day operational receipt).
  Every published bundle and copied image digest is read back; a conflicting
  existing ref/digest fails closed. Registry denial is not treated as absence.
  Mirror failures fail the scheduled job rather than claiming full custody.

WAM's Python installer and index-backed backend try the builder's exact commit
first. Only a failed fetch permits the deterministic public bundle URL, fetched
into a clean Git repository. Downloads are streamed with a 256 MiB limit. `rev-parse HEAD` must equal the approved full SHA **before** manifest
use or source/build packaging; a mismatching copy is deleted and rejected. No
mirror HEAD, mutable tag, latest-version substitution, or changed approval is used.
For digest-pinned non-org images, a present local copy or available origin wins;
only an unavailable origin permits the matching org mirror. The generated
Compose preserves the digest so Docker verifies the original bytes on pull.
Unpinned legacy images are never silently substituted. This mechanism does not
claim protection against GitHub/GHCR themselves being unavailable, nor mirror
unpublished defaults or arbitrary dependency download services used by a build.

Before promoting a newly changed default, dispatch this workflow and require its
receipt to cover the new commit and image digests. The timer refreshes custody;
it cannot recover a builder commit deleted before its first successful mirror.
Source/image policy enforcement and the Cloudflare image's ownership move remain
the separate image-policy work from #136.

## Split images

New split snapshots need all three image keys:

| Image / `built_from` component | `get.sh` exports | Default slot |
| --- | --- | --- |
| `wizard-app-manager` | `WAM_IMAGE` | manager container |
| `wizard-agent-service` | `WIZARD_AGENT_SERVICE_IMAGE` | `agent-service` → `wizard-agent-service` |
| `wizard-ux` | `WIZARD_UX_IMAGE` | `shell` → `wizard-ux` |

The WAM component commit selects the exact installer checkout. `ref` supplies the
repository name; `digest` is authoritative. Use published immutable version or
full-SHA tags for readable references, and always retain the digest. Never combine
`wizard-shell` with the split pair. Historical bundled releases remain readable.

The current split consumer is WAM main
`e39576a0e28e95b5eef996454a269288ba37e8c2` (PR48). Its `get.sh` validates both split
pins and passes them to `install.sh`; alongside state records them for compose
materialization. Readback checks the manager and both app containers; updates are
ordered Service before UX. A failed installer does not queue updates. This is not
fresh-box acceptance: fresh bootstrap still takes catalog defaults and reports
image drift; strict mode rejects drift. Catalog commits and manifests are not
changed by an OS release JSON.

## Hermes pin (from 0.3.23)

Every snapshot from 0.3.23 on names the one upstream Hermes release it runs
([docs/HERMES_STABLE.md](../docs/HERMES_STABLE.md), DECISIONS #74):

```json
"hermes": {
  "tag": "v2026.9.24",
  "commit": "f97608f178d1ffeca59860195ab7da295f7c8e5f",
  "image": {"ref": "docker.io/nousresearch/hermes-agent:v2026.9.24",
            "digest": "sha256:fca358f12efd65bfaaca05884166f15c0e2788375ca30d77061ac1ebc96452b7"},
  "test_record": "none: carried over from 0.3.21, pinned before Wizard stable existed",
  "rollback": null
}
```

`tag` is a final upstream tag (never an `rc.*` build or the floating `stable`/`latest`
labels). `image` is `null` only for a source-only release, which the container
`hermes-agent` default cannot use. `test_record` is `docs/acceptance/hermes-<tag>.md`
from the Thales test run. `rollback` names the previous pin (`tag` + `commit`). Online,
the checker resolves the tag's commit upstream, finds the digest on Docker Hub, and
reads the `hermes-agent` app's `image/Dockerfile` at its pinned commit to prove it builds
`FROM nousresearch/hermes-agent:<tag>@<digest>`.

## Hermes fork candidates (wizard-os#723)

The WizardOS Hermes fork ([`humanitylabs-org/hermes-agent`](https://github.com/humanitylabs-org/hermes-agent),
DECISIONS #116, #120) builds one plain upstream release, with no Wizard edits, into its own image so the build and
its provenance are ours. A snapshot that runs it is a
**candidate** first: it sits in `releases/candidates/<base>-hermes-fork.<n>.json`, carries
`"channel": "candidate"` and a pre-release version, and neither `releases/latest` nor `releases/stable` may name
it. Nothing installs a candidate; it is what Telos, then Miguel and the testers, try before Miguel's or Jan's yes (DECISIONS #123). The
shared frozen lock (`releases/hermes-lock.json`) is not checked for candidates and still refuses a fork pin in
any normal release, so moving installs to the fork stays one reviewed lock change.

```json
"channel": "candidate",
"hermes": {
  "tag": "v0.23.6",
  "commit": "a6d60eda2aa6d0bf59189a79647ca8e35600a141",
  "fork": {"repo": "humanitylabs-org/hermes-agent", "branch": "main",
           "tag": "sha-<commit>", "commit": "<commit>"},
  "image": {"ref": "ghcr.io/humanitylabs-org/hermes-agent:sha-<commit>", "digest": "sha256:<multi-arch>",
            "commit": "<commit>", "architectures": ["amd64", "arm64"],
            "ci_run": "https://github.com/humanitylabs-org/hermes-agent/actions/runs/<id>"},
  "test_record": "<forum test run link, or docs/acceptance/hermes-<tag>.md>",
  "rollback": {"tag": "v0.23.6", "commit": "a6d60ed…", "image": {"ref": "docker.io/nousresearch/hermes-agent:v0.23.6", "digest": "sha256:0baca7f…"}}
}
```

`tag`/`commit` are the **upstream base** release; `fork` is the fork commit the image was built from, and
`image.commit` must equal it. With no Wizard edits (DECISIONS #120) the fork commit **is** the upstream tag's commit. `test_record` must be a real record (a fork pin can't be `none: …`). `rollback` is
the pin to go back to (normally the base snapshot's). Online, the checker also proves the fork commit is on its
branch, the GHCR digest exists, both architectures' `org.opencontainers.image.revision` equal the fork commit, and
the pinned `hermes-agent` recipe builds `FROM <image ref>@<digest>`. A still-private image fails the digest check
until it is made public, as everything a fresh install downloads must be.

- Put the tag on the fork's `main`: merge the upstream tag's commit into it with a merge commit (a PR from a branch
  at that commit, as humanitylabs-org/hermes-agent#2 did for v0.23.6), so the online check finds it on `main`.
- Build the image: [`tools/hermes-fork/image.yml`](../tools/hermes-fork/image.yml) is the fork's
  `.github/workflows/wizard-image.yml` (keep the two identical). Run it by hand with the upstream tag and its commit
  (`gh workflow run wizard-image.yml -R humanitylabs-org/hermes-agent -f tag=v0.23.6 -f commit=<sha>`); it refuses a
  commit the upstream tag does not name, stamps the release version the way upstream's own release build does (so
  Hermes reports `v0.23.6`, not `vgit.<sha>`), and its summary prints the digest and the next command.
- Write the candidate: `python3 tools/hermes_fork_candidate.py --fork-commit <sha> --digest <digest> --ci-run <run> --test-record <link>`
  (base = what `releases/latest` names; `--agent-repo/--agent-commit` pin a recipe that builds FROM the fork image).
- Acceptance: the seven checks of `tools/acceptance/hermes/check.py`, starting on the official image of the same tag,
  updating to the fork image and rolling back. On Thales in a fresh VM: `tools/acceptance/hermes/locked.py
  ghcr.io/humanitylabs-org/hermes-agent@<digest> nousresearch/hermes-agent@<pinned digest>`; the builder runs the same
  `check.py` on its own Docker (record: `docs/acceptance/hermes-fork-<tag>.md`).

**Every pin bump has one (James, 30 Nov 2026, wizard-os#726).** A numbered release after 0.3.515 whose Hermes pin
differs from the release before it fails `check_release.py` (offline too) unless `releases/candidates/` holds a
candidate for the same upstream tag and commit whose fork and image commit are that upstream commit. Build, test
and file the candidate first, then cut the release that moves the pin.

## Provenance check

For a newly tested Hermes pin, `hermes.commit` is the **source tag's commit** and
`hermes.image.commit` is the **image's vouched-for source commit**. They must agree.
The online checker verifies the image digest and both Linux architectures' full
`org.opencontainers.image.revision` labels, with digest-verified manifest/config
reads. Missing labels, a missing architecture, differing revisions, or an image
built before its tag block promotion. Historical `none: carried over…` pins may
omit `image.commit`; their online revision still has to equal the tag commit.
The v0.21.6 container acceptance record covers `a28a5d03`, not source tag
`818c13be`, so that digest must not be promoted as the tag's tested image.

```sh
python3 tools/check_release.py releases/<version>.json --offline
python3 tools/check_release.py releases/<version>.json
python3 -m unittest tools/tests/test_check_release.py tools/tests/test_release_provenance.py -v
```

Offline checks require a complete bundled or split shape, matching core slots,
40-hex commits, source mappings, valid image references and both architectures.
Online checks additionally verify branch ancestry, anonymous digest availability,
and every platform's OCI revision label or BuildKit provenance. An older
`source_commit` is allowed only when the workflow's path filter is covered by
`image_inputs`, the workflow itself is included, and no covered path changed
(including a rename out of the input tree). Unknown ancestry, absent path filters,
and GitHub's 300-file compare cap fail closed. Workflows rebuilding every push
require an exact source/image match.

A green checker establishes source/image identity, **not** a working fresh install,
production activation, a native build, or catalog availability. `DRIFT` lines are
not suppressed when the live catalog differs or cannot be reached.

## Moved repos (wizard-os#945)

Every `components.*.repo` and `default_apps.*.repo` names the repo as GitHub names it today. A box that has already
followed a transfer (`wam app-updates` rewrites `.wizard-source`) skips a pin that still names the old owner, so
`tools/check_release.py` (online) fails a release whose pinned repo GitHub answers under another name, and the
release train's cut rewrites each moved repo to its new name (same commit) before that check. The one exception is
the Hermes recipe (`default_apps.agent`): `releases/hermes-lock.json` pins its name too, so a move there is printed as
`MOVED`, not failed or rewritten, until the lock moves.

## Default app pins (wizard-os#1819)

Each cut copies `default_apps` forward from latest and moves only the shell, Agent Service and Hermes rows, so a
default app never moved on its own (Browser stayed on `oscarhenrycollins/browser` 155.0.8059.40, without the sign-in
handoff, long after `humanitylabs-org/browser` 155.0.8059.46 had it). Never hand-cut a release to move one: the
train cuts every ~30 minutes and takes the number first. Change its row in `releases/default-app-pins.json` by PR
instead. Every cut copies each row there into the release, a changed row alone is a reason to cut For testers, and
the name says `browser 155.0.8059.40 -> 155.0.8059.46`. A row whose app now lives in a different repo (a fork, not a
GitHub move) lists the old one in `"replaces"`, so App Manager boxes that installed it from there take the release
update (wizard-app-manager#1785). Stock Runtipi boxes follow the store generated from latest. `shell`,
`agent-service` and `agent` are refused here: they move with their component or `releases/hermes-lock.json`.

A row with `"follow": "app-index"` (Claude and ChatGPT, wizard-os#1987; Notifications, Voice and Secret Drop,
wizard-os#2010) needs no PR per release: each cut takes the newest version the App Index serves for that app from that
repo, so a released fix reaches boxes with the next cut. The version in the file is only the lowest one. Versions with
a suffix sort by its numbers (`-wizard9` before `-wizard44`, `-rc1.app2` before `-rc1.app17`). A followed app never
moves back, and when the index can't be read it stays where it is and the cut goes on. To hold one on a version, or
take it back to an older one, remove `follow` and name that version and commit: a plain row is copied exactly.

## Channels: latest and stable

DECISIONS #75 (James, 21 Oct 2026), default amended by #121 (James, 20 Dec 2026). Two
pointers, both mirrored to `wizard-app-manager/releases` beside the release JSONs:

- `releases/latest` names every release as soon as it is cut. Fresh installs and every
  box whose owner never picked a channel follow it (For testers, the default since #121),
  with no delay and no minimum release age.
- `releases/stable` names the newest **promoted** release. Boxes whose owner ran
  `wam updates --channel stable` (or installs with `WIZARD_CHANNEL=stable`) take only this.

A release is promoted when it has been on latest for 72 hours and an upgrade from an
older release onto it passed on a test box (Thales, or the demo box). A fix release
skips the 72 hours (DECISIONS #82, see "Fast track" below). The promotion record
`releases/promotions/<version>.json` carries that evidence:

```json
{"version": "0.3.26", "latest_since": "2026-10-21T12:00:00Z", "promoted_at": "2026-10-24T12:30:00Z",
 "upgrade_test": {"from": "0.3.25", "to": "0.3.26", "passed": true,
                  "evidence": "docs/acceptance/update-0.3.26.md"}}
```

The flow:

```sh
python3 tools/promote_stable.py cut 0.3.26          # after the release JSON passes check_release.py
# ... 72h on latest; upgrade 0.3.25 -> 0.3.26 on a Thales test box ...
python3 tools/promote_stable.py promote 0.3.26 --from 0.3.25 --evidence <run log or report>
python3 tools/promote_stable.py check               # also run by the tests, here and in the mirror
```

`promote` refuses a short soak, a missing or failed upgrade test, and evidence-free
records. The App Manager's updater applies the same gate: Automatic skips a stable
pointer that has no valid record (Update by hand still works). Never edit a record by
hand or fake `--latest-since`. 0.3.25, stable when the channels split, carries a
`grandfathered` record; no later release can.

### Fast track for verified fixes

DECISIONS #82 (Miguel, 22 Oct 2026; amends #75). The soak exists to catch surprises in
new behaviour. A fix is the opposite case: every extra day on latest leaves stable boxes
broken. So:

| Release contains | Soak | Needs |
|---|---|---|
| Fixes only (each with a regression test) | none | upgrade test from the current stable passed (+ fresh install when a box allows it), `--fast-track` |
| Any feature, data-format change or big UX change | 72h on latest | upgrade test passed |

Owner rule (Miguel, 29 Oct 2026): any fix release is fast-tracked to stable; anything carrying a feature goes to
latest (early testers) first and waits the normal soak. `tools/release_train.py run` follows it: a feature candidate
stops on latest unless `--feature-fast-track` is passed for that run.

```sh
python3 tools/promote_stable.py promote 0.3.32 --from 0.3.25 \
    --evidence docs/acceptance/promote-0.3.32.md \
    --fast-track --classification fix --reason "stable 0.3.25 Store is broken on fresh boxes" \
    --notes "ride-alongs: ... (risk: ...)"
```

The record gains `"fast_track": {"classification": "fix", "reason": ..., "notes": ...}`.
`--classification feature` is refused, a missing reason is refused, and the upgrade
test and its evidence are still required. When a fix release carries already-merged
feature ride-alongs, list each one and its risk in `--notes` and say so on the
rollout issue; promote only if the demo tests pass. Both gates
(`tools/promote_stable.py`, `wam/updates.py`) accept exactly the same records
(`test_identical_to_the_app_manager_gate`).

**Rolling back a promotion:** point `releases/stable` back at the previous stable in
both repos (it already has a valid record), mirror, done. Boxes that already took the
new release stay on it; the next promoted release moves them on. To drop the policy
itself, remove the `fast_track` branch from both gates (fast-tracked records then fail
`check`, so move `stable` back first).

### Stock Runtipi on one channel (wizard-os#822)

`"stock_runtipi": {"channels": ["latest"]}` in a release moves every box on those channels from the App Manager
(the Runtipi fork) to stock Runtipi on its next update; a later release without it (or without that channel) moves
the boxes it moved back. Promotion only moves the `stable` pointer, so a promoted release that names only `latest`
never moves a For everyone box: Stable follows only when a release names `stable` too. The train copies the setting
forward with the rest of latest. How a box decides, and what holds a move: wizard-app-manager
`docs/stock-runtipi.md`. `tools/check_release.py` refuses any other shape.

## Developer mode

DECISIONS #97 (James, 24 Oct 2026). Not a channel. A box in developer mode installs and
updates from a git branch or fork its owner names, instead of following `releases/latest`
or `releases/stable`. It exists for people who change Wizard itself and want to run their
change daily before proposing it.

- **Off by default.** Anyone may turn it on after a confirmation that says what stops:
  Automatic updates and the promotion gates above no longer protect the box.
- **Visible drift.** The box shows `Developer build: <branch> @ <commit>, N behind main`.
- **Way back.** Switching back to latest or stable uses the normal upgrade path and its
  upgrade test, so the box lands on a promoted or cut release.
- **Into a PR.** A change that has run there is proposed as a fix or a feature, labelled
  `from: <owner> dev build`, and merges under the rules in AGENTS.md (DECISIONS #96).

Owners who only want Wizard to look or behave differently use their skin, settings or
apps; none of those need developer mode.

Status: decided, not built. The App Manager source setting, banner and return path are
still to implement.
## PR pipeline board

[WizardOS · PR pipeline](https://github.com/orgs/humanitylabs-org/projects/1) (org members
only) shows every pull request in the repos a release pins, plus wizard-os and try-wizard,
in one of six columns: **Draft → In review → Merged → On Latest → On Stable**, or
**Dropped**. Each card carries its **Tier** (from the `tier:` label) and **Opened by**, so
the board can be filtered to open fixes or one person's PRs.

`tools/pr_board.py` keeps it in sync every 15 minutes (a timer on the Archimedes VPS). A
merged PR moves to On Latest or On Stable once the commit that `releases/latest` or
`releases/stable` pins for its repo contains it, so the board follows
`tools/promote_stable.py` with no extra step. Repos no release pins stop at Merged.
Finished cards are archived two days after merge or close. Run it by hand with
`python3 tools/pr_board.py` (`--dry-run` prints the counts only); it needs `gh` with the
`project` scope.

## Publication is a separate gate

`get.sh` defaults to the anonymous raw GitHub URL for `releases/stable`, followed
by `<version>.json`. A private repository returns 404 without credentials even
when an authenticated GitHub read succeeds. Verify both URLs anonymously before
claiming the one-command public installer uses a release. Do not make the whole
repository public as a workaround; publish only approved release files through
the owner's release-hosting route and configure its base URL if needed.

For an authenticated team member with the exact release files already downloaded,
`WIZARD_RELEASE_BASE=file:///absolute/path/to/releases WIZARD_RELEASE=<version>`
selects that local artifact. It does not bypass image validation or fix absent
images. Run the installer only on the intended fresh/alongside target, not on a
live machine just to check the manifest.

Advance `latest` only when the complete new JSON has passed provenance and
installer-contract checks, and `stable` only through `tools/promote_stable.py promote`. Never insert a placeholder digest to unblock a merge.

## Phone app pointer

`phone/latest.json` names the one shared WizardOS Android release every box mirrors. App Manager's hourly `wam phone-sync` fetches it, checks the signer, size and SHA-256 of the GitHub release asset, and writes the box's same-origin phone update feed. Boxes on a snapshot older than `min_box_snapshot` skip it. Only advance it to a release whose exact APK has no owner address built in and has passed the upgrade checks in wizard-ux `docs/phone-canonical-release.md`.
