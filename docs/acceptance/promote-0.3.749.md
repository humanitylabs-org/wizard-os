# Promote 0.3.749 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.749 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.735 → 0.3.749)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2643 [fix] Recommended fix: the phone orb wears the lit bar tile's icon, every tile, Messages included
- wizard-ux#2710 [fix] Switch-default: one app frame is on for everyone
- wizard-ux#2716 [maintenance] Maintenance: full collapsed Apps sidebar on for everyone, switch removed
- wizard-ux#2718 [feature] Strong suggestion: short app names in app lists is on for everyone
- wizard-ux#2720 [feature] Strong suggestion: app chats' own quick actions are on for everyone
- wizard-ux#2721 [maintenance] Maintenance: remove the dropped Chats home-screen icon switch and its code
- wizard-ux#2722 [feature] Strong suggestion: hold cards within thumb reach, on for everyone (#2630)
- wizard-ux#2724 [feature] Strong suggestion: App Store button in the Apps menu is on for everyone
- wizard-ux#2729 [feature] Strong suggestion: smaller phone-bar bubbles are on for everyone
- wizard-ux#2730 [feature] Switch-default: orb shows Home and AI chats icons is on for everyone
- wizard-ux#2731 [feature] Switch default: double-tap Home opens Settings, on for everyone
- wizard-ux#2732 [maintenance] Maintenance: remove the dropped Chats-right-of-the-orb switch and its code
- wizard-ux#2733 [fix] Recommended fix: remove the dropped Inbox catch-up cards switch and code
- wizard-ux#2734 [maintenance] Maintenance: remove dropped AI-chats-bottom-row cleanup (switch wizard/phone-bottom-tabs)
- wizard-ux#2735 [maintenance] Maintenance: remove the dropped Centred top dock switch and its code
- wizard-ux#2736 [maintenance] Maintenance: remove dropped Home app-cards/widgets switch (wizard/home-widgets)
- wizard-ux#2737 [maintenance] Maintenance: remove dropped #2174 switch and code (wizard/settings-home)
- wizard-ux#2738 [maintenance] Maintenance: remove dropped phone AI/Humans bar switch (wizard/phone-chat-bar)
- wizard-ux#2739 [maintenance] Maintenance: remove dropped Twin chats switch and its code
- wizard-ux#2740 [feature] Strong suggestion: Inbox: the 3 things that matter now is an owner setting in Settings › Chats, off by default
- wizard-ux#2741 [fix] Recommended fix: remove the dropped AI chats switch and its code
- wizard-ux#2742 [maintenance] Maintenance: remove the dropped desktop-dials switch and its code
- wizard-ux#2743 [maintenance] Maintenance: remove the dropped message-menu switch and its code
- wizard-ux#2744 [maintenance] Maintenance: remove the dropped thread-no-bar switch and its code
- wizard-ux#2745 [fix] Recommended fix: remove the retired wizard/twin-panels switch and its migration
- wizard-ux#2746 [maintenance] Maintenance: remove the dropped Chats + Messenger view switch and all its docked-column code
- wizard-ux#2747 [maintenance] Maintenance: remove the dropped wizard/header-actions switch and its code
- wizard-ux#2748 [maintenance] Maintenance: remove the dropped standalone-app-bottom-navigation switch and its code
- wizard-ux#2749 [feature] Strong suggestion: Bottom app bar on desktop is an owner setting in Settings › Appearance, off by default
- wizard-ux#2750 [feature] Strong suggestion: Tell the team about failed updates is an owner setting in Settings › About & updates, off by default
- wizard-ux#2751 [feature] Smart inbox: only what needs you is an owner setting in Settings › Chats, off by default
- wizard-ux#2752 [fix] Recommended fix: a message waiting behind another chat says it is waiting, not Not sent
- wizard-ux#2754 [fix] Recommended fix: desktop split view opens a new app on the right, never the left
- wizard-ux#2755 [feature] Strong suggestion: bigger desktop text (17px, ~70-character lines) and a Text size setting, behind wizard/text-size
- wizard-ux#2757 [maintenance] Maintenance: remove the dropped Machines on Home and Chat tabs at the bottom switches and their code
- wizard-ux#2758 [feature] Strong suggestion: list the switch for ignored agent offers that stop asking
- wizard-ux#2759 [feature] Strong suggestion: Summary or full reply, Calm offline card, Now playing and one-tap Snooze are on for everyone
- wizard-ux#2760 [feature] Strong suggestion: phone Wizard switcher always at top left, Add a Wizard scans the QR and switches at once (wizard/always-wizard-switcher)
- wizard-ux#2761 [fix] Recommended fix: a full server disk is its own storage warning, never "Can't reach your Wizard?"
- wizard-ux#2763 [feature] Importer opens beside setup's first chat on a fresh box: Mac setup sends the first message itself, so no owner send ever fired in the window (Miguel, 10 Dec 2026)
- wizard-agent-service#900 [fix] Recommended fix: Working rows are timed and previewed by the owner's newest message
- wizard-agent-service#901 [maintenance] Maintenance: parity doc matches app chats' quick actions on for everyone
- wizard-agent-service#902 [maintenance] Maintenance: remove the dropped chats-home-icon agent parity entry
- wizard-agent-service#903 [fix] Recommended fix: Catch me up retries the chat listing after a transient Hermes 5xx (Refs #891)
- wizard-agent-service#904 [fix] Recommended fix: Stop retries for ended messaging chats
- wizard-agent-service#905 [feature] Main agent without the wizard gateway is no longer told to use app tools it doesn't have
- wizard-agent-service#906 [maintenance] Maintenance: drop the dropped Inbox catch-up cards parity entry
- wizard-agent-service#907 [fix] Recommended fix: a message waiting behind another chat stays queued instead of failing
- wizard-agent-service#908 [feature] Strong suggestion: ignored agent offers stop showing as Needs you once the owner moves on
- wizard-agent-service#909 [maintenance] Maintenance: parity matrix entry for the text-size switch
- wizard-app-manager#1509 [maintenance] Maintenance: mirror WizardOS 0.3.734 onto latest (release train)
- wizard-app-manager#1510 [maintenance] Maintenance: mirror WizardOS 0.3.735 onto latest (release train)
- wizard-app-manager#1511 [maintenance] Maintenance: mirror WizardOS stable 0.3.735 (release train, feature)
- wizard-app-manager#1512 [maintenance] Maintenance: mirror WizardOS 0.3.736 onto latest (release train)
- wizard-app-manager#1513 [maintenance] Maintenance: mirror WizardOS 0.3.737 onto latest (release train)
- wizard-app-manager#1514 [maintenance] Maintenance: mirror WizardOS 0.3.738 onto latest (release train)
- wizard-app-manager#1515 [fix] Recommended fix: the App Manager finds apps the host Hermes built on an alongside box
- wizard-app-manager#1516 [maintenance] Maintenance: mirror WizardOS 0.3.739 onto latest (release train)
- wizard-app-manager#1517 [maintenance] Maintenance: mirror WizardOS 0.3.740 onto latest (release train)
- wizard-app-manager#1518 [maintenance] Maintenance: mirror WizardOS 0.3.741 onto latest (release train)
- wizard-app-manager#1519 [maintenance] Maintenance: mirror WizardOS 0.3.742 onto latest (release train)
- wizard-app-manager#1520 [maintenance] Maintenance: mirror WizardOS 0.3.743 onto latest (release train)
- wizard-app-manager#1521 [feature] Strong suggestion: owner settings (like Tell the team about failed updates) work on For everyone too
- wizard-app-manager#1522 [maintenance] Maintenance: mirror WizardOS 0.3.744 onto latest (release train)

