# Setup page: WizardOS owns onboarding

The first-run setup ("onboarding": name your Wizard, pick a brain, private AI, Bring what your old AI knows, first job)
is WizardOS's, not the Mac app's. It used to live only in the Try Wizard Mac app (try-wizard
`next/guest/overlay/opt/wizard/setup`), so every onboarding fix needed a Mac release and never reached mini PCs or
VPSs. Since 8 Dec 2026:

| Piece | Where |
|---|---|
| Source + tests | `humanitylabs-org/wizard-setup` (history kept from try-wizard) |
| Pin | `components.wizard-setup` in `releases/<version>.json` (full commit, `branch: main`) |
| Moved by | the release train, like the Troubleshooter (`HOST_COMPONENTS`); a release without the row gets it on the next For testers cut |
| Installed by | `wam setup-page` (wizard-app-manager), run by every install and update: fetch the pinned commit, copy to `~/.local/share/wizard-setup/<commit>/` with `wizard-setup.json` (repo, commit, release), check it parses, then swap the `current` link atomically. Status: `~/.wizard-os/setup-page.json`. `WIZARD_SETUP_PAGE=0` skips it |
| Run on a Mac VM | the guest's `wizard-setup.service` (`/opt/wizard/bin/wizard-setup-start`, from the Mac disk / Mac app guest update) runs `current/server.py` on 127.0.0.1:8930; the Mac window opens it once WizardOS answers |
| Run elsewhere | nothing yet: other boxes get the versioned files; their first run stays Wizard UX's Welcome |

## Updates never break a Wizard mid-setup

- Setup state is in `/var/lib/wizard/setup.json`, never in the code folder, so any copy carries on where another stopped.
- A running WizardOS copy notices `current` moved and hands over (exits; systemd starts the new copy) only when setup is
  done, or idle (no change for 5 min and no sign-in in flight).
- An older Mac disk still carries its own copy at `/opt/wizard/setup`. The launcher runs it until WizardOS installs a
  copy, then switches once setup is done or idle (setup.json untouched for 10 min).
- A failed fetch or a copy that does not parse never becomes `current`; the installed copy keeps running.

## Which copy answers

`GET http://127.0.0.1:8930/api/version` → `{"from": "wizardos", "commit": ..., "release": ...}` (`"from": "disk"` is an
older disk's own copy; a 404 is a copy from before this change). Also `source` in `/api/state` and the
`X-Wizard-Setup: <commit>` response header.

## The Mac app's part

Mac-specific only: download the disk, start the VM, permissions, then open WizardOS's setup. The app no longer carries
the page (its code-only guest update ships the launcher and the Mac window door, not `opt/wizard/setup`).
