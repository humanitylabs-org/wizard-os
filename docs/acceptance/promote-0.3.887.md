# Promote 0.3.887 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.887 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.884 → 0.3.887)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#3171 [fix] Recommended fix: the phone step says "on the right" only while its QR is on screen there
- wizard-ux#3172 [fix] Recommended fix: the onboarding Meet chat stays in Inbox after setup
- wizard-agent-service#1015 [fix] Recommended fix: the onboarding Meet chat is listed in Chats on boxes without state.db
- wizard-app-manager#1741 [maintenance] Maintenance: mirror WizardOS 0.3.882 onto latest (release train)
- wizard-app-manager#1742 [maintenance] Maintenance: mirror WizardOS stable 0.3.882 (release train, fix)
- wizard-app-manager#1743 [feature] Strong suggestion: For testers is the default channel for every box that never picked one
- wizard-app-manager#1744 [maintenance] Maintenance: mirror WizardOS 0.3.883 onto latest (release train)
- wizard-app-manager#1745 [maintenance] Maintenance: mirror WizardOS stable 0.3.883 (release train, feature)
- wizard-app-manager#1746 [maintenance] Maintenance: mirror WizardOS 0.3.884 onto latest (release train)
- wizard-app-manager#1747 [maintenance] Maintenance: mirror WizardOS stable 0.3.884 (release train, feature)
- wizard-app-manager#1748 [maintenance] Maintenance: mirror WizardOS 0.3.885 onto latest (release train)
- wizard-app-manager#1749 [maintenance] Maintenance: mirror WizardOS 0.3.886 onto latest (release train)
- wizard-app-manager#1751 [fix] Recommended fix: wam updates --help names latest as the default channel

## Evidence

## Installed upgrade 0.3.884 → 0.3.887 on a disposable KVM guest

**Result: PASSED** (20261220T064341Z → 20261220T071415Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.0.7 (2026.9.24) · stable · local 364f6582025d) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `33354d7a0a78926c…`.

- Install 0.3.884 (public command, agent-run, `WIZARD_STRICT=1`): done in 1057 s; release.json 0.3.884 pinned.
- Upgrade to 0.3.887: done in 566 s; release.json 0.3.887 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `1427c100…`, .env `9c3085c8…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-20T07:03:21.860716039Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-20T07:03:21.543319422Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-20T07:03:40.95766514Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-20T07:03:41.02236426Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-20T07:03:41.060652853Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-20T07:03:41.02547497Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-20T07:03:41.004612464Z
contacts_wizardapps-contacts-1 sha256:3ed2b2d6f92e4b4fce1ae0ea0e6759f05799626387ec288962e947565ab7d3dc 2026-12-20T07:03:47.074919364Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-20T07:03:56.076037316Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-20T07:03:55.299518687Z
messenger_wizardapps-call-auth-1 sha256:c1c9829f9cccb2d983aeaaaeb99c64ef76a33bd84b18388902b8881698d93f8b 2026-12-20T07:11:17.001014772Z
messenger_wizardapps-call-tunnel-1 sha256:c1c9829f9cccb2d983aeaaaeb99c64ef76a33bd84b18388902b8881698d93f8b 2026-12-20T07:11:17.436669773Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-20T07:11:39.773000508Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-20T07:11:39.99961023Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-20T07:11:39.806830384Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2026-12-20T07:11:39.935854138Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2026-12-20T07:11:39.837582531Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-20T07:11:39.920236281Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-20T07:11:17.209132503Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-20T07:11:20.159814363Z
messenger_wizardapps-messenger-1 sha256:c1c9829f9cccb2d983aeaaaeb99c64ef76a33bd84b18388902b8881698d93f8b 2026-12-20T07:11:22.054198761Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-20T07:11:17.35435929Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-20T07:11:39.850002196Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-20T07:11:15.96164749Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-20T07:11:39.95809968Z
messenger_wizardapps-telegram-1 sha256:309cab5d413116b091a0791585bd8bcea559e4ccbcb9194195bd1fa5560b915f 2026-12-20T07:11:39.80407165Z
messenger_wizardapps-translation-1 sha256:c1c9829f9cccb2d983aeaaaeb99c64ef76a33bd84b18388902b8881698d93f8b 2026-12-20T07:11:17.355202302Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-20T07:11:39.83329029Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-20T07:11:39.931505951Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-20T07:04:03.083934361Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-20T07:04:02.653612986Z
runtipi sha256:24ec6bbe57f9da03765c6db5bcf7b3914719dba5ec81670ade73d4ae880e5d13 2026-12-20T07:02:50.023910793Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-20T06:45:03.028679702Z
runtipi-queue sha256:7238c0fb55d0f18f338b675113e8d09222a2bf9749cd3bccc74e88a8fae99151 2026-12-20T06:45:03.206981199Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-20T06:45:18.57167404Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-20T07:04:11.727380136Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-20T07:04:10.692731303Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-20T07:04:22.053486512Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-20T07:04:21.572206918Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:45e79497610926038a9c7711b52b2d78749655e33e63340d953aea2426eacdb5 2026-12-20T07:10:48.495725309Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:01538a1ea68c08b71d10bb357f7adfeedb0564d23dd0dc10e6779fc7d1ac7da0 2026-12-20T07:04:47.509714301Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-20T07:04:47.506922153Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-20T07:11:31.030709821Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-20T07:11:30.425682032Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-20T07:05:05.53418949Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-20T07:05:04.756092777Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-20T07:05:18.782841133Z
wizard-google_wizardapps-wizard-google-1 sha256:05490cabf84f51ea6540b2da50707a6a89c2d40afb5454c0700f4709f1fcc7f2 2026-12-20T07:05:32.98955028Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-20T07:05:38.229315418Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:1c4692cbc8e610fdb37e52fa24e0d2544e46ed316c1cfe6ff7e0d649e28177a8 2026-12-20T07:05:50.045144513Z
wizard-ux_wizardapps-wizard-ux-1 sha256:90e46d0efa1650f161f44ff2395203afc930e039888fde0d4a12df50c4ddbf98 2026-12-20T07:11:41.983806534Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-20T07:06:05.538316238Z
```
</details>
