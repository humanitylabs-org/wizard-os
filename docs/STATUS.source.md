<!--
Hand-written parts of STATUS.md (wizard-os#1783). Edit only this file; tools/status_md.py merges it with the release
numbers, open release-blocker issues and open Goals, and the release train rewrites STATUS.md every time For everyone
(releases/stable) moves. Keep each section short and in plain words. Only the two "## " sections below are used.
-->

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
