# Promote 0.3.558 (release train)

## Why

- 0.3.558 carries hotfix wizard-ux#2226, wizard-agent-service#782, wizard-ux#2240, wizard-agent-service#787: hotfix lane (wizard-os#434), shortened soak with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.531 → 0.3.558)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2215 [feature] Strong suggestion: alerts in Inbox open as equal cards with clear buttons (switch wizard/alert-cards)
- wizard-ux#2218 [fix] Recommended fix: Home's AI card and Settings › AI show the one AI fuel meter
- wizard-ux#2222 [feature] Strong suggestion: every app can be pinned to Home, and apps can offer widgets (switch wizard/home-widgets)
- wizard-ux#2223 [feature] Strong suggestion: phone chat tabs in a slim row above the bottom bar, no ring around the orb
- wizard-ux#2224 [fix] Recommended fix: alert rows in Inbox look like every other row (avatar, flat row, each thing once)
- wizard-ux#2226 [feature] Strong suggestion: slim two-line Chats rows (smaller circle, dot beside the time, no Archive button, no preview) behind a switch
- wizard-ux#2229 [feature] Strong suggestion: Chats + Messenger view gets the dock top centre and the clock top left, one dock place (switch wizard/centre-dock, off)
- wizard-ux#2230 [feature] Strong suggestion: one hold-left-⌥ keys map for the Chats + Messenger view, wherever the dock sits (switch wizard/desktop-keys-refresh)
- wizard-ux#2231 [feature] Strong suggestion: the Android phone shows one quiet notification instead of "Ready for app notifications" (switch wizard/phone-quiet-push, off; Phone 0.10.93)
- wizard-ux#2239 [feature] Strong suggestion: choose per source what buzzes your Android phone in Settings › Notifications (switch wizard/phone-notify-choice, off; Phone 0.10.94)
- wizard-ux#2240 [feature] Strong suggestion: slim two-line Chats rows for everyone (switch wizard/slim-chat-rows removed)
- wizard-ux#2241 [feature] Strong suggestion: phone bar names every slot, the selected one lit with a white label, no ring around the orb (switch wizard/phone-bar-lit, off)
- wizard-ux#2242 [feature] Strong suggestion: one shared menu on the phone bar's Messenger and Apps slots, same gestures on Chats (switch wizard/slot-menus, off)
- wizard-ux#2244 [feature] Strong suggestion: the App Store from the phone's apps menu opens as a slide-up panel and never takes a bar slot (switch wizard/store-panel, off)
- wizard-ux#2245 [feature] Strong suggestion: AI chats Inbox / Sent / Archived as a floating pill bar beside the new-chat button, swipe between them
- wizard-ux#2249 [feature] Strong suggestion: a tag opens a normal AI chats list, each chat saying Inbox / Sent / Archived (switch wizard/tag-lists, off)
- wizard-ux#2250 [feature] Strong suggestion: desktop app rail on the left, one app at a time, split view with Lock left / Lock right (wizard/app-rail)
- wizard-ux#2251 [feature] Strong suggestion: Try new features is its own item in the new Settings menu (switch wizard/try-features-menu, off)
- wizard-ux#2252 [feature] Strong suggestion: AI chats Inbox / Sent / Archived pill bar on the desktop's AI apps chats pane too (switch wizard/ai-chats-pill-bar, off)
- wizard-ux#2253 [feature] Strong suggestion: the desktop's narrow window gets the phone's four-slot bar (switch wizard/desktop-phone-bar, off)
- wizard-ux#2255 [fix] Recommended fix: the chats list widens by drag at half-screen width too
- wizard-ux#2256 [fix] Recommended fix: Didn't need me returns to the list in the same tap
- wizard-ux#2258 [fix] Recommended fix: Chat tabs at the bottom moves AI chats' own top menu to the bottom, unchanged
- wizard-ux#2259 [feature] Strong suggestion: the same header in every app on the phone, also on a home-screen app icon (switch wizard/app-header)
- wizard-ux#2260 [fix] Recommended fix: the thread's ↓ pill and ↓ Latest stay just above the message box as the draft grows
- wizard-ux#2261 [fix] Recommended fix: other agents' archived threads leave Sent and stay out
- wizard-ux#2263 [fix] Recommended fix: the floating orb comes back live after a lost GPU context instead of staying a flat picture (Phone 0.10.95)
- wizard-ux#2264 [fix] Recommended fix: the app rail keeps the desktop view you use and only replaces the apps column
- wizard-ux#2267 [fix] Recommended fix: Sent no longer shows the typed-routing line above its lists
- wizard-ux#2268 [fix] Recommended fix: the app-rail switch moves the Apps column to the left unchanged (same icons, names, favourites)
- wizard-ux#2275 [feature] Strong suggestion: clashing switches become one pick-one row in Try new features
- wizard-ux#2276 [feature] Strong suggestion: AI chats' bottom row, + and rows laid out like Human chats' (switch wizard/phone-bottom-tabs)
- wizard-ux#2277 [feature] Strong suggestion: phone bar menus point at the slot that opened them (switch wizard/menu-pointer, off)
- wizard-ux#2279 [feature] Strong suggestion: the phone apps menu gets Pinned, View all apps, a pin on Recent and one All apps list with Get (switch, off)
- wizard-ux#2280 [fix] Recommended fix: the iPhone home-screen app asks for the microphone once per launch, not on every orb tap
- wizard-ux#2281 [feature] Strong suggestion: orb in every app: a tap talks to the open app, each app keeps its own chats (switch wizard/app-chats)
- wizard-ux#2284 [fix] Recommended fix: a failed Chats read-state save backs off instead of retrying on every repaint
- wizard-ux#2285 [fix] Recommended fix: the app rail on the left is collapsed to its icons and slides out over the content on hover (wizard/app-rail)
- wizard-ux#2286 [feature] Strong suggestion: update banner says "Wizard update ready" · Update
- wizard-ux#2289 [feature] Strong suggestion: Try new features lists switches that are off first (switch wizard/off-first, off)
- wizard-ux#2290 [feature] Strong suggestion: Try new features section headings you can see, with a jump bar (switch wizard/try-features-index, off)
- wizard-ux#2292 [fix] Recommended fix: an old thread offers Archive, not Restore, so it can leave Sent
- wizard-ux#2294 [feature] Strong suggestion: zoom in and out on pictures in Wizard's viewer (switch wizard/image-zoom, off)
- wizard-agent-service#781 [maintenance] Maintenance: agent parity entry for Chats alert cards (wizard-ux#2214)
- wizard-agent-service#782 [maintenance] Maintenance: agent parity names the slim Chats rows switch (wizard-ux#2225)
- wizard-agent-service#784 [fix] Recommended fix: deploys wait out a slow cold start instead of rolling back good releases
- wizard-agent-service#785 [fix] Recommended fix: Sent, run polls and open threads no longer read every saved request of a thread (issue 761)
- wizard-agent-service#786 [fix] Recommended fix: a failed send says the error it failed with, not 'could not deliver'
- wizard-agent-service#787 [maintenance] Maintenance: parity text for slim Chats rows on for everyone (wizard/slim-chat-rows removed)
- wizard-agent-service#788 [maintenance] Maintenance: agent parity notes the AI chats pill bar
- wizard-agent-service#789 [maintenance] Maintenance: agent parity names the tag lists (wizard-ux#2236)
- wizard-agent-service#790 [maintenance] Maintenance: parity note for the AI chats pill bar on the desktop's AI apps pane
- wizard-agent-service#791 [fix] Recommended fix: an idle box with Chats open stops re-reading unchanged chats, runs and schedules (issue 761, round 3)
- wizard-agent-service#792 [maintenance] Maintenance: parity entry for Didn't need me leaving the thread (wizard-ux#2246)
- wizard-agent-service#793 [fix] Recommended fix: Sent marks routed agents' archived and hidden threads
- wizard-agent-service#794 [maintenance] Maintenance: parity entry for the menu at the bottom (wizard-ux#2247)
- wizard-agent-service#796 [fix] Recommended fix: a reminder named like an earlier one opens its chat; a refused one stops retrying and says so
- wizard-agent-service#797 [maintenance] Maintenance: agent parity entry for the orb in every app (wizard-ux#2273)
- wizard-agent-service#798 [maintenance] Maintenance: agent parity entry for zooming pictures in the viewer (wizard-os#1222)
- wizard-agent-service#799 [maintenance] Maintenance: agent parity records that an old thread offers Archive, not Restore
- wizard-app-manager#1206 [maintenance] Maintenance: mirror WizardOS 0.3.531 onto latest (release train)
- wizard-app-manager#1207 [maintenance] Maintenance: mirror WizardOS stable 0.3.500 (release train, feature)
- wizard-app-manager#1209 [fix] Recommended fix: Stable 0.3.500 provenance says fast-tracked and records the 0.3.464 → 0.3.500 upgrade boxes took
- wizard-app-manager#1211 [maintenance] Maintenance: mirror WizardOS 0.3.532 onto latest (release train)
- wizard-app-manager#1212 [maintenance] Maintenance: mirror WizardOS 0.3.533 onto latest (release train)
- wizard-app-manager#1213 [maintenance] Maintenance: mirror WizardOS 0.3.534 onto latest (release train)
- wizard-app-manager#1214 [maintenance] Maintenance: mirror WizardOS 0.3.535 onto latest (release train)
- wizard-app-manager#1216 [maintenance] Maintenance: mirror WizardOS 0.3.536 onto latest (release train)
- wizard-app-manager#1217 [fix] Recommended fix: an app update stops the app for seconds, waits while the owner uses it, and says it is updating
- wizard-app-manager#1219 [fix] Recommended fix: app updates wait for a busy app instead of alerting 'Could not update' (409 active job)
- wizard-app-manager#1220 [maintenance] Maintenance: mirror WizardOS 0.3.537 onto latest (release train)
- wizard-app-manager#1221 [maintenance] Maintenance: mirror WizardOS 0.3.538 onto latest (release train)
- wizard-app-manager#1222 [maintenance] Maintenance: mirror WizardOS 0.3.539 onto latest (release train)
- wizard-app-manager#1223 [maintenance] Maintenance: mirror WizardOS 0.3.540 onto latest (release train)
- wizard-app-manager#1224 [fix] Recommended fix: For everyone boxes move to the approved Hermes on their normal update
- wizard-app-manager#1225 [maintenance] Maintenance: mirror WizardOS 0.3.541 onto latest (release train)
- wizard-app-manager#1226 [maintenance] Maintenance: mirror WizardOS 0.3.542 onto latest (release train)
- wizard-app-manager#1227 [maintenance] Maintenance: mirror WizardOS 0.3.543 onto latest (release train)
- wizard-app-manager#1228 [maintenance] Maintenance: mirror WizardOS 0.3.544 onto latest (release train)
- wizard-app-manager#1229 [maintenance] Maintenance: mirror WizardOS 0.3.545 onto latest (release train)
- wizard-app-manager#1230 [maintenance] Maintenance: mirror WizardOS 0.3.546 onto latest (release train)
- wizard-app-manager#1231 [maintenance] Maintenance: mirror WizardOS 0.3.547 onto latest (release train)
- wizard-app-manager#1232 [maintenance] Maintenance: mirror WizardOS 0.3.548 onto latest (release train)
- wizard-app-manager#1233 [maintenance] Maintenance: mirror WizardOS 0.3.549 onto latest (release train)
- wizard-app-manager#1234 [maintenance] Maintenance: mirror WizardOS 0.3.550 onto latest (release train)
- wizard-app-manager#1236 [maintenance] Maintenance: mirror WizardOS 0.3.551 onto latest (release train)
- wizard-app-manager#1237 [maintenance] Maintenance: mirror WizardOS 0.3.552 onto latest (release train)
- wizard-app-manager#1238 [maintenance] Maintenance: mirror WizardOS 0.3.553 onto latest (release train)
- wizard-app-manager#1239 [maintenance] Maintenance: mirror WizardOS 0.3.554 onto latest (release train)
- wizard-app-manager#1240 [maintenance] Maintenance: mirror WizardOS 0.3.555 onto latest (release train)
- wizard-app-manager#1241 [maintenance] Maintenance: mirror WizardOS stable 0.3.531 (release train, feature)
- wizard-app-manager#1243 [fix] Recommended fix: phone updates reach boxes that follow main, and a missing phone timer is noticed

