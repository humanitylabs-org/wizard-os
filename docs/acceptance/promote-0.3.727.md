# Promote 0.3.727 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.727 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.725 → 0.3.727)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2649 [feature] Strong suggestion: double-tap Home on the phone opens Settings (switch wizard/home-double-tap-settings, off)
- wizard-ux#2650 [feature] Apps on their own icon: bottom bar with the app's places, orb in the middle, AI Chats at the right (switch, off)
- wizard-ux#2652 [fix] Recommended fix: Save on a photo in the Android app puts it in Gallery and says when it couldn't (Phone 0.10.121)
- wizard-ux#2654 [fix] Recommended fix: Look up accepts the server-picked fast model and shows what is missing
- wizard-ux#2655 [feature] Strong suggestion: tell the owner when Hermes is behind the tested version, with Update (switch wizard/hermes-behind-pin)
- wizard-ux#2656 [feature] Importer leaves onboarding: pinned by default, opens once beside the first chat (sprint mode)
- wizard-ux#2659 [feature] Private AI offer on first private data; Messenger/Calendar keep their pins; no line under AI chats (sprint mode)
- wizard-agent-service#886 [fix] Recommended fix: Look up answers through the owner's own Claude or ChatGPT connection
- wizard-app-manager#1486 [maintenance] Maintenance: mirror WizardOS 0.3.724 onto latest (release train)
- wizard-app-manager#1487 [maintenance] Maintenance: mirror WizardOS stable 0.3.724 (release train, fix)
- wizard-app-manager#1488 [maintenance] Maintenance: mirror WizardOS 0.3.725 onto latest (release train)
- wizard-app-manager#1489 [maintenance] Maintenance: mirror WizardOS stable 0.3.725 (release train, feature)
- wizard-app-manager#1490 [maintenance] Maintenance: mirror WizardOS 0.3.726 onto latest (release train)
- wizard-app-manager#1491 [maintenance] Maintenance: mirror WizardOS stable 0.3.726 (release train, feature)
- wizard-app-manager#1493 [feature] Strong suggestion: tell the owner when Hermes is behind the release pin, with a one-tap update (switch wizard/hermes-behind-pin)
- wizard-app-manager#1494 [fix] Recommended fix: the nightly backup no longer needs free disk the size of the agent's history
- wizard-app-manager#1495 [feature] releases/stable -> 0.3.725 (match the published Mac disk 0.6.10; Miguel's clean-install demo)
- wizard-setup#6 [feature] Mac setup: the Importer leaves onboarding (Bring step removed) (sprint mode)
- wizard-setup#7 [feature] Setup: Tailscale card folds with 'I've done this'; the line under 'is awake' says what runs in the background

## Evidence

## Installed upgrade 0.3.725 → 0.3.727 on a disposable KVM guest

**Result: PASSED** (20261209T092730Z → 20261209T095740Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.0.0 (2026.9.24) · stable · local 2e0157dd9307) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `80ad16b56fe56111…`.

- Install 0.3.725 (public command, agent-run, `WIZARD_STRICT=1`): done in 1178 s; release.json 0.3.725 pinned.
- Upgrade to 0.3.727: done in 398 s; release.json 0.3.727 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `c2f02e28…`, .env `d3a43808…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T09:33:36.79732323Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-09T09:33:36.581567255Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-09T09:36:52.702248219Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-09T09:36:49.52884991Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-09T09:36:49.523371469Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-09T09:36:49.521631445Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-09T09:36:49.508964537Z
contacts_wizardapps-contacts-1 sha256:f78d4aeebc7903c6a445e7480e2d765dc0f67e6d235564e66f1f556172e60612 2026-12-09T09:38:46.326719015Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T09:32:09.528841935Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-09T09:32:09.323559199Z
messenger_wizardapps-call-auth-1 sha256:2f05ddaf1525344b6c3d416bb8e777cef2740ab051b9ae2aca562500a11407da 2026-12-09T09:49:44.291144997Z
messenger_wizardapps-call-tunnel-1 sha256:2f05ddaf1525344b6c3d416bb8e777cef2740ab051b9ae2aca562500a11407da 2026-12-09T09:49:44.278680864Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-09T09:50:04.341791215Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-09T09:50:04.436814716Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-09T09:50:04.399231804Z
messenger_wizardapps-instagram-1 sha256:cfba25bf06e97412c5ea60e3c237b6e07b17a8681d2d1c2f7c97db2608fa664d 2026-12-09T09:50:04.361004522Z
messenger_wizardapps-line-1 sha256:1a4adecbf5a23147505a75f404941784174b2ae69aa560731f5ef5afcdc9666a 2026-12-09T09:50:04.333068999Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-09T09:50:04.430943074Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-09T09:49:44.28749568Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-09T09:49:46.687148266Z
messenger_wizardapps-messenger-1 sha256:2f05ddaf1525344b6c3d416bb8e777cef2740ab051b9ae2aca562500a11407da 2026-12-09T09:49:48.796530543Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-09T09:49:44.278040821Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-09T09:50:04.341265967Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-09T09:49:43.340646935Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-09T09:50:04.42626766Z
messenger_wizardapps-telegram-1 sha256:4eac98c972a3dd306380a9b6ba9e94e7f317a2814948c788afb3128bbcba6bca 2026-12-09T09:50:04.361554978Z
messenger_wizardapps-translation-1 sha256:2f05ddaf1525344b6c3d416bb8e777cef2740ab051b9ae2aca562500a11407da 2026-12-09T09:49:44.289064717Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-09T09:50:04.39409843Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-09T09:50:04.440518535Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T09:34:02.745884698Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-09T09:34:03.125183693Z
runtipi sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-09T09:48:59.037641254Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-09T09:28:55.573779424Z
runtipi-queue sha256:c71e1fed771e837b535e8dc6f54f09b6048190b71e85003d02afc07e6542f0df 2026-12-09T09:28:55.829123493Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-09T09:29:11.057680017Z
runtipi-wizard-release-index-1 sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-09T09:48:54.613263376Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T09:33:48.443725949Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-09T09:33:48.192750794Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T09:31:57.366411029Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-09T09:31:57.172336053Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:88b29e36db956291ea7f8d5124a6e090f82dde76d55f832114f452d346b13fc2 2026-12-09T09:52:45.855257464Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T09:38:17.018368445Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-09T09:38:17.027799368Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T09:49:19.626348559Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-09T09:49:18.454154773Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T09:33:25.425685042Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-09T09:33:25.172060268Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-09T09:34:57.143642084Z
wizard-google_wizardapps-wizard-google-1 sha256:db89bbcc8e4ff075f33f6debba8918c5ff1ee9c886b73675aafb5b7ec140f6c6 2026-12-09T09:37:14.009996341Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-09T09:37:39.617233796Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:ac4584fa6ec37903d9878968e47306a031752f8492cdcbc2db1bd0b4c15978ad 2026-12-09T09:35:45.34881635Z
wizard-ux_wizardapps-wizard-ux-1 sha256:bf35d154555ae040b41cfef22ee6cd2c59ae751215a49c788f4c79c7ab13f375 2026-12-09T09:52:28.084742202Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-09T09:34:36.931024483Z
```
</details>
