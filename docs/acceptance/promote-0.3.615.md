# Promote 0.3.615 (release train)

## Why

- 0.3.615 carries hotfix wizard-ux#2432, wizard-ux#2395, wizard-ux#2399: hotfix lane (wizard-os#434), shortened soak with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.596 → 0.3.615)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2392 [feature] Strong suggestion: the orb knows what you're watching: a question over a YouTube video carries the moment you heard (switch wizard/orb-screen-context, off; Phone 0.10.104)
- wizard-ux#2393 [fix] Recommended fix: with Smart inbox on, a check thread no longer shows the amber Your call line the list doesn't
- wizard-ux#2394 [feature] Strong suggestion: one app header on the phone for everyone (switch wizard/app-header removed)
- wizard-ux#2395 [fix] Recommended fix: Reply in an app no longer restarts the phone app (taps the keyboard covered are not taken for ignored taps) (Phone 0.10.104)
- wizard-ux#2396 [fix] Recommended fix: a promoted default stays off when the owner already turned it off and synced it
- wizard-ux#2397 [fix] Recommended fix: a needs-you reply is in Inbox while its background helper runs (Smart inbox)
- wizard-ux#2398 [feature] Strong suggestion: the orb knows what you're watching, on for everyone (switch wizard/orb-screen-context removed; Phone 0.10.105)
- wizard-ux#2399 [feature] Strong suggestion: Messenger always at the bottom of Recent in the phone app menu (switch wizard/messenger-recent, off)
- wizard-ux#2400 [feature] Strong suggestion: Chats rows show a tinted line icon for each tag (switch wizard/inbox-tinted-icons, off)
- wizard-ux#2401 [fix] Recommended fix: every pinned Inbox row can be unpinned, and an urgent pin ends once nothing waits
- wizard-ux#2402 [feature] Strong suggestion: reply shortcuts' Quote pill is the quote icon, and Counter leaves the defaults
- wizard-ux#2403 [feature] Strong suggestion: the open chat's header looks like the Chats title bar, status shown like rows (switch wizard/thread-title-bar, off)
- wizard-ux#2404 [feature] Strong suggestion: tinted tag icons in Chats for everyone (switch wizard/inbox-tinted-icons removed)
- wizard-ux#2405 [feature] Strong suggestion: Welcome goes on right after Tinfoil Connect while the private agent finishes (switch wizard/private-agent-ahead, off)
- wizard-ux#2406 [feature] Strong suggestion: Messenger always ends the phone app menu's Recent for everyone (switch wizard/messenger-recent removed)
- wizard-ux#2407 [fix] Recommended fix: an idle phone shell stops redrawing; the resting orb stays still and idle timers drop from ~16 to under 2 a second (Phone 0.10.106)
- wizard-ux#2408 [feature] Strong suggestion: the open chat's header looks like the Chats title bar for everyone (switch wizard/thread-title-bar removed)
- wizard-ux#2411 [fix] Recommended fix: the phone's native loops rest while the app is open, and the push line pings every 4 minutes
- wizard-ux#2412 [fix] Recommended fix: the phone app reads in one burst every 30 s while open and not at all in the background
- wizard-ux#2414 [fix] Recommended fix: reply buttons in one reply work as one form; nothing is sent until every question has a pick
- wizard-ux#2415 [feature] Strong suggestion: list box switch wizard/messenger-default (Messenger on every new Wizard, off)
- wizard-ux#2416 [fix] Recommended fix: Smart inbox is the one switch for the attention vote's move (folds attention-votes' issues in)
- wizard-ux#2417 [fix] Recommended fix: Smart inbox learns from Didn't need me / Should've notified me; later chats of the same kind follow the votes
- wizard-ux#2418 [fix] Recommended fix: a tag's chat list names the tag once, back sits in its title row
- wizard-ux#2419 [fix] Recommended fix: the phone apps menu's Recent lists recently used and open apps, and × closes one
- wizard-ux#2420 [fix] Recommended fix: the AI chats pill bar sits centred between the left edge and the + on the phone
- wizard-ux#2421 [fix] Recommended fix: the Apps column's installing row shows the shell's round ring, not a turning square
- wizard-ux#2422 [feature] Strong suggestion: Chats rows show one clear status mark, the open arc in Sent › Working (switch wizard/status-marks, off)
- wizard-ux#2423 [fix] Recommended fix: the chats pane's top row always shows the box name in full
- wizard-ux#2424 [fix] Recommended fix: Welcome's Set up private AI says Tinfoil is installed but has no page here, and where to look when the Store can't be reached
- wizard-ux#2426 [feature] Strong suggestion: the bottom bar shows an app's short name, so WizardOS Tracker reads Tracker (switch wizard/app-short-names, off)
- wizard-ux#2428 [fix] Recommended fix: the phone bar's Messenger slot never takes ChatGPT or another AI connection app; empty, it offers Messenger
- wizard-ux#2430 [fix] Recommended fix: App Store and shell say "Your Wizard is updating" during a WizardOS update
- wizard-ux#2431 [maintenance] Maintenance: COMPONENTS.md back under its 14800-byte cap
- wizard-ux#2432 [fix] Recommended fix: Forward to Wizard no longer restarts the phone app; the ignored-taps check only reports (Phone 0.10.108)
- wizard-ux#2433 [fix] Recommended fix: the App Store finishes loading on boxes with the browser boundary on
- wizard-agent-service#816 [feature] Strong suggestion: the orb's screen context reaches the agent (YouTube transcript window, app and visible text)
- wizard-agent-service#818 [maintenance] Maintenance: parity entry for the Smart inbox check thread (wizard-ux#2316)
- wizard-agent-service#819 [maintenance] Maintenance: parity entry for the Smart inbox helper ask (wizard-ux#2320)
- wizard-agent-service#820 [fix] Recommended fix: reply-button taps never mark a chat urgent, and an auto pin can be unpinned
- wizard-agent-service#821 [maintenance] Maintenance: agent parity entry for tinted tag icons in Chats (wizard-ux switch wizard/inbox-tinted-icons)
- wizard-agent-service#822 [maintenance] Maintenance: agent parity says tinted tag icons are on for everyone (wizard-ux switch removed)
- wizard-agent-service#823 [feature] Strong suggestion: Tinfoil Connect answers before the private agent's build, and the runtime fetches its images ahead (switch wizard/private-agent-ahead, off)
- wizard-agent-service#824 [fix] Recommended fix: phones hold one change-number long-poll instead of polling the chat list every 15 s
- wizard-agent-service#825 [fix] Recommended fix: the private agent can load wizard-guide, so its first chat shows the five choices
- wizard-agent-service#826 [maintenance] Maintenance: agent parity notes reply buttons work as one form
- wizard-agent-service#827 [fix] Recommended fix: the attention-vote list says what each voted thread was, so Smart inbox can learn from the votes
- wizard-agent-service#828 [fix] Recommended fix: a new Wizard agent introduces itself as the owner's Wizard, not Hermes Agent
- wizard-agent-service#829 [maintenance] Maintenance: parity entry says a tag's chat list names the tag once (wizard-ux#2349)
- wizard-agent-service#830 [maintenance] Maintenance: agent parity lists Chats status marks (wizard-ux#2354)
- wizard-agent-service#831 [fix] Recommended fix: catch me up asks with buttons instead of 'Reply clear or clear except N'
- wizard-agent-service#834 [feature] Strong suggestion: the app list passes an app's short_name on so the bottom bar can show "Tracker"
- wizard-agent-service#837 [fix] Recommended fix: a 4 GB Wizard can import Hermes history again; with no agent memory limit the guard stops only when the Wizard is almost out
- wizard-app-manager#1303 [fix] Recommended fix: a fresh install puts Tinfoil on the box, so Welcome's private AI Yes opens its sign-in at once
- wizard-app-manager#1304 [maintenance] Maintenance: mirror WizardOS 0.3.596 onto latest (release train)
- wizard-app-manager#1305 [maintenance] Maintenance: mirror WizardOS 0.3.597 onto latest (release train)
- wizard-app-manager#1306 [maintenance] Maintenance: mirror WizardOS 0.3.598 onto latest (release train)
- wizard-app-manager#1307 [maintenance] Maintenance: mirror WizardOS 0.3.599 onto latest (release train)
- wizard-app-manager#1308 [maintenance] Maintenance: mirror WizardOS 0.3.600 onto latest (release train)
- wizard-app-manager#1309 [maintenance] Maintenance: mirror WizardOS 0.3.601 onto latest (release train)
- wizard-app-manager#1310 [maintenance] Maintenance: mirror WizardOS 0.3.602 onto latest (release train)
- wizard-app-manager#1311 [fix] Recommended fix: a fresh box's Inbox no longer opens with the sealed-window upgrade note
- wizard-app-manager#1312 [maintenance] Maintenance: mirror WizardOS 0.3.603 onto latest (release train)
- wizard-app-manager#1313 [fix] Recommended fix: an Agent Service update on an alongside box no longer stops at 'could not record alongside mode'
- wizard-app-manager#1314 [maintenance] Maintenance: mirror WizardOS 0.3.604 onto latest (release train)
- wizard-app-manager#1315 [maintenance] Maintenance: mirror WizardOS 0.3.605 onto latest (release train)
- wizard-app-manager#1316 [feature] Strong suggestion: Messenger on every new Wizard as a default app (switch wizard/messenger-default, off)
- wizard-app-manager#1317 [maintenance] Maintenance: mirror WizardOS 0.3.606 onto latest (release train)
- wizard-app-manager#1318 [maintenance] Maintenance: mirror WizardOS 0.3.607 onto latest (release train)
- wizard-app-manager#1319 [maintenance] Maintenance: mirror WizardOS 0.3.608 onto latest (release train)
- wizard-app-manager#1320 [maintenance] Maintenance: mirror WizardOS 0.3.609 onto latest (release train)
- wizard-app-manager#1321 [fix] network: skip containers/networks removed between list and inspect
- wizard-app-manager#1322 [maintenance] Maintenance: mirror WizardOS 0.3.610 onto latest (release train)
- wizard-app-manager#1323 [feature] Strong suggestion: apps.json carries an app's short_name so the bottom bar can show "Tracker"
- wizard-app-manager#1324 [maintenance] Maintenance: mirror WizardOS 0.3.611 onto latest (release train)
- wizard-app-manager#1325 [maintenance] Maintenance: mirror WizardOS 0.3.612 onto latest (release train)

