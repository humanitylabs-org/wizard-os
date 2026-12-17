# Promote 0.3.596 (release train)

## Why

- 0.3.596 carries hotfix wizard-ux#2387, wizard-ux#2387, wizard-agent-service#807, wizard-ux#2355, wizard-ux#2352, wizard-ux#2357, wizard-ux#2338, wizard-ux#2337, wizard-ux#2355, wizard-ux#2341, wizard-ux#2329, wizard-ux#2335, wizard-ux#2341, wizard-ux#2352, wizard-ux#2329, wizard-ux#2335, wizard-ux#2352, wizard-ux#2346, wizard-ux#2328, wizard-ux#2338, wizard-ux#2375, wizard-ux#2374: hotfix lane (wizard-os#434), shortened soak with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.558 → 0.3.596)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2299 [fix] Recommended fix: the app rail's strip slides out on hover even when the column was folded before
- wizard-ux#2302 [feature] Strong suggestion: big phone bar icons and names that fill the bar (switch wizard/phone-bar-big, off)
- wizard-ux#2303 [fix] Recommended fix: an unpinned box shows how it is really updated, not update controls that do nothing
- wizard-ux#2305 [fix] Recommended fix: the mic stays beside Send when a photo is staged, so a voice note can go with it
- wizard-ux#2306 [fix] Recommended fix: app rail shows one app at a time, AI chats is its top item, split view from any right-click
- wizard-ux#2309 [fix] Recommended fix: Sent drops stray captures that never opened, and Show older shows only when older rows would add one
- wizard-ux#2314 [feature] Strong suggestion: phone full screen with a visible Exit, small orb and an expand button in the header (switch wizard/full-screen-restyle, off)
- wizard-ux#2315 [fix] Recommended fix: Try new features drops 7 switches that did nothing and turns on 4 already approved
- wizard-ux#2318 [feature] Strong suggestion: automatic chat tags on for everyone (switch wizard/auto-tags removed)
- wizard-ux#2319 [fix] Recommended fix: Try new features folds six page switches into one and hides Behind the scenes switches
- wizard-ux#2323 [fix] Recommended fix: Settings says For testers updates install soon, not tonight
- wizard-ux#2328 [fix] Recommended fix: Settings opened on Home stays open across Home → Chats → Home
- wizard-ux#2329 [fix] Recommended fix: typing in Settings search never freezes the phone
- wizard-ux#2335 [fix] Recommended fix: a frozen shell on the phone recovers by itself instead of blaming Tailscale
- wizard-ux#2337 [fix] Recommended fix: the floating orb is never an invisible window that still catches taps (Phone 0.10.96)
- wizard-ux#2338 [fix] Recommended fix: a phone bar tab tap shows the other tab at once, no slide
- wizard-ux#2341 [feature] Strong suggestion: the phone's can't-reach screen fixes Wizard in the app (Restart Wizard, Open Troubleshooter, Send a report)
- wizard-ux#2342 [feature] Strong suggestion: AI chats pill bar slimmer and right beside the +, no agent title bar over the list, Archived switches like Inbox and Sent (switch wizard/ai-chats-pill-bar, off)
- wizard-ux#2343 [feature] Strong suggestion: reply buttons can tick things off in an app for everyone (switch wizard/reply-actions removed)
- wizard-ux#2344 [feature] Strong suggestion: apps borrow the meeting mic for everyone (switch wizard/app-mic-loan removed)
- wizard-ux#2345 [feature] Strong suggestion: Mark done finishes it for everyone (switch wizard/mark-done-archives removed)
- wizard-ux#2346 [fix] Recommended fix: Try new features is always its own item in the new Settings menu
- wizard-ux#2352 [fix] Recommended fix: Home cards stop repainting in a loop, and a page frozen after a tap recovers by itself (Phone 0.10.99)
- wizard-ux#2355 [fix] Recommended fix: the floating orb is the live orb again, and its fallback looks like it (Phone 0.10.101)
- wizard-ux#2357 [fix] Recommended fix: a held Home card no longer swallows every tap, a page that ignores taps rebuilds itself, and the health check answers through the owner edge (Phone 0.10.100)
- wizard-ux#2358 [feature] Strong suggestion: desktop Back to the thread a link was clicked in, on for everyone (switch wizard/desktop-link-back removed)
- wizard-ux#2364 [feature] Strong suggestion: reply shortcuts and Save in the text selection menu on for everyone
- wizard-ux#2365 [feature] Links in Apps on for everyone (switch wizard/link-apps removed)
- wizard-ux#2370 [feature] Strong suggestion: restored desks load their app when first shown, for everyone (switch wizard/lazy-desk-frames removed)
- wizard-ux#2374 [feature] Strong suggestion: one menu on the phone bar for everyone (switch wizard/slot-menus removed)
- wizard-ux#2375 [feature] Strong suggestion: phone bar menus point at the slot that opened them, for everyone (switch wizard/menu-pointer removed)
- wizard-ux#2376 [feature] Strong suggestion: attention votes on for everyone (switch wizard/attention-votes removed)
- wizard-ux#2378 [feature] Strong suggestion: lit phone bar on for everyone (switch wizard/phone-bar-lit removed)
- wizard-ux#2379 [feature] App Store as a panel on for everyone (switch wizard/store-panel removed)
- wizard-ux#2381 [feature] Strong suggestion: tags open as chat lists on for everyone (switch wizard/tag-lists removed)
- wizard-ux#2382 [feature] Strong suggestion: AI chats pill bar on for everyone (switch wizard/ai-chats-pill-bar removed)
- wizard-ux#2383 [feature] Strong suggestion: Apps column on the left on for everyone (switch wizard/app-rail removed)
- wizard-ux#2384 [maintenance] Maintenance: phone bar in a narrow desktop window on for everyone (switch wizard/desktop-phone-bar removed)
- wizard-ux#2385 [feature] Strong suggestion: Pinned apps menu on for everyone (switch wizard/apps-menu-list removed)
- wizard-ux#2386 [feature] Strong suggestion: orb in every app on for everyone (switch wizard/app-chats removed)
- wizard-ux#2387 [fix] Recommended fix: the phone's restart reasons reach the box (Phone 0.10.102)
- wizard-ux#2388 [feature] Strong suggestion: choose what buzzes your phone on for everyone (switch wizard/phone-notify-choice removed, Phone 0.10.103)
- wizard-ux#2389 [feature] Strong suggestion: phone full screen with a visible Exit on for everyone (switch wizard/full-screen-restyle removed)
- wizard-ux#2390 [fix] Recommended fix: the AI chats menu keeps its own width on the phone (only the apps menu is 3/4 wide)
- wizard-ux#2391 [feature] Strong suggestion: an app the agent builds opens beside its chat as a preview, one per agent's chat (switch wizard/agent-build-previews, off)
- wizard-agent-service#800 [maintenance] Maintenance: agent parity entry for the mic beside Send with a photo staged (wizard-ux#2295)
- wizard-agent-service#801 [feature] Strong suggestion: automatic chat tags on for everyone (switch wizard/auto-tags removed)
- wizard-agent-service#805 [feature] Strong suggestion: reply buttons can tick things off in an app for everyone (switch wizard/reply-actions removed)
- wizard-agent-service#806 [fix] Recommended fix: with Smart inbox on, finished work ends done, not a Your call check
- wizard-agent-service#807 [fix] Recommended fix: the Claude app can show each subscription's full email
- wizard-agent-service#808 [fix] Recommended fix: one owner filing no longer teaches a channel a subject or tags hundreds of chats
- wizard-agent-service#813 [fix] Recommended fix: owner messages waiting behind a running turn reach the agent as one follow-up turn
- wizard-agent-service#814 [maintenance] Maintenance: agent-parity notes say tags open as chat lists is on for everyone
- wizard-agent-service#815 [maintenance] Maintenance: app-chats parity entry says the orb in every app is on for everyone
- wizard-agent-service#817 [maintenance] Maintenance: agent parity entry for agent-built app previews
- wizard-app-manager#1244 [maintenance] Maintenance: mirror WizardOS 0.3.556 onto latest (release train)
- wizard-app-manager#1246 [maintenance] Maintenance: mirror WizardOS 0.3.557 onto latest (release train)
- wizard-app-manager#1248 [fix] Recommended fix: an update that keeps Hermes on purpose (frozen lock) no longer fails its read-back
- wizard-app-manager#1249 [maintenance] Maintenance: mirror WizardOS 0.3.558 onto latest (release train)
- wizard-app-manager#1250 [fix] Recommended fix: the updates status says when an unpinned box follows main
- wizard-app-manager#1251 [maintenance] Maintenance: mirror WizardOS 0.3.559 onto latest (release train)
- wizard-app-manager#1252 [fix] Recommended fix: new apps from wam new are MIT, not GPL-3.0
- wizard-app-manager#1253 [maintenance] Maintenance: mirror WizardOS 0.3.560 onto latest (release train)
- wizard-app-manager#1254 [feature] Strong suggestion: shorter app updates, backups leave out folders an app marks as rebuildable
- wizard-app-manager#1255 [maintenance] Maintenance: mirror WizardOS 0.3.561 onto latest (release train)
- wizard-app-manager#1256 [fix] Recommended fix: For testers + Automatic Linux boxes install a new Latest release within the hour
- wizard-app-manager#1257 [maintenance] Maintenance: mirror WizardOS 0.3.562 onto latest (release train)
- wizard-app-manager#1258 [maintenance] Maintenance: mirror WizardOS 0.3.563 onto latest (release train)
- wizard-app-manager#1259 [maintenance] Maintenance: mirror WizardOS 0.3.564 onto latest (release train)
- wizard-app-manager#1260 [maintenance] Maintenance: mirror WizardOS 0.3.565 onto latest (release train)
- wizard-app-manager#1261 [maintenance] Maintenance: mirror WizardOS 0.3.566 onto latest (release train)
- wizard-app-manager#1262 [maintenance] Maintenance: mirror WizardOS 0.3.567 onto latest (release train)
- wizard-app-manager#1263 [maintenance] Maintenance: mirror WizardOS 0.3.568 onto latest (release train)
- wizard-app-manager#1264 [maintenance] Maintenance: mirror WizardOS 0.3.569 onto latest (release train)
- wizard-app-manager#1265 [maintenance] Maintenance: mirror WizardOS 0.3.570 onto latest (release train)
- wizard-app-manager#1266 [maintenance] Maintenance: mirror WizardOS 0.3.571 onto latest (release train)
- wizard-app-manager#1267 [fix] Recommended fix: an app from another store moves to Wizard Apps with its data and port; installs leave other apps' settings alone
- wizard-app-manager#1268 [maintenance] Maintenance: mirror WizardOS 0.3.572 onto latest (release train)
- wizard-app-manager#1269 [maintenance] Maintenance: mirror WizardOS 0.3.573 onto latest (release train)
- wizard-app-manager#1270 [maintenance] Maintenance: mirror WizardOS 0.3.574 onto latest (release train)
- wizard-app-manager#1272 [maintenance] Maintenance: mirror WizardOS 0.3.575 onto latest (release train)
- wizard-app-manager#1273 [maintenance] Maintenance: mirror WizardOS 0.3.576 onto latest (release train)
- wizard-app-manager#1274 [maintenance] Maintenance: mirror WizardOS 0.3.577 onto latest (release train)
- wizard-app-manager#1276 [maintenance] Maintenance: mirror WizardOS stable 0.3.558 (release train, feature)
- wizard-app-manager#1277 [maintenance] Maintenance: mirror WizardOS 0.3.578 onto latest (release train)
- wizard-app-manager#1282 [maintenance] Maintenance: mirror WizardOS 0.3.579 onto latest (release train)
- wizard-app-manager#1283 [maintenance] Maintenance: mirror WizardOS 0.3.580 onto latest (release train)
- wizard-app-manager#1284 [fix] Recommended fix: default-app mirrors run again (ChatGPT slot names its current repo)
- wizard-app-manager#1285 [maintenance] Maintenance: mirror WizardOS 0.3.581 onto latest (release train)
- wizard-app-manager#1286 [maintenance] Maintenance: mirror WizardOS 0.3.582 onto latest (release train)
- wizard-app-manager#1287 [maintenance] Maintenance: mirror WizardOS 0.3.583 onto latest (release train)
- wizard-app-manager#1288 [maintenance] Maintenance: mirror WizardOS 0.3.584 onto latest (release train)
- wizard-app-manager#1289 [maintenance] Maintenance: mirror WizardOS 0.3.585 onto latest (release train)
- wizard-app-manager#1290 [maintenance] Maintenance: mirror WizardOS 0.3.586 onto latest (release train)
- wizard-app-manager#1291 [maintenance] Maintenance: mirror WizardOS 0.3.587 onto latest (release train)
- wizard-app-manager#1292 [maintenance] Maintenance: mirror WizardOS 0.3.588 onto latest (release train)
- wizard-app-manager#1293 [fix] Recommended fix: a failed install no longer leaves the app showing Installing… in the sidebar
- wizard-app-manager#1294 [maintenance] Maintenance: mirror WizardOS 0.3.589 onto latest (release train)
- wizard-app-manager#1295 [maintenance] Maintenance: mirror WizardOS 0.3.590 onto latest (release train)
- wizard-app-manager#1296 [maintenance] Maintenance: mirror WizardOS 0.3.591 onto latest (release train)
- wizard-app-manager#1297 [fix] Recommended fix: wam doctor and the installer say plainly when apps and the Store can't open at this Wizard's address
- wizard-app-manager#1298 [maintenance] Maintenance: mirror WizardOS 0.3.592 onto latest (release train)
- wizard-app-manager#1299 [maintenance] Maintenance: mirror WizardOS 0.3.593 onto latest (release train)
- wizard-app-manager#1300 [feature] Strong suggestion: an app the agent builds runs beside its chat as a preview; gateway routes and stale markers fixed (switch wizard/agent-build-previews, off)
- wizard-app-manager#1301 [maintenance] Maintenance: mirror WizardOS 0.3.594 onto latest (release train)
- wizard-app-manager#1302 [maintenance] Maintenance: mirror WizardOS 0.3.595 onto latest (release train)
- default app ai-connection: wizard-chatgpt f0de194e 0.2.20 -> wizard-chatgpt 84f51077 0.2.23

