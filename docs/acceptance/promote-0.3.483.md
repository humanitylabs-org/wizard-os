# Promote 0.3.483 (release train)

## Why

- 0.3.483 carries hotfix wizard-ux#2062, wizard-ux#2062: hotfix lane (wizard-os#434), shortened soak with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.464 → 0.3.483)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2013 [fix] Recommended fix: Archive and Snooze a thread while it is still working
- wizard-ux#2016 [fix] Recommended fix: an agent opened from the phone Apps panel opens in the Apps section, Chats stays as it was
- wizard-ux#2018 [fix] Recommended fix: the phone app no longer flashes the Tailscale guide while Tailscale is connecting (Phone 0.10.81)
- wizard-ux#2019 [fix] Recommended fix: the phone's recovery card keeps "Diagnostics sent" on screen (Phone 0.10.81)
- wizard-ux#2020 [feature] Strong suggestion: agent approvals on for everyone (switch wizard/agent-approvals removed)
- wizard-ux#2021 [fix] Recommended fix: a background task you reply to before its thread loads leaves Inbox at once
- wizard-ux#2022 [feature] Strong suggestion: a new channel gets a fitting emoji for everyone (switch wizard/channel-auto-emoji removed)
- wizard-ux#2023 [feature] Strong suggestion: Settings › Privacy and private mode for everyone (switch wizard/private-mode removed)
- wizard-ux#2024 [feature] Strong suggestion: AI-picked emoji for new channels on for everyone (wizard/channel-model-emoji removed)
- wizard-ux#2025 [feature] Strong suggestion: AI apps sidebar Running view on for everyone (switch wizard/ai-apps-running removed)
- wizard-ux#2026 [feature] Strong suggestion: Wizard for Mac's own updates in About & updates for everyone (switch wizard/mac-app-updates removed)
- wizard-ux#2027 [feature] Strong suggestion: Share's People row reads Messenger's people from the box for everyone (switch wizard/share-people-box removed)
- wizard-ux#2028 [feature] Strong suggestion: private routing in the shell on for everyone (switch wizard/private-routing removed)
- wizard-ux#2029 [fix] Recommended fix: an open thread on the desktop no longer writes its read state in a loop
- wizard-ux#2030 [feature] Strong suggestion: location for Maps on for everyone (switch wizard/app-location removed, Phone 0.10.82)
- wizard-ux#2031 [feature] Strong suggestion: attach menu icons on for everyone (switch wizard/attach-menu-icons removed)
- wizard-ux#2032 [feature] Strong suggestion: shorter app updates on for everyone (switch wizard/shorter-app-updates removed)
- wizard-ux#2033 [feature] Strong suggestion: agent access under the browser boundary on for everyone (switch wizard/boundary-agent-access removed)
- wizard-ux#2034 [feature] Strong suggestion: Messenger icon count in the One UI corner badge for everyone (switch wizard/phone-badge-look removed, Phone 0.10.83)
- wizard-ux#2035 [feature] Strong suggestion: backup health in Resources on for everyone (switch wizard/backup-health removed)
- wizard-ux#2036 [feature] Strong suggestion: install sheet recommends private AI for everyone (switch wizard/private-ai-nudge removed)
- wizard-ux#2037 [feature] Strong suggestion: Result reader leaves Try new features, on for everyone (switch wizard/result-reader removed)
- wizard-ux#2038 [feature] Strong suggestion: feature counts are shared only after the owner says Share, for everyone (wizard/feature-counts-ask removed)
- wizard-ux#2039 [maintenance] Maintenance: phone release lanes on for everyone (drop WOS_RELEASE_LANES switch)
- wizard-ux#2040 [feature] Strong suggestion: Add an app search finds App Store apps for everyone (switch wizard/app-picker-store-search removed)
- wizard-ux#2041 [feature] Strong suggestion: home-screen apps open on their last screen without Connecting, for everyone (switch wizard/pin-instant-open removed, Phone 0.10.84)
- wizard-ux#2042 [feature] Strong suggestion: tap-to-pick reply buttons for everyone (switch wizard/first-chat-goals removed)
- wizard-ux#2043 [feature] Strong suggestion: Setup's Get set up list is on for everyone (switch wizard/get-set-up removed)
- wizard-ux#2044 [feature] Strong suggestion: Pin to top in Inbox on for everyone (switch wizard/inbox-pin-top removed)
- wizard-ux#2045 [feature] Strong suggestion: tap-to-answer buttons in agent replies for everyone (switch wizard/reply-buttons removed)
- wizard-ux#2046 [feature] Strong suggestion: phone Apps panel and hold-for-nine switcher on for everyone (switch wizard/apps-panel removed)
- wizard-ux#2048 [fix] Recommended fix: Favorites and Recent edits on one phone no longer erase another phone's edit
- wizard-ux#2049 [feature] Strong suggestion: new chat quick links on for everyone (switch wizard/new-chat-chips removed)
- wizard-ux#2056 [fix] Recommended fix: Tailscale off under an open Wizard shows the Tailscale guide at once (Phone 0.10.85)
- wizard-ux#2057 [feature] Strong suggestion: Share feature counts moves to Settings › Privacy (switch wizard/feature-counts-privacy, off)
- wizard-ux#2058 [fix] Recommended fix: a saved Ready thread opens at once after the phone comes back, and resuming no longer downloads every schedule
- wizard-ux#2060 [fix] Recommended fix: a notification stack in Chats shows every waiting item from a source, up to 50
- wizard-ux#2062 [fix] Recommended fix: Podcasts speed works on the phone's media player (rate command)
- wizard-ux#2065 [feature] Strong suggestion: one reply card for Needs you and the summary, full text, Show more / Show less (switch wizard/reply-card, off)
- wizard-ux#2066 [feature] Strong suggestion: Chats Archive stays archived like TG style, and says when the agent brought a chat back (switch wizard/archive-hold, off)
- wizard-ux#2067 [feature] Strong suggestion: app notifications reach a locked Android phone within seconds, for everyone (switch wizard/phone-push removed, Phone 0.10.87)
- wizard-ux#2068 [feature] Strong suggestion: phone media player for Music and Podcasts on for everyone (switch wizard/lock-screen-player removed)
- wizard-ux#2069 [feature] Strong suggestion: chat replies reach the Android phone under Chats for everyone (switch wizard/phone-chat-replies removed)
- wizard-ux#2070 [feature] Strong suggestion: the phone app opens in recovery mode after a frozen or unfinished start, for everyone (switch wizard/phone-recovery-mode removed, Phone 0.10.88)
- wizard-ux#2071 [fix] Recommended fix: keep Claude sign-in controls clickable
- wizard-ux#2074 [feature] Strong suggestion: reply buttons on the folded reply card (switch wizard/reply-card-buttons, off)
- wizard-ux#2075 [feature] Strong suggestion: Try new features in groups by where the owner notices them (switch wizard/feature-groups, off)
- wizard-ux#2076 [maintenance] Maintenance: remove the dropped Archive on top switch (miguel/archive-top) and its code
- wizard-ux#2085 [feature] Strong suggestion: Chats rows show a subject emoji avatar like TG style (switch wizard/chat-avatars, off)
- wizard-ux#2086 [feature] Strong suggestion: no agent name on chat rows for a one-agent owner (switch wizard/single-agent-names)
- wizard-agent-service#704 [fix] Recommended fix: the memory proof runs on Hermes v0.22+ engines (backups 0600, import into the stopped home)
- wizard-agent-service#720 [fix] Recommended fix: new agents get the approved Hermes v0.23.3 engine with memory built in (lock copy)
- wizard-agent-service#722 [feature] Strong suggestion: container agent approvals on for everyone (switch wizard/agent-approvals removed)
- wizard-agent-service#723 [feature] Strong suggestion: an agent's new channel gets a fitting emoji for everyone (switch wizard/channel-auto-emoji removed)
- wizard-agent-service#724 [feature] Strong suggestion: private mode on for everyone (switch wizard/private-mode removed), no orb words to the standard agent with a private default
- wizard-agent-service#725 [feature] Strong suggestion: private routing and private mode edges on for everyone (switch wizard/private-routing removed)
- wizard-agent-service#727 [fix] Recommended fix: a new chat keeps its opener words as the placeholder when an app is only mentioned in passing
- wizard-agent-service#728 [feature] Strong suggestion: the result reader files every finished background run, on for everyone (switch wizard/result-reader removed)
- wizard-agent-service#729 [feature] Strong suggestion: five-choice first chat on for everyone (switch wizard/first-chat-goals removed)
- wizard-agent-service#731 [feature] Strong suggestion: every agent is told about tap-to-answer buttons (switch wizard/reply-buttons removed)
- wizard-agent-service#732 [fix] Recommended fix: Chats list rebuilds stop re-reading unchanged threads, and stalled windows name what held the thread (issue 584 round 5)
- wizard-agent-service#733 [fix] Recommended fix: phone Apps panel Favorites and Recent edits from two phones both stick (item operations)
- wizard-agent-service#734 [fix] Recommended fix: wizard-os plugin fixes reach boxes where the plugin was installed pinned by hermes
- wizard-agent-service#735 [feature] Strong suggestion: every agent is told how to answer the new chat quick links (switch wizard/new-chat-chips removed)
- wizard-agent-service#736 [fix] Recommended fix: Snooze reads only its own schedules, and one thread's detail read can vouch for its saved copy
- wizard-agent-service#737 [feature] Strong suggestion: Archive stays archived: a reply to the run that was going no longer re-opens the chat (switch wizard/archive-hold, off)
- wizard-agent-service#738 [fix] Recommended fix: the Chats title index (fields=slim) no longer answers 502 when a thread holds a cut-off attachment marker
- wizard-agent-service#739 [feature] Strong suggestion: chat replies reach the phone under Chats for everyone (switch wizard/phone-chat-replies removed)
- wizard-agent-service#740 [maintenance] Maintenance: agent parity row for Chats subject avatars (wizard-ux switch wizard/chat-avatars)
- wizard-app-manager#1109 [fix] Recommended fix: the shared Hermes lock moves to v0.23.3-wizard3; For everyone and For testers both keep installing
- wizard-app-manager#1111 [maintenance] Maintenance: mirror WizardOS 0.3.465 onto latest (release train)
- wizard-app-manager#1112 [maintenance] Maintenance: mirror WizardOS 0.3.466 onto latest (release train)
- wizard-app-manager#1113 [fix] Recommended fix: wam links --dry-run prints its plan instead of crashing
- wizard-app-manager#1114 [feature] Strong suggestion: shorter app updates on for everyone (switch wizard/shorter-app-updates removed)
- wizard-app-manager#1116 [maintenance] Maintenance: mirror WizardOS 0.3.467 onto latest (release train)
- wizard-app-manager#1117 [fix] Recommended fix: wam doctor and the session remount timer read the override YAML, not quoted text
- wizard-app-manager#1118 [feature] Strong suggestion: backup health in Resources on for everyone (switch wizard/backup-health removed)
- wizard-app-manager#1120 [feature] Strong suggestion: the Wizard guide's first chat is five choices for everyone (switch wizard/first-chat-goals removed)
- wizard-app-manager#1125 [maintenance] Maintenance: mirror WizardOS 0.3.473 onto latest (release train)
- wizard-app-manager#1126 [maintenance] Maintenance: mirror WizardOS 0.3.474 onto latest (release train)
- wizard-app-manager#1127 [maintenance] Maintenance: mirror WizardOS 0.3.475 onto latest (release train)
- wizard-app-manager#1128 [fix] Recommended fix: phone app updates stuck at 0.10.71 on every box
- wizard-app-manager#1129 [maintenance] Maintenance: mirror WizardOS 0.3.476 onto latest (release train)
- default app agent: hermes-agent 5876502e 2026.9.24-wizard3 -> hermes-agent 63df40f0 0.23.3-wizard3
- hermes changed

