# Promote 0.3.634 (release train)

## Why

- 0.3.634 carries hotfix wizard-agent-service#836, wizard-ux#2442: hotfix lane (wizard-os#434), shortened soak with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.615 → 0.3.634)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2434 [fix] Recommended fix: App Store Refresh shows Checking… and says what didn't answer when it stays incomplete
- wizard-ux#2440 [fix] Recommended fix: inside any WizardOS window the floating orb hides; the app's own orb, chats button and swipe work (Phone 0.10.109)
- wizard-ux#2442 [fix] Recommended fix: Smart inbox shows Philosopher, Private-agent and call-summary results and keeps voted-down noise in Sent
- wizard-ux#2443 [fix] Recommended fix: the in-app orb floats over a home-screen app as the shell's own orb, no strip under the app
- wizard-ux#2447 [feature] Strong suggestion: double-tap Chats in the phone bar to jump back to Inbox, scrolled to the top (switch wizard/chats-double-tap, off)
- wizard-ux#2448 [feature] Strong suggestion: Inbox as catch-up cards, behind wizard/inbox-cards (off by default)
- wizard-ux#2449 [maintenance] Maintenance: COMPONENTS.md back under 14800 bytes
- wizard-ux#2450 [feature] Strong suggestion: Send N of M under reply buttons sends the picks so far (switch wizard/reply-send-some, off)
- wizard-ux#2451 [fix] Recommended fix: Chats list reads fit the proxy's URL limit and recover from HTTP 414
- wizard-ux#2452 [fix] Recommended fix: an archived chat stays archived when Chats list reads are refused
- wizard-ux#2453 [fix] Recommended fix: a dictation that finishes during an Agent Service restart waits it out and lands its words
- wizard-ux#2454 [feature] Strong suggestion: Send N of M under reply buttons on for everyone (switch wizard/reply-send-some removed)
- wizard-ux#2456 [fix] Recommended fix: Retry all in Unsent shows only when it would retry something, and each row says why
- wizard-ux#2457 [fix] Recommended fix: one voice note or message is sent by one page at a time, not once per open page
- wizard-ux#2458 [fix] Recommended fix: a voice note whose words Wizard keeps refusing ends Not sent with Retry, instead of Sending… forever
- wizard-ux#2459 [fix] Recommended fix: a typed message no longer waits behind a slow or failing voice note
- wizard-ux#2460 [fix] Recommended fix: Settings help is a labelled control and toasts no longer cover the page title
- wizard-ux#2461 [feature] Strong suggestion: the open chat header's Needs you mark sits at the right end of the title bar
- wizard-ux#2465 [fix] Recommended fix: ↓ Latest hides once the latest message's start is on screen
- wizard-ux#2466 [fix] Recommended fix: Transcribing… shows in the voice pill's spot above the orb, never over the Chats tab
- wizard-ux#2467 [fix] Recommended fix: tapping through looks no longer trips the write guard (look sync paces its saves)
- wizard-ux#2468 [fix] Recommended fix: flipping feature switches no longer trips the write guard on ui-preferences
- wizard-ux#2469 [fix] Recommended fix: Chats search lists results newest first
- wizard-ux#2470 [fix] Recommended fix: Send N of M's skipped mark stays in its own route (main vs routed agent)
- wizard-ux#2471 [fix] Recommended fix: an opened help in Settings stays open while the page redraws
- wizard-ux#2472 [fix] Recommended fix: Chats says Not up to date only when the list is really stuck
- wizard-ux#2473 [fix] Recommended fix: a bar slot's app menu leaves the other slot's app out of Recent
- wizard-agent-service#836 [fix] Recommended fix: the box keeps why the phone app restarted (wizard_devices and /wizard/v1/devices)
- wizard-agent-service#838 [fix] Recommended fix: long Hermes memories come in on the "What I know about you" card instead of failing the whole card
- wizard-agent-service#839 [fix] Recommended fix: a 4 GB Wizard answers chat messages again instead of queueing them for memory it never has
- wizard-agent-service#840 [maintenance] Maintenance: parity entry for the Inbox catch-up cards
- wizard-agent-service#841 [maintenance] Maintenance: agent parity notes Double-tap Chats (wizard-ux#2373)
- wizard-agent-service#842 [maintenance] Maintenance: agent parity entry for Send N of M under reply buttons
- wizard-agent-service#843 [fix] Recommended fix: an open chat re-read with nothing new costs the Agent Service almost nothing (idle CPU, round 4)
- wizard-agent-service#844 [maintenance] Maintenance: parity entry for ↓ Latest by the latest message's start
- wizard-agent-service#845 [fix] Recommended fix: a waiting message no longer makes the Agent Service rebuild every open chat on every read (idle CPU, round 5)
- wizard-agent-service#846 [maintenance] Maintenance: agent parity cell for Chats search newest first
- wizard-agent-service#847 [maintenance] Maintenance: parity inventory says Send N of M's mark stays in its own route
- wizard-app-manager#1326 [maintenance] Maintenance: mirror WizardOS 0.3.613 onto latest (release train)
- wizard-app-manager#1327 [maintenance] Maintenance: mirror WizardOS 0.3.614 onto latest (release train)
- wizard-app-manager#1328 [maintenance] Maintenance: mirror WizardOS 0.3.615 onto latest (release train)
- wizard-app-manager#1329 [maintenance] Maintenance: mirror WizardOS 0.3.616 onto latest (release train)
- wizard-app-manager#1330 [maintenance] Maintenance: mirror WizardOS 0.3.617 onto latest (release train)
- wizard-app-manager#1331 [maintenance] Maintenance: mirror WizardOS 0.3.618 onto latest (release train)
- wizard-app-manager#1332 [maintenance] Maintenance: mirror WizardOS 0.3.619 onto latest (release train)
- wizard-app-manager#1333 [maintenance] Maintenance: mirror WizardOS 0.3.620 onto latest (release train)
- wizard-app-manager#1334 [maintenance] Maintenance: mirror WizardOS 0.3.621 onto latest (release train)
- wizard-app-manager#1335 [maintenance] Maintenance: mirror WizardOS 0.3.622 onto latest (release train)
- wizard-app-manager#1336 [fix] Recommended fix: app updates keep Messenger stopped for seconds of backup, not a minute
- wizard-app-manager#1337 [maintenance] Maintenance: mirror WizardOS 0.3.623 onto latest (release train)
- wizard-app-manager#1338 [maintenance] Maintenance: mirror WizardOS 0.3.624 onto latest (release train)
- wizard-app-manager#1339 [maintenance] Maintenance: mirror WizardOS 0.3.625 onto latest (release train)
- wizard-app-manager#1340 [maintenance] Maintenance: mirror WizardOS 0.3.626 onto latest (release train)
- wizard-app-manager#1341 [maintenance] Maintenance: mirror WizardOS 0.3.627 onto latest (release train)
- wizard-app-manager#1342 [maintenance] Maintenance: mirror WizardOS 0.3.628 onto latest (release train)
- wizard-app-manager#1343 [fix] Recommended fix: WizardOS updates no longer stop when an app's network is recreated mid-update
- wizard-app-manager#1344 [maintenance] Maintenance: mirror WizardOS 0.3.629 onto latest (release train)
- wizard-app-manager#1345 [maintenance] Maintenance: mirror WizardOS 0.3.630 onto latest (release train)
- wizard-app-manager#1346 [fix] Recommended fix: an update's backup keeps the app stopped half as long (warm copy refreshed in place)
- wizard-app-manager#1347 [maintenance] Maintenance: mirror WizardOS 0.3.631 onto latest (release train)

