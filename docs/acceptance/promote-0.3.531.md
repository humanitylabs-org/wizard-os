# Promote 0.3.531 (release train)

## Why

- 0.3.531 carries hotfix wizard-ux#2169, wizard-ux#2151: hotfix lane (wizard-os#434), shortened soak with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.500 → 0.3.531)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#1850 [feature] Strong suggestion: skins are a look only for everyone (switch wizard/skins-look-only removed)
- wizard-ux#1872 [feature] Strong suggestion: switch for the agent's browser takeover (Google setup)
- wizard-ux#2143 [feature] Strong suggestion: Check for updates in About & updates (switch wizard/os-check-updates, off)
- wizard-ux#2144 [fix] Recommended fix: recording a voice reply in an open chat keeps its buttons off the message box
- wizard-ux#2145 [feature] Strong suggestion: Chats search is a small icon that opens in the header (switch wizard/search-icon, off)
- wizard-ux#2151 [feature] Strong suggestion: Chats becomes AI chats with a one-row header: tabs, Catch me up, search and filter (switch wizard/ai-chats, off)
- wizard-ux#2152 [fix] Recommended fix: resizing a Chats + Messenger column no longer reloads Messenger
- wizard-ux#2153 [feature] Strong suggestion: desktop dock position and pinned chats replace the three Shell views (switch wizard/desktop-dials, off)
- wizard-ux#2154 [fix] Recommended fix: quick links and Catch me up look pressed on the tap, and the new chat shows Working at once
- wizard-ux#2155 [fix] Recommended fix: a reply-button tap shows and sends at once
- wizard-ux#2157 [fix] Recommended fix: About & updates says when the update waits for the agent
- wizard-ux#2162 [maintenance] Maintenance: remove the dropped Search on pull switch (wizard/search-pull) and its code
- wizard-ux#2164 [feature] Strong suggestion: AI chats and Human chats look like twins: one title each, no X, one row (switch wizard/twin-chats, off)
- wizard-ux#2168 [feature] Strong suggestion: phone bar says AI / Humans, the two lists drop their title bar and X, one top row that always fits (switch wizard/phone-chat-bar, off)
- wizard-ux#2169 [fix] Recommended fix: owner corrections guard accepts James's approval on the issue a PR links
- wizard-ux#2171 [feature] Strong suggestion: Mark done archives when nothing else waits and tells the agent (switch)
- wizard-ux#2173 [fix] Recommended fix: Chats switcher shows every other agent and shows when the grid scrolls
- wizard-ux#2176 [feature] Strong suggestion: desktop Back to the thread you clicked a link in, beside the thread title (switch wizard/desktop-link-back, off)
- wizard-ux#2178 [feature] Strong suggestion: Settings gets one plainly named page per thing, and Home is the cards you pin from Settings (switch wizard/settings-home, off)
- wizard-ux#2188 [fix] Recommended fix: desktop Archived lists the archived chats on the left, like Inbox and Sent
- wizard-ux#2189 [fix] Recommended fix: the chat's mic keeps recording on the Android app (no jump under the thumb, no ghost send, an interrupted take stays kept)
- wizard-ux#2190 [fix] Recommended fix: an app link tapped inside Wizard opens the app inside Wizard, not in its own Android window
- wizard-ux#2191 [fix] Recommended fix: Archive asks before hiding a chat that waits on you, ⌥E never archives from a text field
- wizard-ux#2193 [fix] Recommended fix: a copied selection in a chat keeps its list numbers and bullets
- wizard-ux#2194 [feature] Strong suggestion: attention votes move the thread (Didn't need me to Sent, Should've notified me to Inbox)
- wizard-ux#2196 [feature] Strong suggestion: the attention vote is a chip on the thread's actions row, and Mark done takes Archive's place
- wizard-ux#2198 [feature] Strong suggestion: phone bar's selected tab is one capsule around icon and word (wizard/phone-bar-capsule)
- wizard-ux#2199 [feature] Strong suggestion: switch wizard/attention-triage for the box's ranked attention list and hourly ping (off)
- wizard-ux#2201 [fix] Recommended fix: a notification tapped in the pinned AI chats panel opens there
- wizard-ux#2202 [feature] Strong suggestion: switch Updates bring approved Hermes (wizard/hermes-promotion-updates, off)
- wizard-ux#2205 [fix] Recommended fix: desktop dock Bottom/Left/Right moves only the app icons, the top bar stays
- wizard-ux#2206 [fix] Recommended fix: archived threads leave Sent, also ones the list never loaded
- wizard-ux#2207 [feature] Strong suggestion: Chats shows the Tags tab only once you add a tag (switch wizard/tags-when-added, off)
- wizard-ux#2208 [feature] Strong suggestion: reply shortcuts and Save in the text selection menu (switch wizard/reply-shortcuts, off)
- wizard-ux#2209 [feature] Strong suggestion: update banner offers Open <app> when an app's unsaved work holds Reload (switch wizard/update-hold-open, off)
- wizard-ux#2210 [feature] Strong suggestion: Inbox shows the 3 things that matter now, continuously re-ranked, behind wizard/attention-triage (off)
- wizard-ux#2211 [feature] Strong suggestion: phone links tapped in a chat open in the Apps section (switch wizard/link-apps, off)
- wizard-ux#2212 [fix] Recommended fix: Didn't need me also takes a thread's waiting Inbox record to Sent
- wizard-ux#2213 [fix] Recommended fix: a hidden [SILENT] turn no longer puts an answered Daily back in Inbox
- wizard-agent-service#756 [maintenance] Maintenance: agent parity notes the Chats search icon (wizard-ux switch wizard/search-icon)
- wizard-agent-service#757 [maintenance] Maintenance: agent parity note for AI chats' one-row Chats header (wizard-ux#2146)
- wizard-agent-service#758 [maintenance] Maintenance: chat-reply-buttons parity entry says a tap sends at once
- wizard-agent-service#759 [maintenance] Maintenance: parity cell new-chat-quick-links names the pressed look and the new chat's Working row
- wizard-agent-service#760 [maintenance] Maintenance: agent parity note for AI and Humans in the phone bar (wizard-ux#2163)
- wizard-agent-service#762 [feature] Strong suggestion: Mark done tells the agent and takes the ask off every device
- wizard-agent-service#763 [fix] Recommended fix: an open Chats window no longer keeps the Agent Service busy (issue 761)
- wizard-agent-service#765 [maintenance] Maintenance: agent parity entry for the Chats switcher's agents (wizard-ux#2170)
- wizard-agent-service#767 [fix] Recommended fix: log who archived a chat, with its source, kept across restarts
- wizard-agent-service#768 [maintenance] Maintenance: agent parity notes that desktop Archived is a folder in the list
- wizard-agent-service#769 [maintenance] Maintenance: parity row for the archive ask and archive source (wizard-ux 2179)
- wizard-agent-service#770 [feature] Strong suggestion: list the newest attention vote of every thread so a vote can move the thread
- wizard-agent-service#772 [fix] Recommended fix: channel chats keep the agent's five-word post name, never the channel name
- wizard-agent-service#773 [maintenance] Maintenance: parity entry for copying a chat selection that keeps list numbers
- wizard-agent-service#774 [maintenance] Maintenance: parity entries name the vote chip on the actions row and Mark done in Archive's place
- wizard-agent-service#775 [feature] Strong suggestion: re-ranked attention list, hourly attention ping and interrupt budget behind wizard/attention-triage (off)
- wizard-agent-service#776 [maintenance] Maintenance: re-vendor hermes_lock.py with promoted()
- wizard-agent-service#777 [fix] Recommended fix: Sent rows say when their thread is archived or hidden
- wizard-agent-service#778 [feature] Strong suggestion: box keeps the owner's reply shortcuts and Save app (ui-preferences replyShortcuts, saveTo)
- wizard-agent-service#779 [maintenance] Maintenance: parity entry names the Tags tab hidden until the owner adds a tag (wizard/tags-when-added)
- wizard-agent-service#780 [maintenance] Maintenance: agent parity lists the shell's ranked Inbox (chat-attention-triage)
- wizard-app-manager#1065 [feature] Strong suggestion: the agent can run Connected accounts' one-sign-in Google setup (Human Handoff, switch wizard/human-handoff)
- wizard-app-manager#1146 [maintenance] Maintenance: mirror WizardOS 0.3.489 onto latest (release train)
- wizard-app-manager#1147 [maintenance] Maintenance: mirror WizardOS 0.3.490 onto latest (release train)
- wizard-app-manager#1150 [maintenance] Maintenance: mirror WizardOS 0.3.493 onto latest (release train)
- wizard-app-manager#1151 [maintenance] Maintenance: mirror WizardOS 0.3.494 onto latest (release train)
- wizard-app-manager#1152 [maintenance] Maintenance: mirror WizardOS 0.3.495 onto latest (release train)
- wizard-app-manager#1156 [maintenance] Maintenance: mirror WizardOS 0.3.499 onto latest (release train)
- wizard-app-manager#1157 [fix] Recommended fix: feature switches say who filed each one (filed_by)
- wizard-app-manager#1158 [feature] Strong suggestion: Check for updates reads the release channel now (POST _updates {"action":"check"})
- wizard-app-manager#1160 [maintenance] Maintenance: mirror WizardOS 0.3.501 onto latest (release train)
- wizard-app-manager#1161 [maintenance] Maintenance: mirror WizardOS 0.3.502 onto latest (release train)
- wizard-app-manager#1162 [maintenance] Maintenance: mirror WizardOS 0.3.503 onto latest (release train)
- wizard-app-manager#1163 [maintenance] Maintenance: mirror WizardOS 0.3.504 onto latest (release train)
- wizard-app-manager#1166 [fix] Recommended fix: a refused WizardOS update says why (local changes), not 'Broken pipe'
- wizard-app-manager#1168 [fix] Recommended fix: wam updates says when the update waits for the agent (draining)
- wizard-app-manager#1170 [maintenance] Maintenance: mirror WizardOS 0.3.505 onto latest (release train)
- wizard-app-manager#1171 [fix] Recommended fix: the app installer (runtipi) waits for its queue at boot and comes back on its own
- wizard-app-manager#1172 [maintenance] Maintenance: mirror WizardOS 0.3.506 onto latest (release train)
- wizard-app-manager#1173 [maintenance] Maintenance: mirror WizardOS 0.3.507 onto latest (release train)
- wizard-app-manager#1174 [maintenance] Maintenance: mirror WizardOS 0.3.508 onto latest (release train)
- wizard-app-manager#1176 [maintenance] Maintenance: mirror WizardOS 0.3.509 onto latest (release train)
- wizard-app-manager#1177 [maintenance] Maintenance: mirror WizardOS 0.3.510 onto latest (release train)
- wizard-app-manager#1178 [feature] Strong suggestion: /api/system/load also gives the server's network load (bytes per second in and out)
- wizard-app-manager#1179 [maintenance] Maintenance: mirror WizardOS 0.3.511 onto latest (release train)
- wizard-app-manager#1181 [maintenance] Maintenance: mirror WizardOS 0.3.512 onto latest (release train)
- wizard-app-manager#1183 [maintenance] Maintenance: mirror WizardOS 0.3.514 onto latest (release train)
- wizard-app-manager#1184 [maintenance] Maintenance: mirror WizardOS 0.3.515 onto latest (release train)
- wizard-app-manager#1187 [maintenance] Maintenance: mirror WizardOS 0.3.516 onto latest (release train)
- wizard-app-manager#1189 [maintenance] Maintenance: mirror WizardOS 0.3.517 onto latest (release train)
- wizard-app-manager#1190 [maintenance] Maintenance: mirror WizardOS 0.3.518 onto latest (release train)
- wizard-app-manager#1191 [maintenance] Maintenance: mirror WizardOS 0.3.519 onto latest (release train)
- wizard-app-manager#1192 [fix] Recommended fix: a root one-line install writes release.json again, so the box gets updates
- wizard-app-manager#1193 [maintenance] Maintenance: mirror WizardOS 0.3.520 onto latest (release train)
- wizard-app-manager#1194 [maintenance] Maintenance: mirror WizardOS 0.3.521 onto latest (release train)
- wizard-app-manager#1195 [maintenance] Maintenance: mirror WizardOS 0.3.522 onto latest (release train)
- wizard-app-manager#1196 [feature] Strong suggestion: WizardOS updates move existing boxes to the approved Hermes (switch wizard/hermes-promotion-updates, off)
- wizard-app-manager#1197 [maintenance] Maintenance: mirror WizardOS 0.3.523 onto latest (release train)
- wizard-app-manager#1198 [maintenance] Maintenance: mirror WizardOS 0.3.524 onto latest (release train)
- wizard-app-manager#1199 [maintenance] Maintenance: mirror WizardOS 0.3.525 onto latest (release train)
- wizard-app-manager#1200 [maintenance] Maintenance: mirror WizardOS 0.3.526 onto latest (release train)
- wizard-app-manager#1201 [maintenance] Maintenance: mirror WizardOS 0.3.527 onto latest (release train)
- wizard-app-manager#1202 [maintenance] Maintenance: mirror WizardOS 0.3.528 onto latest (release train)
- wizard-app-manager#1203 [maintenance] Maintenance: mirror WizardOS 0.3.529 onto latest (release train)
- wizard-app-manager#1204 [fix] Recommended fix: a failed WizardOS update reports why it failed, not the installer's closing advice
- wizard-app-manager#1205 [maintenance] Maintenance: mirror WizardOS 0.3.530 onto latest (release train)
- wizard-troubleshooter#43 [maintenance] Maintenance: README says installer boxes repair on their own, and names the report-only switch
- wizard-troubleshooter#44 [fix] Recommended fix: the Troubleshooter answers its own sandboxed repair page (browser owner boundary)
- wizard-troubleshooter#45 [fix] Recommended fix: the sign-in recovery card works on a sandboxed repair page (browser owner boundary)
- wizard-troubleshooter#48 [fix] Recommended fix: a repeat outage is not called fixed; the guardian asks for the cause
- wizard-troubleshooter#49 [feature] Strong suggestion: an outage that keeps coming back is named, contained and filed as one hotfix (switch, off by default)
- wizard-troubleshooter#51 [fix] Recommended fix: a usage-limit mark expires on its own and a working Claude shows ready again
- wizard-troubleshooter#52 [fix] Recommended fix: Troubleshooter says when Wizard's screens serve an older policy that stops Open Troubleshooter using its own line
- wizard-troubleshooter#54 [feature] Strong suggestion: tests that quote James's corrections can't be dropped without his yes (Troubleshooter guard check)
- wizard-troubleshooter#56 [feature] Strong suggestion: Owner corrections guard names the right test when several quote the same words, plus the AGENTS.md note
- wizard-troubleshooter#61 [maintenance] Maintenance: owner-correction marker on the one-tap Troubleshooter home test
- wizard-troubleshooter#63 [fix] Recommended fix: the Troubleshooter goes red when chats can't get a reply, and names the sign-in that needs renewing
- wizard-troubleshooter#65 [feature] Turn on for everyone: name and contain outages that keep coming back (remove recurring-cause switch)
- wizard-troubleshooter#66 [fix] Recommended fix: the Troubleshooter opens as the owner in the Mac window
- wizard-troubleshooter#67 [fix] Recommended fix: the guardian never restarts the agent while it is working on replies
- wizard-troubleshooter#70 [fix] Recommended fix: the guardian posts to your chat only when you must act, once per problem
- wizard-troubleshooter#71 [fix] Recommended fix: a clean wam links that leaves an app address as it is stops the repairs (stale memory, not an outage)
- wizard-troubleshooter#72 [fix] Recommended fix: the Troubleshooter names a stopped app installer (runtipi) and starts it with one tap

