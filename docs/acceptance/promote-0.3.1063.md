# Promote 0.3.1063 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.1063 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.1062 → 0.3.1063)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#3470 [fix] Recommended fix: safe mode lasts for one load, so the phone's switches come back (Phone 0.10.147)
- wizard-ux#3471 [fix] Recommended fix: an app that can't open says why and offers the fix, instead of getting ready forever
- default app ai-connection: wizard-chatgpt 443c163f 0.2.29 -> wizard-chatgpt bda70e21 0.2.30
- default app claude-subscription: wizard-claude f4486da4 0.2.35 -> wizard-claude 5171ea6d 0.2.36

## Evidence

## Installed upgrade 0.3.1062 → 0.3.1063 on a disposable KVM guest

**Result: PASSED** (20270102T111642Z → 20270102T114909Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.1.3 (2027.1.1) · stable · local 2973acab88a1) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `66795ca0d0026db5…`.

- Install 0.3.1062 (public command, agent-run, `WIZARD_STRICT=1`, For everyone channel): done in 1270 s; release.json 0.3.1062 pinned.
- Upgrade to 0.3.1063: done in 459 s; release.json 0.3.1063 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `0145d658…`, .env `c9e8ca93…`, SOUL.md `5f8092dc…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T11:23:16.949793472Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2027-01-02T11:23:16.057715911Z
browser_wizardapps-browser-handoff-1 sha256:cd1396e073762a1aed176b8e3c948295a91f39316ecdc8aad10ba2ebe98e51db 2027-01-02T11:23:16.061285958Z
browser_wizardapps-browser-reader-1 sha256:7bad38dd280b964796db17355d403acea4794af9bfc060db0165ccbac7df3605 2027-01-02T11:23:16.383481006Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T11:26:44.625848738Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T11:26:41.771661763Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T11:26:41.784120362Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T11:26:41.786862887Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T11:26:41.783768502Z
contacts_wizardapps-contacts-1 sha256:3ed2b2d6f92e4b4fce1ae0ea0e6759f05799626387ec288962e947565ab7d3dc 2027-01-02T11:28:44.65535939Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T11:21:23.747695747Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2027-01-02T11:21:23.539416946Z
messenger_wizardapps-call-auth-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T11:40:27.226809841Z
messenger_wizardapps-call-tunnel-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T11:40:27.213596641Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2027-01-02T11:40:47.762541557Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2027-01-02T11:40:47.776034285Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2027-01-02T11:40:47.785559808Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2027-01-02T11:40:47.768165768Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2027-01-02T11:40:47.814781626Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2027-01-02T11:40:47.801693126Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2027-01-02T11:40:27.220106191Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2027-01-02T11:40:29.744899203Z
messenger_wizardapps-messenger-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T11:40:31.174996679Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2027-01-02T11:40:27.226286821Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2027-01-02T11:40:47.813996174Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2027-01-02T11:40:26.196540215Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2027-01-02T11:40:47.799413553Z
messenger_wizardapps-telegram-1 sha256:309cab5d413116b091a0791585bd8bcea559e4ccbcb9194195bd1fa5560b915f 2027-01-02T11:40:47.795248106Z
messenger_wizardapps-translation-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T11:40:27.229919176Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2027-01-02T11:40:47.768970456Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2027-01-02T11:40:47.815312221Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T11:23:46.096057863Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2027-01-02T11:23:46.391462743Z
runtipi sha256:b49cd81a786ae58d4f3890414b7258fc581e0d0c285c3bd436a1f3b8f3a040fa 2027-01-02T11:39:27.120770895Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2027-01-02T11:18:07.385481191Z
runtipi-queue sha256:8080b109cf21c965a4bc0015e93b1b64c07f435b1586a959990f7de742934b43 2027-01-02T11:18:07.583291256Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2027-01-02T11:18:22.808726995Z
runtipi-wizard-release-index-1 sha256:b49cd81a786ae58d4f3890414b7258fc581e0d0c285c3bd436a1f3b8f3a040fa 2027-01-02T11:39:22.601818456Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T11:23:30.817867023Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2027-01-02T11:23:30.617254874Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T11:21:11.33950716Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2027-01-02T11:21:11.121372031Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:129300b656d75ec5ff7f0cb8ac5f6c82e7e7be0bf1cd3770d1ff191a1a359da5 2027-01-02T11:21:35.07989639Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T11:28:12.281575558Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2027-01-02T11:28:12.28276194Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T11:43:42.577811414Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:8ae36f4a1d6c05dbc472ff7658c5b5a96ce9c4c3516104253aea6d8e66cac4af 2027-01-02T11:43:42.131570409Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T11:44:04.015942051Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:ad05799dd8cf2be9bbf8425c6e9a6ffd96bd2844b33b8a1064c7eb46fb8a49f5 2027-01-02T11:44:03.591720216Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T11:24:43.379871361Z
wizard-google_wizardapps-wizard-google-1 sha256:5a2ad95fa36bb7dbb949fa8e2df3223c7824c2e6b5955719134be5b342202172 2027-01-02T11:27:04.691033897Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T11:27:32.147441933Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:1c4692cbc8e610fdb37e52fa24e0d2544e46ed316c1cfe6ff7e0d649e28177a8 2027-01-02T11:25:43.434604024Z
wizard-ux_wizardapps-wizard-ux-1 sha256:9deb96e8276c2a084f3763c092570c42307d7dda8c1da1f23c0ab38f14b7ec47 2027-01-02T11:43:26.432386587Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:6b729ce13d1fef4e4b343a64a86db9e98e6efef26d6afee7a6b2240b878e03a8 2027-01-02T11:24:22.165742476Z
```
</details>