## Evidence

## Installed upgrade 0.3.615 → 0.3.634 on a disposable KVM guest

**Result: PASSED** (20261205T204149Z → 20261205T205550Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.6 (2026.9.24) · stable · local a6d60eda2aa6) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `e58c32b22d2d0307…`.

- Install 0.3.615 (public command, agent-run, `WIZARD_STRICT=1`): done in 554 s; release.json 0.3.615 pinned.
- Upgrade to 0.3.634: done in 154 s; release.json 0.3.634 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `a5296b1f…`, .env `9d6b31c8…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T20:48:26.790360094Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-05T20:48:26.62137574Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T20:46:53.470814688Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-05T20:46:53.275077275Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T20:48:52.732012799Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-05T20:48:53.025536477Z
runtipi sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-05T20:52:37.043025335Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-05T20:43:13.950011697Z
runtipi-queue sha256:c71e1fed771e837b535e8dc6f54f09b6048190b71e85003d02afc07e6542f0df 2026-12-05T20:43:14.111311206Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-05T20:43:29.450326294Z
runtipi-wizard-release-index-1 sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-05T20:52:33.384365099Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T20:48:36.941753999Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-05T20:48:36.754749767Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T20:46:36.441707737Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-05T20:46:36.248345767Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:4f3d9fd253c8f8f740ff3d14e731a93a2fd53f9887f3f494aea227e80012d584 2026-12-05T20:54:04.498904647Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T20:52:54.463256945Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-05T20:52:53.989436395Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-05T20:48:10.125731Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-05T20:48:09.898147075Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-05T20:49:42.849538557Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:4585de14b55a0ef1110cf9f0cbabb62524b97165ef0e40c200e26be3b62ef90f 2026-12-05T20:50:26.905443217Z
wizard-ux_wizardapps-wizard-ux-1 sha256:ad56949274c42a6b6c96595f5895eda5293328c415271d18531f73b026b89d08 2026-12-05T20:53:52.742879958Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-05T20:49:25.424322678Z
```
</details>
