# WizardOS status

What WizardOS can do today. This page is rewritten by `tools/status_md.py` every time a release reaches For everyone;
edit the hand-written parts in [`docs/STATUS.source.md`](docs/STATUS.source.md). Older pages ([ROLLOUT](docs/ROLLOUT.md),
[TRACKS](docs/TRACKS.md), [core apps](docs/core-apps.md), [WORK_OUTSTANDING](docs/WORK_OUTSTANDING.md)) are
snapshots and history.

**Last refreshed:** 2026-12-31 22:56 UTC

## Versions

- **For everyone**: WizardOS 0.3.1017 (since 31 Dec 2026) (`releases/stable`)
- **For testers**: WizardOS 0.3.1017 (since 31 Dec 2026) (`releases/latest`, a new one most days)
- **Phone app (Android)**: 0.10.18

What each release carries: [`releases/0.3.1017.json`](releases/0.3.1017.json) and
[`releases/0.3.1017.json`](releases/0.3.1017.json).

## Who can install it today

WizardOS is pre-launch: it is open to the team and the people they invite, not yet to the public.

- **A Linux box** (blank Ubuntu or Debian, or a box that already runs Hermes): run
  `curl -fsSL aiwizards.com/os.sh | bash`. See [releases/README.md](releases/README.md) for what it installs.
- **A Mac**: download the Wizard app from [downloads.aiwizards.com](https://downloads.aiwizards.com); it sets up
  WizardOS on the Mac for you.
- **Your phone**: after setup, pair the phone from the QR code your Wizard shows, then use the Android app or the
  phone's browser.

Every box follows For testers (each release as soon as it is cut) unless its owner chose For everyone in Settings
(DECISIONS #121). Updates ask before they install, unless the owner picked Automatic, which installs overnight.

## What works now

- **Chat**: talk to your own agent on your Claude or ChatGPT subscription; private mode (Tinfoil) is an opt-in.
- **Phone**: the same Wizard on your phone (Android app or browser), paired with a QR code.
- **Desktop**: the Wizard shell in any browser on your network, with apps in windows.
- **Mac**: the Wizard app sets up and runs WizardOS on the Mac and keeps it updated.
- **Apps**: install and update apps from the App Store; each core app's stage is in [core-apps.md](docs/core-apps.md).
- **Updates and backup**: WizardOS updates itself from For testers or For everyone, and `wam backup` saves every
  app's data folder.
- **New features**: most new things ship on; a few experiments wait behind a switch in Try new features until the
  decider says yes.

## Main known gaps

<!-- gaps:start -->
**Release blockers** (open issues labelled `release-blocker`; while one is open, nothing moves to For everyone):

- None open.

**Goals still open** (the big outcomes we are working towards):

- [Self-install from a Mac download](https://github.com/humanitylabs-org/wizard-os/issues/415)
- [Every Wizard stays up to date](https://github.com/humanitylabs-org/wizard-os/issues/416)
- [Bugs come in from inside Wizard](https://github.com/humanitylabs-org/wizard-os/issues/417)
- [Standardized development pipeline](https://github.com/humanitylabs-org/wizard-os/issues/418)
- [UX refactor](https://github.com/humanitylabs-org/wizard-os/issues/419)
- [Onboarding flow](https://github.com/humanitylabs-org/wizard-os/issues/420)
- [Bring your agent's history](https://github.com/humanitylabs-org/wizard-os/issues/560)
- [The owner never has to leave WizardOS to fix WizardOS](https://github.com/humanitylabs-org/wizard-os/issues/608)
<!-- gaps:end -->
