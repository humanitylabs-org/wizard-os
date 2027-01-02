# Promote 0.3.1061 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.1061 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.1060 → 0.3.1061)

**Classification: fix** (every change is a Recommended fix or maintenance).

- wizard-agent-service#1098 [fix] Recommended fix: an agent's container starts with no more power than it needs
- wizard-agent-service#1102 [fix] Recommended fix: Claude, Tinfoil and Importer sheets open at the box's own address

## Evidence

## Installed upgrade 0.3.1060 → 0.3.1061 on a disposable KVM guest

**Result: PASSED** (20270102T092958Z → 20270102T100318Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.1.3 (2027.1.1) · stable · local 2973acab88a1) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `66795ca0d0026db5…`.

- Install 0.3.1060 (public command, agent-run, `WIZARD_STRICT=1`, For everyone channel): done in 1348 s; release.json 0.3.1060 pinned.
- Upgrade to 0.3.1061: done in 429 s; release.json 0.3.1061 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `0145d658…`, .env `bc972d18…`, SOUL.md `5f8092dc…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T09:37:13.093917894Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2027-01-02T09:37:12.059619363Z
browser_wizardapps-browser-handoff-1 sha256:cd1396e073762a1aed176b8e3c948295a91f39316ecdc8aad10ba2ebe98e51db 2027-01-02T09:37:12.05809982Z
browser_wizardapps-browser-reader-1 sha256:7bad38dd280b964796db17355d403acea4794af9bfc060db0165ccbac7df3605 2027-01-02T09:37:12.377494595Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T09:41:03.643277314Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T09:41:03.638287471Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T09:41:03.613600985Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T09:41:03.639751468Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T09:41:03.598832727Z
contacts_wizardapps-contacts-1 sha256:3ed2b2d6f92e4b4fce1ae0ea0e6759f05799626387ec288962e947565ab7d3dc 2027-01-02T09:43:12.266992063Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T09:34:59.686771364Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2027-01-02T09:34:59.490983968Z
messenger_wizardapps-call-auth-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T09:55:13.574938847Z
messenger_wizardapps-call-tunnel-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T09:55:13.565829906Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2027-01-02T09:55:36.301996141Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2027-01-02T09:55:36.202369741Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2027-01-02T09:55:36.295625866Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2027-01-02T09:55:36.215502063Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2027-01-02T09:55:36.313485285Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2027-01-02T09:55:36.253674842Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2027-01-02T09:55:13.603609534Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2027-01-02T09:55:16.271577039Z
messenger_wizardapps-messenger-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T09:55:17.846058326Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2027-01-02T09:55:13.581894179Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2027-01-02T09:55:36.312920276Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2027-01-02T09:55:12.635077328Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2027-01-02T09:55:36.3250204Z
messenger_wizardapps-telegram-1 sha256:309cab5d413116b091a0791585bd8bcea559e4ccbcb9194195bd1fa5560b915f 2027-01-02T09:55:36.318251645Z
messenger_wizardapps-translation-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T09:55:13.584579325Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2027-01-02T09:55:36.318887852Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2027-01-02T09:55:36.214260076Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T09:37:49.724787443Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2027-01-02T09:37:50.006775058Z
runtipi sha256:b49cd81a786ae58d4f3890414b7258fc581e0d0c285c3bd436a1f3b8f3a040fa 2027-01-02T09:54:04.923389044Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2027-01-02T09:31:32.531484085Z
runtipi-queue sha256:8080b109cf21c965a4bc0015e93b1b64c07f435b1586a959990f7de742934b43 2027-01-02T09:31:32.733457411Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2027-01-02T09:31:47.985701644Z
runtipi-wizard-release-index-1 sha256:b49cd81a786ae58d4f3890414b7258fc581e0d0c285c3bd436a1f3b8f3a040fa 2027-01-02T09:54:00.423803475Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T09:37:29.680083149Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2027-01-02T09:37:29.46372491Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T09:34:44.604795378Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2027-01-02T09:34:44.363559021Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:7d3b40db1d5a6be1a949f2beeae2af194104f016a479b95c309919273d2505a6 2027-01-02T09:58:18.566123463Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T09:42:37.84136567Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2027-01-02T09:42:37.834571411Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T09:54:47.587023658Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:43696e1e73c3beb427ceaec1eb0260eaebc5937fea43bddbf7d8603a0cc8707c 2027-01-02T09:54:47.008652105Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T09:54:33.792783994Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:243a0f79fc76b4206d83d61012dbaa4234b1f8af5607c3b2508b02ab59e34eab 2027-01-02T09:54:33.195199581Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T09:38:59.611972068Z
wizard-google_wizardapps-wizard-google-1 sha256:5a2ad95fa36bb7dbb949fa8e2df3223c7824c2e6b5955719134be5b342202172 2027-01-02T09:41:25.654227828Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T09:41:54.252281192Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:1c4692cbc8e610fdb37e52fa24e0d2544e46ed316c1cfe6ff7e0d649e28177a8 2027-01-02T09:40:01.311186081Z
wizard-ux_wizardapps-wizard-ux-1 sha256:b1f6afb4a359c0de23e0952609d119d64a2069450d88e9422e122941ad06804b 2027-01-02T09:35:26.298055596Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:6b729ce13d1fef4e4b343a64a86db9e98e6efef26d6afee7a6b2240b878e03a8 2027-01-02T09:38:31.277354694Z
```
</details>