## Evidence

## Installed upgrade 0.3.464 → 0.3.483 on a disposable KVM guest

**Result: PASSED** (20261130T084014Z → 20261130T085243Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.5 (2026.9.24) · stable · local a428f5344f77) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `00168ae4e6f3e971…`.

- Install 0.3.464 (public command, agent-run, `WIZARD_STRICT=1`): done in 474 s; release.json 0.3.464 pinned.
- Upgrade to 0.3.483: done in 154 s; release.json 0.3.483 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `aa2c48d3…`, .env `99aa8839…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-30T08:46:04.811959882Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-11-30T08:46:04.610300555Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-30T08:44:44.91116234Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-11-30T08:44:44.721582588Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-30T08:46:26.75412618Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-11-30T08:46:27.033317445Z
runtipi sha256:230b5149f375d30bd7519b9035c4cbb4fff1b165c76fc4bbe49f14d565a8775e 2026-11-30T08:49:38.754329792Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-11-30T08:41:28.875655366Z
runtipi-queue sha256:a6b49ed79df2bc842eb3df93bdf5250d1abed236350b3e4560932e805253946c 2026-11-30T08:41:29.048764033Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-11-30T08:41:44.266311848Z
runtipi-wizard-release-index-1 sha256:230b5149f375d30bd7519b9035c4cbb4fff1b165c76fc4bbe49f14d565a8775e 2026-11-30T08:49:35.017866279Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-30T08:46:13.768780252Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-11-30T08:46:13.572887999Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-30T08:44:30.14229845Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-11-30T08:44:29.975020685Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:7601ca477cf9b9b4fc18cfaf0bf147a4f1af0f45dc1250fae02040139a3f48ea 2026-11-30T08:51:07.720818732Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-30T08:45:27.909301191Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:629c29911e68b2088e43ccdd21c0c8d57841eb021bc7951bbf9e2e2087e40924 2026-11-30T08:45:27.615367732Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-30T08:45:50.957838365Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-11-30T08:45:50.728854376Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-11-30T08:47:20.072010467Z
wizard-ux_wizardapps-wizard-ux-1 sha256:3c62de841a8dd4569a901fe94e0406edb6069439ec47de0e558beda5593c720f 2026-11-30T08:51:01.682752498Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-11-30T08:47:04.629481676Z
```
</details>
