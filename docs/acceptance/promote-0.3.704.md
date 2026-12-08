# Promote 0.3.704 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.704 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.700 → 0.3.704)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2572 [feature] One Stop button on for everyone (switch wizard/one-stop removed)
- wizard-ux#2574 [fix] Recommended fix: chat avatars' hats stop blinking on every click in the Mac app
- wizard-ux#2575 [feature] Strong suggestion: search field at the top of Try new features (switch wizard/try-features-search, off)
- wizard-ux#2576 [fix] Recommended fix: double-tap Chats reaches Inbox from an open chat, at a phone's pace, on a busy phone (#2564)
- wizard-ux#2578 [feature] Get Wizard on your phone: test the banner and the phone's join mark
- wizard-ux#2589 [fix] Recommended fix: Back from an app chat lands on that app's chats list
- wizard-agent-service#881 [maintenance] One Stop button on for everyone: parity entry, data only
- wizard-app-manager#1435 [maintenance] Maintenance: mirror WizardOS 0.3.699 onto latest (release train)
- wizard-app-manager#1437 [maintenance] Maintenance: mirror WizardOS 0.3.700 onto latest (release train)
- wizard-app-manager#1438 [maintenance] Maintenance: mirror WizardOS stable 0.3.700 (release train, feature)
- wizard-app-manager#1439 [maintenance] Maintenance: mirror WizardOS 0.3.701 onto latest (release train)
- wizard-app-manager#1440 [maintenance] Maintenance: mirror WizardOS 0.3.702 onto latest (release train)
- wizard-app-manager#1441 [maintenance] Maintenance: mirror WizardOS 0.3.703 onto latest (release train)
- wizard-app-manager#1442 [feature] WizardOS owns onboarding: wam setup-page installs the release-pinned setup page (wizard-setup)

## Evidence

## Installed upgrade 0.3.700 → 0.3.704 on a disposable KVM guest

**Result: PASSED** (20261208T083133Z → 20261208T085555Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.6 (2026.9.24) · stable · local a6d60eda2aa6) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `80ad16b56fe56111…`.

- Install 0.3.700 (public command, agent-run, `WIZARD_STRICT=1`): done in 919 s; release.json 0.3.700 pinned.
- Upgrade to 0.3.704: done in 321 s; release.json 0.3.704 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `eb4ca77b…`, .env `e78fdac5…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T08:37:24.453758408Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-08T08:37:24.225541963Z
contacts_wizardapps-contacts-1 sha256:f78d4aeebc7903c6a445e7480e2d765dc0f67e6d235564e66f1f556172e60612 2026-12-08T08:40:09.783516842Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T08:36:01.457019057Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-08T08:36:01.250474169Z
messenger_wizardapps-call-auth-1 sha256:1e51dcf18de8644578cc3190821b8e89c0caeae976de3ab7f55db0a34067ebef 2026-12-08T08:49:12.776088029Z
messenger_wizardapps-call-tunnel-1 sha256:1e51dcf18de8644578cc3190821b8e89c0caeae976de3ab7f55db0a34067ebef 2026-12-08T08:49:12.793475105Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-08T08:49:31.557796818Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-08T08:49:31.542659586Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-08T08:49:31.5564954Z
messenger_wizardapps-instagram-1 sha256:cfba25bf06e97412c5ea60e3c237b6e07b17a8681d2d1c2f7c97db2608fa664d 2026-12-08T08:49:31.538766194Z
messenger_wizardapps-line-1 sha256:1a4adecbf5a23147505a75f404941784174b2ae69aa560731f5ef5afcdc9666a 2026-12-08T08:49:31.473909635Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-08T08:49:31.522075865Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-08T08:49:12.795904627Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-08T08:49:14.288948612Z
messenger_wizardapps-messenger-1 sha256:1e51dcf18de8644578cc3190821b8e89c0caeae976de3ab7f55db0a34067ebef 2026-12-08T08:49:16.077095208Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-08T08:49:12.735690036Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-08T08:49:31.544207218Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-08T08:49:11.724997508Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-08T08:49:31.526104635Z
messenger_wizardapps-telegram-1 sha256:4eac98c972a3dd306380a9b6ba9e94e7f317a2814948c788afb3128bbcba6bca 2026-12-08T08:49:31.556105742Z
messenger_wizardapps-translation-1 sha256:1e51dcf18de8644578cc3190821b8e89c0caeae976de3ab7f55db0a34067ebef 2026-12-08T08:49:12.74224789Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-08T08:49:31.451000518Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-08T08:49:31.543222544Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T08:37:50.303260905Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-08T08:37:50.581903225Z
runtipi sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-08T08:48:31.18156191Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-08T08:32:49.845005137Z
runtipi-queue sha256:c71e1fed771e837b535e8dc6f54f09b6048190b71e85003d02afc07e6542f0df 2026-12-08T08:32:50.040237497Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-08T08:33:05.280517394Z
runtipi-wizard-release-index-1 sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-08T08:48:27.141722446Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T08:37:36.045645988Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-08T08:37:35.835509173Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T08:35:49.26941808Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-08T08:35:49.058557229Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:3d7cd989ffaf70111d4334ffad8d1d243cfe5f6be8154aedf4c18d804919a23b 2026-12-08T08:51:41.364647498Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T08:39:39.447658067Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-08T08:39:39.448971868Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T08:48:51.207097616Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-08T08:48:50.545078923Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T08:37:12.792485665Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-08T08:37:12.488641837Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-08T08:38:44.304108808Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T08:39:10.082269355Z
wizard-ux_wizardapps-wizard-ux-1 sha256:ce66ed542ef235ceec500cab706c4d4ca144a4fc8445538779517c707b99e2bb 2026-12-08T08:51:26.50908191Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-08T08:38:25.977608034Z
```
</details>
