# Promote 0.3.1027 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.1027 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.1026 → 0.3.1027)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#3422 [fix] Recommended fix: the voice note's play button is bigger, centred and follows the skin
- wizard-ux#3423 [fix] Recommended fix: the dot beside an app in the Apps column says "open" when you point at it
- wizard-app-manager#1957 [feature] Strong suggestion: set up an external drive and put a checked copy of the photos on it, after the owner's yes (switch wizard/external-drive, off)
- wizard-app-manager#1967 [fix] Recommended fix: an app's own dashboard login is left alone at every update (#1921)
- wizard-app-manager#1969 [maintenance] Maintenance: mirror WizardOS 0.3.1026 onto latest (release train)

## Evidence

## Installed upgrade 0.3.1026 → 0.3.1027 on a disposable KVM guest

**Result: PASSED** (20270101T060804Z → 20270101T063036Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.1.2 (2026.9.24) · stable · local d8778557d325) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `66795ca0d0026db5…`.

- Install 0.3.1026 (public command, agent-run, `WIZARD_STRICT=1`, For everyone channel): done in 888 s; release.json 0.3.1026 pinned.
- Upgrade to 0.3.1027: done in 260 s; release.json 0.3.1027 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `cc5927b8…`, .env `1ff58226…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T06:13:26.510942185Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2027-01-01T06:13:25.956714434Z
browser_wizardapps-browser-handoff-1 sha256:cd1396e073762a1aed176b8e3c948295a91f39316ecdc8aad10ba2ebe98e51db 2027-01-01T06:13:25.953762338Z
browser_wizardapps-browser-reader-1 sha256:7bad38dd280b964796db17355d403acea4794af9bfc060db0165ccbac7df3605 2027-01-01T06:13:26.189860459Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-01T06:15:57.010767764Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-01T06:15:57.049446962Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-01T06:15:57.030239532Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-01T06:15:57.032469422Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-01T06:15:57.047656466Z
contacts_wizardapps-contacts-1 sha256:3ed2b2d6f92e4b4fce1ae0ea0e6759f05799626387ec288962e947565ab7d3dc 2027-01-01T06:17:14.55690159Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T06:11:57.787912151Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2027-01-01T06:11:57.6677772Z
messenger_wizardapps-call-auth-1 sha256:43926823646a21258f1d5ea6785b3a340e2a1f385c8a38058b714f264c27b64c 2027-01-01T06:24:44.946762485Z
messenger_wizardapps-call-tunnel-1 sha256:43926823646a21258f1d5ea6785b3a340e2a1f385c8a38058b714f264c27b64c 2027-01-01T06:24:44.93086202Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2027-01-01T06:24:56.084190203Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2027-01-01T06:24:56.152087181Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2027-01-01T06:24:56.115114662Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2027-01-01T06:24:56.163556847Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2027-01-01T06:24:56.058108624Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2027-01-01T06:24:56.16293996Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2027-01-01T06:24:45.006353605Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2027-01-01T06:24:46.115580201Z
messenger_wizardapps-messenger-1 sha256:43926823646a21258f1d5ea6785b3a340e2a1f385c8a38058b714f264c27b64c 2027-01-01T06:24:47.067047471Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2027-01-01T06:24:44.928139724Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2027-01-01T06:24:56.068760151Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2027-01-01T06:24:44.190769861Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2027-01-01T06:24:56.051979395Z
messenger_wizardapps-telegram-1 sha256:309cab5d413116b091a0791585bd8bcea559e4ccbcb9194195bd1fa5560b915f 2027-01-01T06:24:56.128497238Z
messenger_wizardapps-translation-1 sha256:43926823646a21258f1d5ea6785b3a340e2a1f385c8a38058b714f264c27b64c 2027-01-01T06:24:44.950671951Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2027-01-01T06:24:56.074005124Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2027-01-01T06:24:56.06047742Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T06:13:46.592470803Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2027-01-01T06:13:46.815423045Z
runtipi sha256:4ef1c4aa3b0faa355ff0960c5d3bb8c8471fd6d40530bac8e70ab3a9205ccb9a 2027-01-01T06:24:11.166590111Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2027-01-01T06:09:09.534626325Z
runtipi-queue sha256:8080b109cf21c965a4bc0015e93b1b64c07f435b1586a959990f7de742934b43 2027-01-01T06:09:09.67551673Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2027-01-01T06:09:20.39916523Z
runtipi-wizard-release-index-1 sha256:4ef1c4aa3b0faa355ff0960c5d3bb8c8471fd6d40530bac8e70ab3a9205ccb9a 2027-01-01T06:24:07.625873665Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T06:13:35.426944496Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2027-01-01T06:13:35.279182422Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T06:11:45.876784812Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2027-01-01T06:11:45.742040016Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:5d8f5c54f70d94c5cb281b6ea951c090b28182cac08a64958511c384f942c3d4 2027-01-01T06:12:06.080608099Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T06:16:53.857239654Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2027-01-01T06:16:53.856544778Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T06:24:31.995219696Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2027-01-01T06:24:31.748371174Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T06:12:57.393113025Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2027-01-01T06:12:57.250362736Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2027-01-01T06:14:26.237261901Z
wizard-google_wizardapps-wizard-google-1 sha256:5a2ad95fa36bb7dbb949fa8e2df3223c7824c2e6b5955719134be5b342202172 2027-01-01T06:16:12.51718462Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T06:16:29.066880476Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:1c4692cbc8e610fdb37e52fa24e0d2544e46ed316c1cfe6ff7e0d649e28177a8 2027-01-01T06:15:06.846169958Z
wizard-ux_wizardapps-wizard-ux-1 sha256:f0693a03816df2c6a89120a3139952c079ca82a519b328a13bb8c813e1c2e92b 2027-01-01T06:26:36.24013964Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2027-01-01T06:14:11.624251553Z
```
</details>