## Evidence

## Installed upgrade 0.3.558 → 0.3.596 on a disposable KVM guest

**Result: PASSED** (20261204T210313Z → 20261204T211546Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.6 (2026.9.24) · stable · local a6d60eda2aa6) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `e58c32b22d2d0307…`.

- Install 0.3.558 (public command, agent-run, `WIZARD_STRICT=1`): done in 476 s; release.json 0.3.558 pinned.
- Upgrade to 0.3.596: done in 154 s; release.json 0.3.596 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `a5296b1f…`, .env `1d6659ad…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-04T21:09:12.911744105Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-04T21:09:12.747832973Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-04T21:07:54.068572114Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-04T21:07:53.90158904Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-04T21:09:36.453854814Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-04T21:09:36.673319577Z
runtipi sha256:7ababd962fb8288c2ed297daae1145b8a6d45dbc2696ca470631cc0ee519bd92 2026-12-04T21:12:42.044621218Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-04T21:04:30.284734516Z
runtipi-queue sha256:c71e1fed771e837b535e8dc6f54f09b6048190b71e85003d02afc07e6542f0df 2026-12-04T21:04:30.441759315Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-04T21:04:45.639099778Z
runtipi-wizard-release-index-1 sha256:7ababd962fb8288c2ed297daae1145b8a6d45dbc2696ca470631cc0ee519bd92 2026-12-04T21:12:38.313123938Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-04T21:09:22.884337667Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-04T21:09:22.717893654Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-04T21:07:38.818486265Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-04T21:07:38.646940019Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:7e7382ffd3b15097e0e10c1b6ac4fec5783dc258de72fd59095661e1e0f9f888 2026-12-04T21:13:55.97230523Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-04T21:14:06.080846019Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-04T21:14:05.826155304Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-04T21:08:58.292953958Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-04T21:08:58.09456181Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-04T21:10:23.016234067Z
wizard-ux_wizardapps-wizard-ux-1 sha256:f7335546bad1e4912f534d441e825988196ee87cfa654606857253883d4f7ea8 2026-12-04T21:13:49.858426372Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-04T21:10:08.514759569Z
```
</details>
