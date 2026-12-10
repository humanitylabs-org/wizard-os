# Promote 0.3.763 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.763 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.749 → 0.3.763)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2762 [feature] Strong suggestion: Share feature counts, Private first setup, Chats left, Apps right, Send and go and Short answer first are owner settings, off by default
- wizard-ux#2764 [feature] Strong suggestion: desktop text size is on for everyone, switch removed
- wizard-ux#2765 [fix] Recommended fix: a reply above my own latest message is read (no New pill, not unread)
- wizard-ux#2766 [fix] Recommended fix: the phone bar's Apps tile never shows a link page's title, and tile names stay on one line
- wizard-ux#2767 [feature] Strong suggestion: app icons open the main Wizard with that app open (wizard/app-icons-open-wizard, Phone 0.10.124)
- wizard-ux#2768 [feature] Strong suggestion: Install beside an agent's build handoff in Chats (switch wizard/build-install-action, off)
- wizard-ux#2769 [fix] Recommended fix: the desktop's AI chats list is the phone's (Inbox and Sent tabs, 48 px pictures)
- wizard-ux#2770 [feature] Strong suggestion: Archive for now while a chat's work is still going, no Didn't need me on an answer to his question (switch wizard/context-chat-actions, off)
- wizard-ux#2774 [fix] Recommended fix: the phone bar's selected icon is white, not the accent
- wizard-ux#2775 [feature] Phone bar: white icon and name for where you are, like the orb (switch wizard/phone-bar-white, off)
- wizard-ux#2776 [fix] Recommended fix: revert the white selected phone bar icon (#2774), its request was withdrawn
- wizard-ux#2777 [feature] Revert "Phone bar: white icon and name for where you are" (#2775): item withdrawn
- wizard-ux#2778 [maintenance] Maintenance: app icons open Wizard stays on for everyone
- wizard-ux#2784 [fix] Recommended fix: Quote and reply shortcuts leave one empty line above the block, not two
- wizard-ux#2788 [fix] Recommended fix: Attach no longer pauses a voice recording (Refs humanitylabs-org/wizard-ux#2785)
- wizard-ux#2789 [fix] Recommended fix: voice recording discs are opaque in Nebula, recording and paused
- wizard-ux#2790 [fix] Recommended fix: an agent's section is the Inbox list filtered to that agent, with Inbox and Sent
- wizard-ux#2792 [fix] Recommended fix: an app icon opens its app directly, with no slide through Chats or the previous app
- wizard-ux#2794 [fix] Recommended fix: a bare app path like /messenger/ in a chat reply is a tappable link
- wizard-ux#2795 [feature] Strong suggestion: long replies show in full by default; summary card only with Short answer first
- wizard-ux#2796 [feature] Strong suggestion: chat-based onboarding in the first chat (Importer, phone, Messages), no phone banner or automatic Importer on new boxes
- wizard-agent-service#910 [maintenance] Maintenance: parity entry for Install beside an agent's build handoff (wizard-ux#2715)
- wizard-agent-service#911 [fix] Recommended fix: a scheduled job's failed run stays on the box; only a lasting failure is told, in plain words
- wizard-agent-service#912 [maintenance] Maintenance: parity entry for Archive for now / context chat actions (wizard-ux#2719)
- wizard-agent-service#914 [fix] Recommended fix: chat messages with several photos start on the first send
- wizard-agent-service#915 [maintenance] Maintenance: parity entry for bare app path links in chat replies
- wizard-agent-service#916 [feature] Strong suggestion: chat onboarding state + owner tips route (Send me tips with no run)
- wizard-app-manager#1523 [maintenance] Maintenance: mirror WizardOS 0.3.745 onto latest (release train)
- wizard-app-manager#1524 [maintenance] Maintenance: mirror WizardOS 0.3.746 onto latest (release train)
- wizard-app-manager#1525 [maintenance] Maintenance: mirror WizardOS 0.3.747 onto latest (release train)
- wizard-app-manager#1526 [maintenance] Maintenance: mirror WizardOS 0.3.748 onto latest (release train)
- wizard-app-manager#1527 [maintenance] Maintenance: mirror WizardOS 0.3.749 onto latest (release train)
- wizard-app-manager#1528 [maintenance] Maintenance: mirror WizardOS stable 0.3.749 (release train, feature)
- wizard-app-manager#1529 [maintenance] Maintenance: mirror WizardOS 0.3.750 onto latest (release train)
- wizard-app-manager#1530 [maintenance] Maintenance: mirror WizardOS 0.3.751 onto latest (release train)
- wizard-app-manager#1531 [maintenance] Maintenance: mirror WizardOS 0.3.752 onto latest (release train)
- wizard-app-manager#1532 [maintenance] Maintenance: mirror WizardOS 0.3.753 onto latest (release train)
- wizard-app-manager#1533 [maintenance] Maintenance: mirror WizardOS 0.3.754 onto latest (release train)
- wizard-app-manager#1534 [maintenance] Maintenance: mirror WizardOS 0.3.755 onto latest (release train)
- wizard-app-manager#1535 [maintenance] Maintenance: mirror WizardOS 0.3.756 onto latest (release train)
- wizard-app-manager#1536 [maintenance] Maintenance: mirror WizardOS 0.3.757 onto latest (release train)
- wizard-app-manager#1537 [feature] Browser boundary app check: send Origin: null on every sandboxed file load (like Chromium)
- wizard-app-manager#1538 [maintenance] Maintenance: mirror WizardOS 0.3.758 onto latest (release train)
- wizard-app-manager#1539 [maintenance] Maintenance: mirror WizardOS 0.3.759 onto latest (release train)
- wizard-app-manager#1540 [maintenance] Maintenance: mirror WizardOS 0.3.760 onto latest (release train)
- wizard-app-manager#1541 [maintenance] Maintenance: mirror WizardOS 0.3.761 onto latest (release train)
- wizard-setup#8 [feature] Strong suggestion: a new box starts on Claude Opus, not Fable
- wizard-setup#9 [feature] Strong suggestion: Mac setup hands the Meet chat to the chat onboarding (no improvised first message)

