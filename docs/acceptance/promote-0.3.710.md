# Promote 0.3.710 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.710 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.707 → 0.3.710)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2598 [maintenance] Maintenance: an app's chats list is on for everyone (remove wizard/app-chats-list)
- wizard-ux#2600 [feature] Strong suggestion: the bar's chats tab reads AI chats for everyone, switch removed
- wizard-ux#2601 [feature] Strong suggestion: chat tags are folders for everyone (switch wizard/chat-folders removed)
- wizard-ux#2602 [fix] Recommended fix: the archive Undo sits in the chat's own slot and never covers the Inbox and Sent tabs
- wizard-ux#2604 [feature] Android first run: two choices (I have a Wizard / I don't have one yet), 0.10.115
- wizard-ux#2606 [feature] Strong suggestion: scan a QR to add a Wizard from the phone
- wizard-app-manager#1449 [maintenance] Maintenance: mirror WizardOS stable 0.3.705 (release train, feature)
- wizard-app-manager#1450 [fix] Recommended fix: the way back from stock Runtipi never leaves a running app stopped
- wizard-app-manager#1451 [maintenance] Maintenance: mirror WizardOS 0.3.706 onto latest (release train)
- wizard-app-manager#1452 [maintenance] Maintenance: mirror WizardOS stable 0.3.706 (release train, feature)
- wizard-app-manager#1453 [maintenance] Maintenance: mirror WizardOS 0.3.707 onto latest (release train)
- wizard-setup#1 [feature] Bring step: ChatGPT and Claude apps first, see what's inside each source, tick only what's worth bringing (Refs humanitylabs-org/try-wizard#373)
- wizard-setup#2 [feature] Waiting screen: one title, status line with time left (local voice included), no Change brain, optional Tailscale account link, rotating facts (Refs humanitylabs-org/try-wizard#376)
- wizard-setup#3 [feature] First wam links kick never skipped on a just-booted box (monotonic clock under 60 s; also made CI flaky)
- stock_runtipi changed

## Evidence

## Installed upgrade 0.3.707 → 0.3.710 on a disposable KVM guest

**Result: PASSED** (20261208T122806Z → 20261208T125735Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.0.0 (2026.9.24) · stable · local 2e0157dd9307) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `80ad16b56fe56111…`.

- Install 0.3.707 (public command, agent-run, `WIZARD_STRICT=1`): done in 1178 s; release.json 0.3.707 pinned.
- Upgrade to 0.3.710: done in 367 s; release.json 0.3.710 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `c2f02e28…`, .env `95ad8464…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T12:34:40.907585034Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-08T12:34:40.70496028Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T12:38:05.656785586Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T12:38:03.426719656Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T12:38:03.444813855Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T12:38:03.446249549Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T12:38:03.439853858Z
contacts_wizardapps-contacts-1 sha256:f78d4aeebc7903c6a445e7480e2d765dc0f67e6d235564e66f1f556172e60612 2026-12-08T12:40:02.876423691Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T12:33:00.464055664Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-08T12:33:00.272586496Z
messenger_wizardapps-call-auth-1 sha256:bfec6324a84c54ac763846c2fabfda50fc75c1feb802bb277e2322338c08ce09 2026-12-08T12:50:11.614788525Z
messenger_wizardapps-call-tunnel-1 sha256:bfec6324a84c54ac763846c2fabfda50fc75c1feb802bb277e2322338c08ce09 2026-12-08T12:50:11.621453509Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-08T12:50:31.202378665Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-08T12:50:31.207428051Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-08T12:50:31.22290861Z
messenger_wizardapps-instagram-1 sha256:cfba25bf06e97412c5ea60e3c237b6e07b17a8681d2d1c2f7c97db2608fa664d 2026-12-08T12:50:31.19363627Z
messenger_wizardapps-line-1 sha256:1a4adecbf5a23147505a75f404941784174b2ae69aa560731f5ef5afcdc9666a 2026-12-08T12:50:31.229873315Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-08T12:50:31.21414473Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-08T12:50:11.620986573Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-08T12:50:14.131410352Z
messenger_wizardapps-messenger-1 sha256:bfec6324a84c54ac763846c2fabfda50fc75c1feb802bb277e2322338c08ce09 2026-12-08T12:50:15.572167082Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-08T12:50:11.578858422Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-08T12:50:31.204413294Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-08T12:50:10.676465739Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-08T12:50:31.139059334Z
messenger_wizardapps-telegram-1 sha256:4eac98c972a3dd306380a9b6ba9e94e7f317a2814948c788afb3128bbcba6bca 2026-12-08T12:50:31.20113386Z
messenger_wizardapps-translation-1 sha256:bfec6324a84c54ac763846c2fabfda50fc75c1feb802bb277e2322338c08ce09 2026-12-08T12:50:11.569328156Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-08T12:50:31.223628732Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-08T12:50:31.223321515Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T12:35:11.631472591Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-08T12:35:11.941139807Z
runtipi sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-08T12:49:26.019103989Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-08T12:29:29.19614999Z
runtipi-queue sha256:c71e1fed771e837b535e8dc6f54f09b6048190b71e85003d02afc07e6542f0df 2026-12-08T12:29:29.392554651Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-08T12:29:44.638012513Z
runtipi-wizard-release-index-1 sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-08T12:49:21.777265161Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T12:34:53.488427233Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-08T12:34:53.284579297Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T12:32:46.721870127Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-08T12:32:46.51407216Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:8d51fb6d1c5224920b93a691e14f62caa3ac8ccc89ce9c74edf62c647a6e5711 2026-12-08T12:45:23.757867509Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T12:39:31.786593081Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-08T12:39:31.781101727Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T12:49:48.164943297Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-08T12:49:47.612506989Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T12:34:21.850278446Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-08T12:34:21.536343925Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-08T12:36:09.84462881Z
wizard-google_wizardapps-wizard-google-1 sha256:db89bbcc8e4ff075f33f6debba8918c5ff1ee9c886b73675aafb5b7ec140f6c6 2026-12-08T12:38:28.016225273Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T12:38:54.115037997Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:4585de14b55a0ef1110cf9f0cbabb62524b97165ef0e40c200e26be3b62ef90f 2026-12-08T12:37:03.50301852Z
wizard-ux_wizardapps-wizard-ux-1 sha256:56558afe599ec69c0aec62c8b7f1ec001314b83b81d0cc43b6e8af0bb0293de5 2026-12-08T12:52:51.664234979Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-08T12:35:48.79993083Z
```
</details>