## Evidence

## Installed upgrade 0.3.596 → 0.3.615 on a disposable KVM guest

**Result: PASSED** (20261205T075911Z → 20261205T081201Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.6 (2026.9.24) · stable · local a6d60eda2aa6) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `e58c32b22d2d0307…`.

- Install 0.3.596 (public command, agent-run, `WIZARD_STRICT=1`): done in 493 s; release.json 0.3.596 pinned.
- Upgrade to 0.3.615: done in 153 s; release.json 0.3.615 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `a5296b1f…`, .env `41e613e5…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T08:05:08.903977676Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-05T08:05:08.717102191Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T08:03:45.594452647Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-05T08:03:45.410005264Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T08:05:31.240660751Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-05T08:05:31.407956792Z
runtipi sha256:7ababd962fb8288c2ed297daae1145b8a6d45dbc2696ca470631cc0ee519bd92 2026-12-05T08:08:44.224671458Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-05T08:00:30.331492711Z
runtipi-queue sha256:c71e1fed771e837b535e8dc6f54f09b6048190b71e85003d02afc07e6542f0df 2026-12-05T08:00:30.52186812Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-05T08:00:45.714387253Z
runtipi-wizard-release-index-1 sha256:7ababd962fb8288c2ed297daae1145b8a6d45dbc2696ca470631cc0ee519bd92 2026-12-05T08:08:40.427546378Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T08:05:18.14352117Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-05T08:05:17.963695507Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T08:03:29.796484577Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-05T08:03:29.62713206Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:4950bd0129821a97d8c8d0b0b1f1b8862236e53e46db5cd603ca2480b6f40b97 2026-12-05T08:10:10.867360955Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T08:09:00.81735162Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-05T08:09:00.375809173Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T08:04:55.104878217Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-05T08:04:54.897962729Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-05T08:06:23.056289678Z
wizard-ux_wizardapps-wizard-ux-1 sha256:fa114d45c2de925f3691be3717e9cf6279d0d3168e9d5473bc4beef0b7776907 2026-12-05T08:09:59.286953663Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-05T08:06:06.25395831Z
```
</details>