## Evidence

## Installed upgrade 0.3.735 → 0.3.749 on a disposable KVM guest

**Result: PASSED** (20261210T033813Z → 20261210T035802Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.0.0 (2026.9.24) · stable · local 2e0157dd9307) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `e6ae0c2230877274…`.

- Install 0.3.735 (public command, agent-run, `WIZARD_STRICT=1`): done in 809 s; release.json 0.3.735 pinned.
- Upgrade to 0.3.749: done in 244 s; release.json 0.3.749 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `c2f02e28…`, .env `d60d9177…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T03:43:46.674562772Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-10T03:43:46.535395152Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-10T03:46:00.446912507Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-10T03:45:59.066320583Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-10T03:45:59.085600786Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-10T03:45:59.047557576Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-10T03:45:59.050583313Z
contacts_wizardapps-contacts-1 sha256:f78d4aeebc7903c6a445e7480e2d765dc0f67e6d235564e66f1f556172e60612 2026-12-10T03:47:18.599592372Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T03:42:31.783414828Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-10T03:42:31.655244834Z
messenger_wizardapps-call-auth-1 sha256:eb934c70c98c68aa9e9fafb6af3a896203809837e022e86abd9069d9fc68cd50 2026-12-10T03:53:43.576893938Z
messenger_wizardapps-call-tunnel-1 sha256:eb934c70c98c68aa9e9fafb6af3a896203809837e022e86abd9069d9fc68cd50 2026-12-10T03:53:43.564798485Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-10T03:53:55.763518745Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-10T03:53:55.765969662Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-10T03:53:55.745816812Z
messenger_wizardapps-instagram-1 sha256:cfba25bf06e97412c5ea60e3c237b6e07b17a8681d2d1c2f7c97db2608fa664d 2026-12-10T03:53:55.722924346Z
messenger_wizardapps-line-1 sha256:1a4adecbf5a23147505a75f404941784174b2ae69aa560731f5ef5afcdc9666a 2026-12-10T03:53:55.770198961Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-10T03:53:55.755273634Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-10T03:53:43.58318922Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-10T03:53:45.21119023Z
messenger_wizardapps-messenger-1 sha256:eb934c70c98c68aa9e9fafb6af3a896203809837e022e86abd9069d9fc68cd50 2026-12-10T03:53:46.250533994Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-10T03:53:43.582704832Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-10T03:53:55.719923853Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-10T03:53:42.806662239Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-10T03:53:55.763752404Z
messenger_wizardapps-telegram-1 sha256:4eac98c972a3dd306380a9b6ba9e94e7f317a2814948c788afb3128bbcba6bca 2026-12-10T03:53:55.770436422Z
messenger_wizardapps-translation-1 sha256:eb934c70c98c68aa9e9fafb6af3a896203809837e022e86abd9069d9fc68cd50 2026-12-10T03:53:43.582932071Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-10T03:53:55.732116808Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-10T03:53:55.743843744Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T03:44:09.242352799Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-10T03:44:09.464889646Z
runtipi sha256:f2d6da26f0bfa88d0cbd7a23c6dbe60a8fb5826bb0e3a421e0174b2a3ec41772 2026-12-10T03:53:16.466632858Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-10T03:39:26.68070294Z
runtipi-queue sha256:c92b338bd0ca80a8a8af2544fbeeeea09cf250bfc7c572b1d4e50b71c5b2c285 2026-12-10T03:39:26.824215021Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-10T03:39:41.97378409Z
runtipi-wizard-release-index-1 sha256:f2d6da26f0bfa88d0cbd7a23c6dbe60a8fb5826bb0e3a421e0174b2a3ec41772 2026-12-10T03:53:13.053842433Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T03:43:55.702043696Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-10T03:43:55.568352735Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T03:42:21.72672009Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-10T03:42:21.584764762Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:89d188fd6c667f5ce1401486cd41cba419c33e54a8dc965c76ca077d388b5140 2026-12-10T03:55:39.740667268Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T03:46:57.25181855Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-10T03:46:57.252607516Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T03:53:29.857289491Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-10T03:53:29.634511292Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T03:43:32.754389987Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-10T03:43:32.603291541Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-10T03:44:43.952237733Z
wizard-google_wizardapps-wizard-google-1 sha256:db89bbcc8e4ff075f33f6debba8918c5ff1ee9c886b73675aafb5b7ec140f6c6 2026-12-10T03:46:13.302431762Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-10T03:46:32.21157167Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:ac4584fa6ec37903d9878968e47306a031752f8492cdcbc2db1bd0b4c15978ad 2026-12-10T03:45:19.030362478Z
wizard-ux_wizardapps-wizard-ux-1 sha256:f686fbf8bb12567d1dba04a00a5ff5dc69fd34b7ded76848ff4f129cd35bee11 2026-12-10T03:55:27.099249855Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-10T03:44:31.663209719Z
```
</details>