## Evidence

## Installed upgrade 0.3.531 → 0.3.558 on a disposable KVM guest

**Result: PASSED** (20261203T073524Z → 20261203T074817Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.6 (2026.9.24) · stable · local a6d60eda2aa6) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `4f8bba8b1bdba530…`.

- Install 0.3.531 (public command, agent-run, `WIZARD_STRICT=1`): done in 506 s; release.json 0.3.531 pinned.
- Upgrade to 0.3.558: done in 154 s; release.json 0.3.558 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `a5296b1f…`, .env `cfa105fd…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-03T07:41:34.464392471Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-03T07:41:34.271888609Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-03T07:40:08.31658064Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-03T07:40:08.1342331Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-03T07:41:58.371527283Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-03T07:41:58.657423174Z
runtipi sha256:ae2d25343538a89195fa0cef17379dd3b813b6150e4cf9b560c98344be2e45ed 2026-12-03T07:45:14.193071884Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-03T07:36:44.396062832Z
runtipi-queue sha256:f25fbfbdb2754040e334ec6d6290a72d789027fadf7ee1702fadc7695cc90c77 2026-12-03T07:36:44.583245639Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-03T07:36:59.79084018Z
runtipi-wizard-release-index-1 sha256:ae2d25343538a89195fa0cef17379dd3b813b6150e4cf9b560c98344be2e45ed 2026-12-03T07:45:10.377759334Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-03T07:41:43.956248639Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-03T07:41:43.769069108Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-03T07:39:52.691862059Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-03T07:39:52.52397753Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:67a7791e68ee323530ee2a9f26dee6cda3cb4c02e6be8eb3ce8ab4d585076ff0 2026-12-03T07:46:33.323362703Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-03T07:40:54.484163571Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:629c29911e68b2088e43ccdd21c0c8d57841eb021bc7951bbf9e2e2087e40924 2026-12-03T07:40:54.208311325Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-03T07:41:18.874354988Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-03T07:41:18.654871107Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-03T07:42:51.302368285Z
wizard-ux_wizardapps-wizard-ux-1 sha256:3ed9ffd00f6ba39881ff6546433118881b22ed3e0b24b9509d620291c79880f4 2026-12-03T07:46:28.068936166Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-03T07:42:35.14809769Z
```
</details>
