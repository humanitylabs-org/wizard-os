# Promote 0.3.666 (release train)

## Why

- 0.3.666 carries hotfix wizard-ux#2497, wizard-ux#2500, wizard-ux#2493, wizard-app-manager#1379: hotfix lane (wizard-os#434), shortened soak with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.656 → 0.3.666)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2491 [fix] Recommended fix: a menu inside an app in a Chats + Messenger column keeps its taps
- wizard-ux#2493 [fix] Recommended fix: a notification's picture shows in Chats instead of its raw MEDIA: path
- wizard-ux#2495 [fix] Recommended fix: a tag's chat list has the new-chat button
- wizard-ux#2497 [fix] Recommended fix: an app opened from its own icon dictates into its focused text field (orb turns blue)
- wizard-ux#2499 [fix] Recommended fix: the orb borrows a Recorder meeting that records in another window
- wizard-ux#2500 [fix] Recommended fix: an app's own window loads a new Wizard by itself, so the blue dictation orb reaches Messenger on the phone
- wizard-ux#2503 [feature] Strong suggestion: 48 px tag pictures in the phone Agents list, rows stay 60 px (switch wizard/tag-pictures-48, off)
- wizard-ux#2504 [feature] Strong suggestion: plain plus on the phone's New chat button (switch wizard/new-chat-plus, off)
- wizard-ux#2505 [feature] Strong suggestion: a running chat's one Stop is the red square in the message box (switch wizard/one-stop, off)
- wizard-ux#2506 [feature] Strong suggestion: plain plus on New chat, on for everyone (switch removed)
- wizard-agent-service#865 [fix] Recommended fix: a scheduled run's own notify call is noted, so Notifications doesn't post its reply again
- wizard-agent-service#866 [maintenance] Maintenance: chat-tags parity names the tag list's new-chat button
- wizard-agent-service#867 [maintenance] Maintenance: parity entry for the One Stop button (switch wizard/one-stop)
- wizard-agent-service#868 [maintenance] Maintenance: parity entry for the plain plus New chat switch
- wizard-app-manager#1373 [maintenance] Maintenance: mirror WizardOS 0.3.652 onto latest (release train)
- wizard-app-manager#1374 [maintenance] Maintenance: mirror WizardOS 0.3.653 onto latest (release train)
- wizard-app-manager#1375 [maintenance] Maintenance: mirror WizardOS 0.3.654 onto latest (release train)
- wizard-app-manager#1376 [maintenance] Maintenance: mirror WizardOS 0.3.655 onto latest (release train)
- wizard-app-manager#1377 [maintenance] Maintenance: mirror WizardOS 0.3.656 onto latest (release train)
- wizard-app-manager#1378 [maintenance] Maintenance: mirror WizardOS 0.3.657 onto latest (release train)
- wizard-app-manager#1379 [fix] Recommended fix: Messenger on every new Wizard, no switch needed (Refs try-wizard#308)
- wizard-app-manager#1380 [maintenance] Maintenance: mirror WizardOS 0.3.658 onto latest (release train)

## Evidence

## Installed upgrade 0.3.656 → 0.3.666 on a disposable KVM guest

**Result: PASSED** (20261208T021043Z → 20261208T022119Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.6 (2026.9.24) · stable · local a6d60eda2aa6) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `80ad16b56fe56111…`.

- Install 0.3.656 (public command, agent-run, `WIZARD_STRICT=1`): done in 412 s; release.json 0.3.656 pinned.
- Upgrade to 0.3.666: done in 107 s; release.json 0.3.666 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `eb4ca77b…`, .env `21f14348…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T02:15:49.127167278Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-08T02:15:48.999019117Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T02:14:41.409656618Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-08T02:14:41.305846333Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T02:16:09.519169477Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-08T02:16:09.704616105Z
runtipi sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-08T02:18:57.183955249Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-08T02:11:42.024197984Z
runtipi-queue sha256:c71e1fed771e837b535e8dc6f54f09b6048190b71e85003d02afc07e6542f0df 2026-12-08T02:11:42.124035165Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-08T02:11:52.807492359Z
runtipi-wizard-release-index-1 sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-08T02:18:54.046338766Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T02:15:58.386838358Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-08T02:15:58.274973322Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T02:14:29.136809997Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-08T02:14:29.028679693Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:faac1991814f9c765f4ce8a2c8102e6c44f56b0be8314433129cf0e9ce80e49d 2026-12-08T02:20:00.786712573Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T02:19:06.59971322Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-08T02:19:06.230446492Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T02:15:35.452399838Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-08T02:15:35.334610647Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-08T02:16:41.606622847Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:4585de14b55a0ef1110cf9f0cbabb62524b97165ef0e40c200e26be3b62ef90f 2026-12-08T02:17:12.835582745Z
wizard-ux_wizardapps-wizard-ux-1 sha256:8dcfe4aea210d1a26cfe26b6cbe7b76376657edcc0d35eec9bd2fce7c745eb1c 2026-12-08T02:19:50.246075776Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-08T02:16:29.943227615Z
```
</details>
