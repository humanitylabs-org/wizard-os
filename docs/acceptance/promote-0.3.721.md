# Promote 0.3.721 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.721 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.718 → 0.3.721)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2627 [fix] Recommended fix: the archive Undo is a pill docked above the Inbox / Sent tabs every time, gone after 5 s (Refs #2625)
- wizard-ux#2636 [feature] Strong suggestion: app chats show their app's own quick actions, blank unless the app declares some (switch wizard/app-chat-actions, off)
- wizard-ux#2639 [fix] Recommended fix: phone bar keeps only the safe area plus a small clearance under its labels
- wizard-agent-service#884 [maintenance] Maintenance: agent parity cell for app chats' own quick actions
- wizard-app-manager#1473 [fix] Recommended fix: a fresh Wizard still gets Tinfoil when the App Index unlisted it over a GitHub rate limit
- wizard-app-manager#1474 [maintenance] Maintenance: mirror WizardOS 0.3.718 onto latest (release train)
- wizard-app-manager#1475 [maintenance] Maintenance: mirror WizardOS stable 0.3.718 (release train, feature)
- wizard-app-manager#1476 [maintenance] Maintenance: mirror WizardOS 0.3.719 onto latest (release train)

## Evidence

## Installed upgrade 0.3.718 → 0.3.721 on a disposable KVM guest

**Result: PASSED** (20261208T212815Z → 20261208T215336Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.0.0 (2026.9.24) · stable · local 2e0157dd9307) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `80ad16b56fe56111…`.

- Install 0.3.718 (public command, agent-run, `WIZARD_STRICT=1`): done in 1014 s; release.json 0.3.718 pinned.
- Upgrade to 0.3.721: done in 291 s; release.json 0.3.721 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `c2f02e28…`, .env `1a42b79e…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T21:34:27.071022264Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-08T21:34:26.897626897Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T21:37:31.13061326Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T21:37:28.447379242Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T21:37:28.433348394Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T21:37:28.442219151Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T21:37:28.445262166Z
contacts_wizardapps-contacts-1 sha256:f78d4aeebc7903c6a445e7480e2d765dc0f67e6d235564e66f1f556172e60612 2026-12-08T21:38:46.728630482Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T21:32:52.696372294Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-08T21:32:52.404155105Z
messenger_wizardapps-call-auth-1 sha256:545c7fc7fc748e2a74448f5d95e7e86f9ae65605d477bef17409380dd188939d 2026-12-08T21:47:19.936874515Z
messenger_wizardapps-call-tunnel-1 sha256:545c7fc7fc748e2a74448f5d95e7e86f9ae65605d477bef17409380dd188939d 2026-12-08T21:47:19.935799566Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-08T21:47:33.579629971Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-08T21:47:33.586871631Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-08T21:47:33.41521651Z
messenger_wizardapps-instagram-1 sha256:cfba25bf06e97412c5ea60e3c237b6e07b17a8681d2d1c2f7c97db2608fa664d 2026-12-08T21:47:33.343872743Z
messenger_wizardapps-line-1 sha256:1a4adecbf5a23147505a75f404941784174b2ae69aa560731f5ef5afcdc9666a 2026-12-08T21:47:33.683491468Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-08T21:47:33.308050863Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-08T21:47:19.933341719Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-08T21:47:21.987045029Z
messenger_wizardapps-messenger-1 sha256:545c7fc7fc748e2a74448f5d95e7e86f9ae65605d477bef17409380dd188939d 2026-12-08T21:47:23.31459315Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-08T21:47:19.934484357Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-08T21:47:33.425629578Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-08T21:47:19.102352918Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-08T21:47:33.452401908Z
messenger_wizardapps-telegram-1 sha256:4eac98c972a3dd306380a9b6ba9e94e7f317a2814948c788afb3128bbcba6bca 2026-12-08T21:47:33.371667461Z
messenger_wizardapps-translation-1 sha256:545c7fc7fc748e2a74448f5d95e7e86f9ae65605d477bef17409380dd188939d 2026-12-08T21:47:19.927410553Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-08T21:47:33.446276174Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-08T21:47:33.425265947Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T21:34:50.982595831Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-08T21:34:51.216692972Z
runtipi sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-08T21:46:42.243914172Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-08T21:29:30.998917423Z
runtipi-queue sha256:c71e1fed771e837b535e8dc6f54f09b6048190b71e85003d02afc07e6542f0df 2026-12-08T21:29:31.170350457Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-08T21:29:46.586210808Z
runtipi-wizard-release-index-1 sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-08T21:46:38.326568731Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T21:34:36.866578946Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-08T21:34:36.688441715Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T21:32:37.800402492Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-08T21:32:37.610568316Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:18c2b86d707567ab9ddd03fe901d19c00a52f5de6e1072969862111eafd5879d 2026-12-08T21:49:26.982603617Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T21:38:23.75154131Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-08T21:38:23.750257836Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T21:47:02.601261986Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-08T21:47:02.176591824Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T21:34:10.039823753Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-08T21:34:09.697137006Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-08T21:35:40.335478565Z
wizard-google_wizardapps-wizard-google-1 sha256:db89bbcc8e4ff075f33f6debba8918c5ff1ee9c886b73675aafb5b7ec140f6c6 2026-12-08T21:37:46.849642461Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:4585de14b55a0ef1110cf9f0cbabb62524b97165ef0e40c200e26be3b62ef90f 2026-12-08T21:36:21.635721604Z
wizard-ux_wizardapps-wizard-ux-1 sha256:ab0c51ab065d7eabcfc2298c48a8cb7f5a8866693330fc5870ca30f5c5019bf4 2026-12-08T21:49:14.092135232Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-08T21:35:24.749087316Z
```
</details>
