# Promote 0.3.735 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.735 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.727 → 0.3.735)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2663 [fix] Recommended fix: the tidy toast swipes away and the selection menu closes when its words go
- wizard-ux#2664 [fix] Recommended fix: the desktop orb stays in the chat's message box after a reload
- wizard-ux#2667 [maintenance] Maintenance: Messenger on every Wizard, no switch left
- wizard-ux#2682 [fix] Recommended fix: apps use the system AI Look up (WizardApp.lookup.explain), so Wisdom needs no copy of its own
- wizard-ux#2683 [feature] Strong suggestion: reply buttons on the folded reply card are on for everyone
- wizard-ux#2684 [fix] Recommended fix: no agent name on Chats rows for a one-agent owner, on for everyone
- wizard-ux#2685 [fix] Recommended fix: Subject avatars in Chats, on for everyone
- wizard-ux#2686 [feature] Strong suggestion: Try new features in groups, jump bar, off-first, pick-one rows, its Settings menu item and Share feature counts in Privacy are on for everyone
- wizard-ux#2691 [feature] Strong suggestion: Check for updates is on for everyone
- wizard-ux#2692 [fix] Recommended fix: apps can open a Markdown or other file in Wizard's viewer
- wizard-ux#2694 [feature] Strong suggestion: Chats Tags tab stays hidden until you add one, on for everyone (switch wizard/tags-when-added removed)
- wizard-ux#2699 [feature] Strong suggestion: Working chats wait in Sent is on for everyone
- wizard-ux#2700 [feature] Strong suggestion: the update banner's Open <app> on for everyone (switch wizard/update-hold-open removed)
- wizard-ux#2701 [feature] Strong suggestion: links wait for a tap is on for everyone (switch wizard/link-peek removed)
- wizard-ux#2702 [feature] Strong suggestion: one quiet phone notification is on for everyone (switch wizard/phone-quiet-push removed, Phone 0.10.122)
- wizard-ux#2703 [maintenance] Maintenance: alert cards on for everyone, switch removed
- wizard-ux#2704 [feature] Strong suggestion: zoom in and out on pictures is on for everyone (switch wizard/image-zoom removed)
- wizard-ux#2705 [feature] Strong suggestion: Desktop keys refresh on for everyone (switch wizard/desktop-keys-refresh removed)
- wizard-ux#2706 [fix] Recommended fix: the Importer opens beside the first chat every time on a fresh Mac (sprint mode, refs #2656)
- wizard-ux#2707 [feature] Strong suggestion: Chats status marks are on for everyone
- wizard-ux#2708 [feature] Strong suggestion: big phone bar icons and names on for everyone (switch wizard/phone-bar-big removed)
- wizard-ux#2709 [feature] Strong suggestion: Preview apps your agent builds is on for everyone
- wizard-ux#2712 [feature] switch-default: Try new features' own search field is on for everyone (Refs #2565)
- wizard-ux#2714 [feature] Strong suggestion: Hermes-behind-the-pin notice and Update are on for everyone
- wizard-agent-service#887 [fix] Recommended fix: Look up answers through a Tinfoil primary subscription's fast private model
- wizard-agent-service#893 [fix] Recommended fix: new agents get the approved Hermes v0.23.6 engine (lock copy)
- wizard-agent-service#894 [fix] Recommended fix: the Claude app's one-off calls use the agent's own Claude sign-in
- wizard-agent-service#895 [fix] Recommended fix: an fyi's Needs you banner shows its open item's ask, not an older reply's ask
- wizard-agent-service#896 [maintenance] Maintenance: parity catalog text says the Tags-when-added switch is gone
- wizard-agent-service#897 [maintenance] Maintenance: parity doc reflects wizard/status-marks is gone
- wizard-agent-service#899 [fix] Recommended fix: "catch me up" is admitted at once; the catch-up is built after the send
- wizard-app-manager#1496 [maintenance] Maintenance: mirror WizardOS 0.3.727 onto latest (release train)
- wizard-app-manager#1497 [maintenance] Maintenance: mirror WizardOS stable 0.3.727 (release train, feature)
- wizard-app-manager#1498 [fix] Recommended fix: Messenger stays a default app on every Wizard, no switch left
- wizard-app-manager#1499 [fix] Recommended fix: Hermes lock moves to v0.23.6-wizard1, so a big chat history no longer restart-loops the gateway
- wizard-app-manager#1500 [maintenance] Maintenance: mirror WizardOS 0.3.728 onto latest (release train)
- wizard-app-manager#1501 [maintenance] Maintenance: mirror WizardOS 0.3.729 onto latest (release train)
- wizard-app-manager#1502 [maintenance] Maintenance: mirror WizardOS 0.3.730 onto latest (release train)
- wizard-app-manager#1503 [maintenance] Maintenance: mirror WizardOS 0.3.731 onto latest (release train)
- wizard-app-manager#1504 [feature] Strong suggestion: Preview apps your agent builds is on for everyone
- wizard-app-manager#1505 [maintenance] Maintenance: mirror WizardOS 0.3.732 onto latest (release train)
- wizard-app-manager#1506 [feature] Strong suggestion: Hermes-behind-the-pin notice and Update are on for everyone
- wizard-app-manager#1508 [maintenance] Maintenance: mirror WizardOS 0.3.733 onto latest (release train)
- default app agent: hermes-agent 63df40f0 0.23.3-wizard3 -> hermes-agent e66a6afc 0.23.6-wizard1
- hermes changed