## Evidence

## Installed upgrade 0.3.500 → 0.3.531 on a disposable KVM guest

**Result: PASSED** (20261202T024739Z → 20261202T025945Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.5 (2026.9.24) · stable · local a428f5344f77) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `f5767059cc449fee…`.

- Install 0.3.500 (public command, agent-run, `WIZARD_STRICT=1`): done in 460 s; release.json 0.3.500 pinned.
- Upgrade to 0.3.531: done in 153 s; release.json 0.3.531 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `aa2c48d3…`, .env `a1a777a3…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-02T02:53:16.086654948Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-02T02:53:15.762065212Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-02T02:51:55.620369299Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-02T02:51:55.446921881Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-02T02:53:37.192530088Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-02T02:53:37.423979582Z
runtipi sha256:1aa8763e93cf4cd520c1ce0033e8803587f86c96cd4b214c7b28b45fa57ffc6a 2026-12-02T02:56:39.413178677Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-02T02:48:50.810244359Z
runtipi-queue sha256:a6b49ed79df2bc842eb3df93bdf5250d1abed236350b3e4560932e805253946c 2026-12-02T02:48:50.985063953Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-02T02:49:06.174950345Z
runtipi-wizard-release-index-1 sha256:1aa8763e93cf4cd520c1ce0033e8803587f86c96cd4b214c7b28b45fa57ffc6a 2026-12-02T02:56:35.741914837Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-02T02:53:24.726572635Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-02T02:53:24.522732846Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-02T02:51:41.851109925Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-02T02:51:41.681559127Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:5b4852e81f6d1a8332d1f476efa944c6d113bc51ddaa09cdffa8da1468e62353 2026-12-02T02:58:03.627843513Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-02T02:52:40.103247168Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:629c29911e68b2088e43ccdd21c0c8d57841eb021bc7951bbf9e2e2087e40924 2026-12-02T02:52:39.756490998Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-02T02:53:03.788936266Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-02T02:53:03.079181142Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-02T02:54:23.441770059Z
wizard-ux_wizardapps-wizard-ux-1 sha256:3491f7fe6531dd70776f0ed9768d5d39bd9901a9a6c5fbecb713e4b26553c41c 2026-12-02T02:57:57.702501871Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-02T02:54:09.275369028Z
```
</details>