## Evidence

## Installed upgrade 0.3.749 → 0.3.763 on a disposable KVM guest

**Result: PASSED** (20261210T191302Z → 20261210T193923Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.0.0 (2026.9.24) · stable · local 2e0157dd9307) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `e6ae0c2230877274…`.

- Install 0.3.749 (public command, agent-run, `WIZARD_STRICT=1`): done in 1073 s; release.json 0.3.749 pinned.
- Upgrade to 0.3.763: done in 367 s; release.json 0.3.763 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `c2f02e28…`, .env `27a4fc14…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T19:19:21.305693003Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-10T19:19:21.09948633Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-10T19:22:26.964696435Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-10T19:22:24.27122388Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-10T19:22:24.274290991Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-10T19:22:24.240662009Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-10T19:22:24.257345909Z
contacts_wizardapps-contacts-1 sha256:f78d4aeebc7903c6a445e7480e2d765dc0f67e6d235564e66f1f556172e60612 2026-12-10T19:24:03.506318205Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T19:17:49.9164486Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-10T19:17:49.731395151Z
messenger_wizardapps-call-auth-1 sha256:b44bc9aa9d3eb441a036668bcb22b7b4fba001db66074ff581ada8dec60be559 2026-12-10T19:33:43.235197715Z
messenger_wizardapps-call-tunnel-1 sha256:b44bc9aa9d3eb441a036668bcb22b7b4fba001db66074ff581ada8dec60be559 2026-12-10T19:33:43.168920965Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-10T19:34:15.727033353Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-10T19:34:15.792212571Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-10T19:34:15.661811457Z
messenger_wizardapps-instagram-1 sha256:cfba25bf06e97412c5ea60e3c237b6e07b17a8681d2d1c2f7c97db2608fa664d 2026-12-10T19:34:15.752389842Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2026-12-10T19:34:15.808050935Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-10T19:34:15.703891794Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-10T19:33:43.234806411Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-10T19:33:47.577054125Z
messenger_wizardapps-messenger-1 sha256:b44bc9aa9d3eb441a036668bcb22b7b4fba001db66074ff581ada8dec60be559 2026-12-10T19:33:49.256657553Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-10T19:33:43.245988658Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-10T19:34:15.698130321Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-10T19:33:41.275816057Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-10T19:34:15.766296335Z
messenger_wizardapps-telegram-1 sha256:4eac98c972a3dd306380a9b6ba9e94e7f317a2814948c788afb3128bbcba6bca 2026-12-10T19:34:15.800582117Z
messenger_wizardapps-translation-1 sha256:b44bc9aa9d3eb441a036668bcb22b7b4fba001db66074ff581ada8dec60be559 2026-12-10T19:33:43.244271227Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-10T19:34:15.676631706Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-10T19:34:15.682304431Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T19:19:43.533957216Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-10T19:19:43.86715505Z
runtipi sha256:f2d6da26f0bfa88d0cbd7a23c6dbe60a8fb5826bb0e3a421e0174b2a3ec41772 2026-12-10T19:32:34.010000518Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-10T19:14:29.403571416Z
runtipi-queue sha256:c92b338bd0ca80a8a8af2544fbeeeea09cf250bfc7c572b1d4e50b71c5b2c285 2026-12-10T19:14:29.583229999Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-10T19:14:44.788398057Z
runtipi-wizard-release-index-1 sha256:f2d6da26f0bfa88d0cbd7a23c6dbe60a8fb5826bb0e3a421e0174b2a3ec41772 2026-12-10T19:32:30.190923678Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T19:19:30.507558017Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-10T19:19:30.332268831Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T19:17:34.944676847Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-10T19:17:34.748051096Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:e7a075afe625de006e0bbd7a836b7eaf951cfb07a7ac0d840c594e298802306d 2026-12-10T19:36:30.38141892Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T19:23:37.930955607Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-10T19:23:37.92900802Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T19:33:06.286421579Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-10T19:33:05.749501369Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T19:19:07.924424014Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-10T19:19:07.694048806Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-10T19:20:35.51545343Z
wizard-google_wizardapps-wizard-google-1 sha256:db89bbcc8e4ff075f33f6debba8918c5ff1ee9c886b73675aafb5b7ec140f6c6 2026-12-10T19:22:44.183342392Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T19:23:07.111857088Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:ac4584fa6ec37903d9878968e47306a031752f8492cdcbc2db1bd0b4c15978ad 2026-12-10T19:21:15.613059244Z
wizard-ux_wizardapps-wizard-ux-1 sha256:926a5d67d74dd13bcc8a46c5cc18620d38f65ea8778e623efeb8287cab2d03f0 2026-12-10T19:36:15.545142959Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-10T19:20:19.399111486Z
```
</details>
