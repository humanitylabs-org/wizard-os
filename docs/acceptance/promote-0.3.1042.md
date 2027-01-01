# Promote 0.3.1042 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.1042 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.1040 → 0.3.1042)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#3444 [fix] Recommended fix: a photo still uploading stays with the unsent message it was added to
- wizard-ux#3445 [feature] Projects home shows only projects, no Other chats list (switch wizard/projects)
- wizard-app-manager#1973 [fix] Recommended fix: the owner's own apps come along when a box moves to stock Runtipi
- wizard-app-manager#2004 [maintenance] Maintenance: mirror WizardOS 0.3.1040 onto latest (release train)
- wizard-app-manager#2005 [maintenance] Maintenance: mirror WizardOS stable 0.3.1040 (release train, feature)

## Evidence

## Installed upgrade 0.3.1040 → 0.3.1042 on a disposable KVM guest

**Result: PASSED** (20270101T173337Z → 20270101T175405Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.1.2 (2026.9.24) · stable · local d8778557d325) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `66795ca0d0026db5…`.

- Install 0.3.1040 (public command, agent-run, `WIZARD_STRICT=1`, For everyone channel): done in 827 s; release.json 0.3.1040 pinned.
- Upgrade to 0.3.1042: done in 198 s; release.json 0.3.1042 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `cc5927b8…`, .env `55fb8007…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T17:39:04.235030082Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2027-01-01T17:39:03.873012155Z
browser_wizardapps-browser-handoff-1 sha256:cd1396e073762a1aed176b8e3c948295a91f39316ecdc8aad10ba2ebe98e51db 2027-01-01T17:39:03.872211909Z
browser_wizardapps-browser-reader-1 sha256:7bad38dd280b964796db17355d403acea4794af9bfc060db0165ccbac7df3605 2027-01-01T17:39:04.031347377Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-01T17:41:20.483932482Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-01T17:41:20.481143332Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-01T17:41:20.469364069Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-01T17:41:20.479665838Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-01T17:41:20.471540645Z
contacts_wizardapps-contacts-1 sha256:3ed2b2d6f92e4b4fce1ae0ea0e6759f05799626387ec288962e947565ab7d3dc 2027-01-01T17:42:32.887426791Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T17:37:39.032995792Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2027-01-01T17:37:38.93072002Z
messenger_wizardapps-call-auth-1 sha256:5deae072ed46ddc4703a5c192e5396d20229c434685234eb1181f58720a2fa22 2027-01-01T17:49:05.923888095Z
messenger_wizardapps-call-tunnel-1 sha256:5deae072ed46ddc4703a5c192e5396d20229c434685234eb1181f58720a2fa22 2027-01-01T17:49:05.919306268Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2027-01-01T17:49:14.578422218Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2027-01-01T17:49:14.617207397Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2027-01-01T17:49:14.652845942Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2027-01-01T17:49:14.657330743Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2027-01-01T17:49:14.661129235Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2027-01-01T17:49:14.576846916Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2027-01-01T17:49:05.904379429Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2027-01-01T17:49:07.294310272Z
messenger_wizardapps-messenger-1 sha256:5deae072ed46ddc4703a5c192e5396d20229c434685234eb1181f58720a2fa22 2027-01-01T17:49:08.087682674Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2027-01-01T17:49:05.88249187Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2027-01-01T17:49:14.665220451Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2027-01-01T17:49:05.186677477Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2027-01-01T17:49:14.664808543Z
messenger_wizardapps-telegram-1 sha256:309cab5d413116b091a0791585bd8bcea559e4ccbcb9194195bd1fa5560b915f 2027-01-01T17:49:14.665047151Z
messenger_wizardapps-translation-1 sha256:5deae072ed46ddc4703a5c192e5396d20229c434685234eb1181f58720a2fa22 2027-01-01T17:49:05.905745709Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2027-01-01T17:49:14.653935141Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2027-01-01T17:49:14.646144632Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T17:39:23.609541903Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2027-01-01T17:39:23.787290319Z
runtipi sha256:4ef1c4aa3b0faa355ff0960c5d3bb8c8471fd6d40530bac8e70ab3a9205ccb9a 2027-01-01T17:48:41.948123833Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2027-01-01T17:34:40.770600014Z
runtipi-queue sha256:8080b109cf21c965a4bc0015e93b1b64c07f435b1586a959990f7de742934b43 2027-01-01T17:34:40.88261168Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2027-01-01T17:34:56.006621151Z
runtipi-wizard-release-index-1 sha256:4ef1c4aa3b0faa355ff0960c5d3bb8c8471fd6d40530bac8e70ab3a9205ccb9a 2027-01-01T17:48:38.708086531Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T17:39:12.630162945Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2027-01-01T17:39:12.499519212Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T17:37:26.943391603Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2027-01-01T17:37:26.839540026Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:f9d54fe8d579ed401f2272b201a24c4c08ea7e5dd802f62c1cdef8ccf7950b72 2027-01-01T17:37:49.339031686Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T17:42:14.068195006Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2027-01-01T17:42:14.069577077Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T17:48:53.509141202Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:f051b524acfe6d9c2575c5656a9895b3d4e011209364eedbed6ebaae73429c20 2027-01-01T17:48:53.286697145Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T17:38:35.134748458Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:4e1bf120ecc64334315fd1d7dc1d05fcb07508e39f76130669855a57e9c1de4b 2027-01-01T17:38:34.992512489Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2027-01-01T17:39:57.159431912Z
wizard-google_wizardapps-wizard-google-1 sha256:5a2ad95fa36bb7dbb949fa8e2df3223c7824c2e6b5955719134be5b342202172 2027-01-01T17:41:33.40504678Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-01T17:41:50.072956557Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:1c4692cbc8e610fdb37e52fa24e0d2544e46ed316c1cfe6ff7e0d649e28177a8 2027-01-01T17:40:33.020519273Z
wizard-ux_wizardapps-wizard-ux-1 sha256:4657a79b0f5ba1878595ab35a809a628025a7ad852f7cca28439bebec7c254c9 2027-01-01T17:50:35.024529326Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:6b729ce13d1fef4e4b343a64a86db9e98e6efef26d6afee7a6b2240b878e03a8 2027-01-01T17:39:45.180175284Z
```
</details>