## Evidence

## Installed upgrade 0.3.727 → 0.3.735 on a disposable KVM guest

**Result: PASSED** (20261209T182308Z → 20261209T185241Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.0.0 (2026.9.24) · stable · local 2e0157dd9307) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `e6ae0c2230877274…`.

- Install 0.3.727 (public command, agent-run, `WIZARD_STRICT=1`): done in 1242 s; release.json 0.3.727 pinned.
- Upgrade to 0.3.735: done in 399 s; release.json 0.3.735 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `c2f02e28…`, .env `b95c9457…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T18:29:23.241605927Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-09T18:29:22.906038971Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-09T18:32:41.123271194Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-09T18:32:38.085252837Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-09T18:32:38.082482752Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-09T18:32:38.103984122Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-09T18:32:38.117910873Z
contacts_wizardapps-contacts-1 sha256:f78d4aeebc7903c6a445e7480e2d765dc0f67e6d235564e66f1f556172e60612 2026-12-09T18:34:35.928469016Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T18:27:53.872673049Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-09T18:27:53.667191117Z
messenger_wizardapps-call-auth-1 sha256:311cb36d0b3d1de29e8e3f1a943200f1ebcb3e3fccba15dddbb4c91e5646d194 2026-12-09T18:46:14.74730112Z
messenger_wizardapps-call-tunnel-1 sha256:311cb36d0b3d1de29e8e3f1a943200f1ebcb3e3fccba15dddbb4c91e5646d194 2026-12-09T18:46:14.749594589Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-09T18:46:37.796227026Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-09T18:46:37.75286584Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-09T18:46:37.924579559Z
messenger_wizardapps-instagram-1 sha256:cfba25bf06e97412c5ea60e3c237b6e07b17a8681d2d1c2f7c97db2608fa664d 2026-12-09T18:46:38.054339283Z
messenger_wizardapps-line-1 sha256:1a4adecbf5a23147505a75f404941784174b2ae69aa560731f5ef5afcdc9666a 2026-12-09T18:46:37.923841105Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-09T18:46:37.919435287Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-09T18:46:14.757206846Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-09T18:46:17.450131062Z
messenger_wizardapps-messenger-1 sha256:311cb36d0b3d1de29e8e3f1a943200f1ebcb3e3fccba15dddbb4c91e5646d194 2026-12-09T18:46:19.297953502Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-09T18:46:14.752112041Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-09T18:46:37.880154864Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-09T18:46:13.828361037Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-09T18:46:37.871900152Z
messenger_wizardapps-telegram-1 sha256:4eac98c972a3dd306380a9b6ba9e94e7f317a2814948c788afb3128bbcba6bca 2026-12-09T18:46:37.784901554Z
messenger_wizardapps-translation-1 sha256:311cb36d0b3d1de29e8e3f1a943200f1ebcb3e3fccba15dddbb4c91e5646d194 2026-12-09T18:46:14.740022186Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-09T18:46:37.966463833Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-09T18:46:37.868367156Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T18:29:48.940360143Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-09T18:29:49.20450929Z
runtipi sha256:f2d6da26f0bfa88d0cbd7a23c6dbe60a8fb5826bb0e3a421e0174b2a3ec41772 2026-12-09T18:45:25.705342865Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-09T18:24:29.032487042Z
runtipi-queue sha256:c71e1fed771e837b535e8dc6f54f09b6048190b71e85003d02afc07e6542f0df 2026-12-09T18:24:29.257739842Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-09T18:24:50.00046186Z
runtipi-wizard-release-index-1 sha256:f2d6da26f0bfa88d0cbd7a23c6dbe60a8fb5826bb0e3a421e0174b2a3ec41772 2026-12-09T18:45:21.015489776Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T18:29:34.230880167Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-09T18:29:34.008121335Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T18:27:42.327671363Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-09T18:27:42.120539635Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:299ca12fedd8f990196d9a82ac08665a225b20d307d7519484dd8cca022d5d39 2026-12-09T18:49:17.355215689Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T18:34:05.665757627Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-09T18:34:05.66858234Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T18:45:48.830902125Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-09T18:45:48.429073156Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T18:29:08.15381136Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-09T18:29:07.908246312Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-09T18:30:47.276980184Z
wizard-google_wizardapps-wizard-google-1 sha256:db89bbcc8e4ff075f33f6debba8918c5ff1ee9c886b73675aafb5b7ec140f6c6 2026-12-09T18:33:00.625462265Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T18:33:28.412243506Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:ac4584fa6ec37903d9878968e47306a031752f8492cdcbc2db1bd0b4c15978ad 2026-12-09T18:31:35.630370985Z
wizard-ux_wizardapps-wizard-ux-1 sha256:ceebfe92f2a84c066ee6001da6f002d891c387948dbaccfeb21c53c5e97d900c 2026-12-09T18:48:59.285209554Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-09T18:30:27.907997927Z
```
</details>
