# Promote 0.3.500 (release train)

## Why

- 0.3.500 carries hotfix wizard-ux#2133, wizard-ux#2113, wizard-ux#2108, wizard-ux#2110, wizard-ux#2101, wizard-agent-service#745, wizard-ux#2100, wizard-agent-service#744, wizard-ux#2100: hotfix lane (wizard-os#434), shortened soak with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.483 → 0.3.500)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2004 [feature] Strong suggestion: apps the agent builds install with one owner tap for everyone — the App Store's Install sheet for agent-build links (switch wizard/install-agent-builds removed)
- wizard-ux#2089 [feature] Strong suggestion: Chats Archive and Snooze at the open chat's top right, no Archive icon on every row (switch wizard/header-actions, off)
- wizard-ux#2090 [feature] Strong suggestion: Chats tabs Inbox / Sent / Tags across the top, like TG style (switch wizard/top-tabs, off)
- wizard-ux#2091 [feature] Strong suggestion: Chats header like TG style: Catch me up and Archived on top, search bar always there (switch wizard/tg-list-header, off)
- wizard-ux#2093 [feature] Strong suggestion: Chats shows the model as a pill at the top right of the chat header (switch wizard/header-model, off)
- wizard-ux#2094 [feature] Strong suggestion: Chats sized like TG style, list rows and thread bubbles (switch wizard/tg-sizing, off)
- wizard-ux#2095 [feature] Strong suggestion: catch me up clears Sent for everyone (switch wizard/catch-up-sent removed)
- wizard-ux#2098 [fix] Recommended fix: Store Remove sheet says the app's data on this Wizard is kept
- wizard-ux#2100 [fix] Recommended fix: Archive, Snooze and Back from a linked thread keep Daily's reading place, also when its newest post needs you
- wizard-ux#2101 [fix] Recommended fix: desktop Chats uses the phone's title ▾ switcher, no bottom Inbox · Tags · Sent bar
- wizard-ux#2102 [feature] Strong suggestion: desktop Chats docks on the left and Messenger on the right at phone width (switch wizard/twin-panels, off)
- wizard-ux#2103 [feature] Strong suggestion: Chats and Messenger look like a matched pair (switch wizard/matched-chats, off)
- wizard-ux#2104 [feature] Strong suggestion: restored desks out of view load their app only when first shown (switch wizard/lazy-desk-frames, off)
- wizard-ux#2105 [maintenance] Maintenance: remove the dropped side-button Agent chat switch (wizard/assist-agent-note removed, Phone 0.10.89)
- wizard-ux#2108 [fix] Recommended fix: an orb take never leaves a Bluetooth speaker in call mode on Android (Phone 0.10.89)
- wizard-ux#2109 [feature] Strong suggestion: apps can borrow the meeting mic for a short take, so Search's mic works while Recorder records (switch wizard/app-mic-loan, off)
- wizard-ux#2110 [maintenance] Maintenance: Phone 0.10.90: release the orb Bluetooth call-mode fix in an APK
- wizard-ux#2113 [fix] Recommended fix: long phone recordings save without "storage timed out" once the audio is on the box
- wizard-ux#2114 [feature] Strong suggestion: Didn't need me / Should've notified me at the end of a chat (switch wizard/attention-votes, off)
- wizard-ux#2116 [maintenance] Maintenance: remove the dropped model-in-the-chat-header switch (wizard/header-model) and its code
- wizard-ux#2118 [fix] Recommended fix: Matched Chats no longer wears the header model pill or any switch the owner turned off
- wizard-ux#2127 [feature] Strong suggestion: phone hides the bottom bar while a chat is open (switch wizard/thread-no-bar, off)
- wizard-ux#2128 [feature] Strong suggestion: phone Chats shows Inbox and its count once, on the tab (switch wizard/inbox-once, off)
- wizard-ux#2129 [feature] Strong suggestion: desktop Chats + Messenger view, a third view beside AI apps and Desks (switch wizard/chats-messenger-view, off)
- wizard-ux#2130 [feature] Strong suggestion: Copy, Share and Reply in a message's long-press / right-click menu, only the time under it (switch wizard/message-menu, off)
- wizard-ux#2133 [fix] Recommended fix: one orb dictation take types its words once (Phone 0.10.91)
- wizard-ux#2134 [feature] Strong suggestion: working chats wait in Sent, not in a Working section of Inbox (switch wizard/working-in-sent)
- wizard-ux#2135 [feature] Strong suggestion: Chats sort and Archived move into the filter menu, Catch me up alone in the header (switch wizard/filter-menu, off)
- wizard-ux#2136 [feature] Strong suggestion: Chats on its own home-screen icon in the Android app, full screen without the bottom bar (switch wizard/chats-home-icon, off; Phone 0.10.92)
- wizard-ux#2137 [feature] Strong suggestion: phone Chats search bar hidden until you pull down (switch wizard/search-pull, off)
- wizard-ux#2138 [fix] Recommended fix: the open chat's row is clearly highlighted beside its thread, like Messenger
- wizard-ux#2139 [feature] Strong suggestion: desktop links wait on a peek card at the right edge instead of opening beside the chat (switch wizard/link-peek, off)
- wizard-ux#2140 [feature] Strong suggestion: a long reply shows its summary card or the full reply, never both (switch wizard/reply-card-swap, off)
- wizard-ux#2142 [fix] Recommended fix: Try new features names who filed each switch, not "by James" for all
- wizard-agent-service#741 [maintenance] Maintenance: agent parity note for Chats tabs at the top (wizard-ux#2081)
- wizard-agent-service#742 [maintenance] Maintenance: parity entry for the Chats header's Catch me up (wizard-ux#2082)
- wizard-agent-service#743 [feature] Strong suggestion: catch me up clears Sent for everyone (switch wizard/catch-up-sent removed)
- wizard-agent-service#744 [maintenance] Maintenance: reading-position parity cell covers Archive, Snooze and Back over a Needs you post
- wizard-agent-service#745 [maintenance] Maintenance: parity entry for the desktop Chats switcher (wizard-ux#2097)
- wizard-agent-service#747 [feature] Strong suggestion: attention votes ('Didn't need me' / 'Should've notified me') are stored and teach the Inbox triage
- wizard-agent-service#749 [fix] Recommended fix: Philosopher never marks a thread needs you
- wizard-agent-service#750 [maintenance] Maintenance: agent parity entry for attention votes (wizard-ux#2112)
- wizard-agent-service#751 [maintenance] Maintenance: agent-parity entry for the chat message menu (wizard-ux#2122)
- wizard-agent-service#752 [maintenance] Maintenance: agent parity note for Sort and Archived in the Chats filter menu (wizard-ux#2124)
- wizard-agent-service#753 [maintenance] Maintenance: agent parity entry for Chats on its own home-screen icon
- wizard-agent-service#754 [maintenance] Maintenance: agent-parity entry for Summary or full reply (wizard-ux switch wizard/reply-card-swap)
- wizard-agent-service#755 [maintenance] Maintenance: agent-parity entry for the open chat's row beside its thread (wizard-ux#2126)
- wizard-app-manager#1131 [maintenance] Maintenance: mirror WizardOS 0.3.478 onto latest (release train)
- wizard-app-manager#1132 [maintenance] Maintenance: mirror WizardOS 0.3.479 onto latest (release train)
- wizard-app-manager#1133 [maintenance] Maintenance: mirror WizardOS 0.3.480 onto latest (release train)
- wizard-app-manager#1134 [maintenance] Maintenance: mirror WizardOS stable 0.3.464 (release train, feature)
- wizard-app-manager#1135 [maintenance] Maintenance: mirror WizardOS 0.3.481 onto latest (release train)
- wizard-app-manager#1136 [maintenance] Maintenance: mirror WizardOS 0.3.482 onto latest (release train)
- wizard-app-manager#1139 [fix] Recommended fix: removing an app keeps its data (wam uninstall --delete-data deletes it)
- wizard-app-manager#1141 [maintenance] Maintenance: mirror WizardOS 0.3.485 onto latest (release train)
- wizard-app-manager#1142 [maintenance] Maintenance: mirror WizardOS 0.3.486 onto latest (release train)
- wizard-app-manager#1143 [maintenance] Maintenance: mirror WizardOS 0.3.487 onto latest (release train)
- wizard-app-manager#1145 [fix] Recommended fix: an app update whose download drops is tried again instead of failing for a week

## Evidence

## Installed upgrade 0.3.483 → 0.3.500 on a disposable KVM guest

**Result: PASSED** (20261201T022012Z → 20261201T023134Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.5 (2026.9.24) · stable · local a428f5344f77) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `f5767059cc449fee…`.

- Install 0.3.483 (public command, agent-run, `WIZARD_STRICT=1`): done in 427 s; release.json 0.3.483 pinned.
- Upgrade to 0.3.500: done in 123 s; release.json 0.3.500 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `aa2c48d3…`, .env `c5cc697e…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:25:35.913299829Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-01T02:25:35.768680193Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:24:25.586037231Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-01T02:24:25.446048321Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:25:58.111608515Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-01T02:25:58.303294561Z
runtipi sha256:230b5149f375d30bd7519b9035c4cbb4fff1b165c76fc4bbe49f14d565a8775e 2026-12-01T02:28:46.89353503Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-01T02:21:15.376872236Z
runtipi-queue sha256:a6b49ed79df2bc842eb3df93bdf5250d1abed236350b3e4560932e805253946c 2026-12-01T02:21:15.513018977Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-01T02:21:30.662750046Z
runtipi-wizard-release-index-1 sha256:230b5149f375d30bd7519b9035c4cbb4fff1b165c76fc4bbe49f14d565a8775e 2026-12-01T02:28:43.510062508Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:25:44.589005758Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-01T02:25:44.463737352Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:24:13.590644997Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-01T02:24:13.450246332Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:d87d6b9a44cf59c658fa859a1ce0a3ce2c62185dafc34499abf28c1b23dfab76 2026-12-01T02:29:56.270987287Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:25:02.978287303Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:629c29911e68b2088e43ccdd21c0c8d57841eb021bc7951bbf9e2e2087e40924 2026-12-01T02:25:02.698068766Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-01T02:25:21.405864674Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-01T02:25:21.246155077Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-01T02:26:44.667621625Z
wizard-ux_wizardapps-wizard-ux-1 sha256:f10950d31a168536802059741eacc021a7866cbbe47a464361dba6f30e86e149 2026-12-01T02:29:50.813217791Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-01T02:26:32.270560506Z
```
</details>
