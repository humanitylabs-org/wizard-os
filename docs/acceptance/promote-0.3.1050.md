# Promote 0.3.1050 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.1050 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.1048 → 0.3.1050)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#3452 [feature] Strong suggestion: a project's chats sort as Smart inbox does, Done in one line (switch wizard/projects, off)
- wizard-app-manager#2022 [fix] Recommended fix: a Store Get or Update that runs across Runtipi's store refresh installs the chosen version
- wizard-app-manager#2023 [fix] Recommended fix: installed apps accept changes at Wizard's root address when it was added after them
- wizard-app-manager#2026 [maintenance] Maintenance: mirror WizardOS stable 0.3.1047 (release train, feature)
- wizard-app-manager#2027 [maintenance] Maintenance: mirror WizardOS 0.3.1048 onto latest (release train)
- wizard-app-manager#2029 [maintenance] Maintenance: mirror WizardOS stable 0.3.1048 (release train, feature)
- wizard-app-manager#2032 [maintenance] Maintenance: mirror WizardOS 0.3.1049 onto latest (release train)
- default app connection-router: wizard-connection-router f46a8672 0.1.4 -> wizard-connection-router 209dd556 0.1.14

## Evidence

## Installed upgrade 0.3.1048 → 0.3.1050 on a disposable KVM guest

**Result: PASSED** (20270102T005217Z → 20270102T011932Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.1.3 (2027.1.1) · stable · local 2973acab88a1) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `66795ca0d0026db5…`.

- Install 0.3.1048 (public command, agent-run, `WIZARD_STRICT=1`, For everyone channel): done in 1106 s; release.json 0.3.1048 pinned.
- Upgrade to 0.3.1050: done in 321 s; release.json 0.3.1050 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `0145d658…`, .env `fd9b62b4…`, SOUL.md `5f8092dc…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T00:59:12.337835927Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2027-01-02T00:59:11.51363461Z
browser_wizardapps-browser-handoff-1 sha256:cd1396e073762a1aed176b8e3c948295a91f39316ecdc8aad10ba2ebe98e51db 2027-01-02T00:59:11.512731609Z
browser_wizardapps-browser-reader-1 sha256:7bad38dd280b964796db17355d403acea4794af9bfc060db0165ccbac7df3605 2027-01-02T00:59:11.953854901Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T01:02:22.695342627Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T01:02:20.434413409Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T01:02:20.42601814Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T01:02:20.437296045Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2027-01-02T01:02:20.429589419Z
contacts_wizardapps-contacts-1 sha256:3ed2b2d6f92e4b4fce1ae0ea0e6759f05799626387ec288962e947565ab7d3dc 2027-01-02T01:03:59.273330343Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T00:57:13.709545954Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2027-01-02T00:57:13.531635479Z
messenger_wizardapps-call-auth-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T01:12:46.860196531Z
messenger_wizardapps-call-tunnel-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T01:12:46.807870877Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2027-01-02T01:13:01.652064019Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2027-01-02T01:13:01.599402515Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2027-01-02T01:13:01.906352549Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2027-01-02T01:13:01.620354596Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2027-01-02T01:13:01.59466618Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2027-01-02T01:13:01.905871788Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2027-01-02T01:12:46.881546741Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2027-01-02T01:12:48.995890249Z
messenger_wizardapps-messenger-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T01:12:50.388150196Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2027-01-02T01:12:46.811263902Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2027-01-02T01:13:01.659389778Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2027-01-02T01:12:45.89711626Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2027-01-02T01:13:02.101101961Z
messenger_wizardapps-telegram-1 sha256:309cab5d413116b091a0791585bd8bcea559e4ccbcb9194195bd1fa5560b915f 2027-01-02T01:13:01.611351192Z
messenger_wizardapps-translation-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T01:12:46.882121261Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2027-01-02T01:13:02.10145197Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2027-01-02T01:13:02.121643353Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T00:59:39.575794944Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2027-01-02T00:59:39.798433143Z
runtipi sha256:4ef1c4aa3b0faa355ff0960c5d3bb8c8471fd6d40530bac8e70ab3a9205ccb9a 2027-01-02T01:12:08.68253105Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2027-01-02T00:53:35.794030664Z
runtipi-queue sha256:8080b109cf21c965a4bc0015e93b1b64c07f435b1586a959990f7de742934b43 2027-01-02T00:53:35.978346908Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2027-01-02T00:53:51.184118894Z
runtipi-wizard-release-index-1 sha256:4ef1c4aa3b0faa355ff0960c5d3bb8c8471fd6d40530bac8e70ab3a9205ccb9a 2027-01-02T01:12:05.015216209Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T00:59:24.816057602Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2027-01-02T00:59:24.616735539Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T00:56:58.650967225Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2027-01-02T00:56:58.329713771Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:f9d54fe8d579ed401f2272b201a24c4c08ea7e5dd802f62c1cdef8ccf7950b72 2027-01-02T00:57:25.857336686Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T01:03:33.435517595Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2027-01-02T01:03:33.437460157Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T01:12:29.027420269Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:43696e1e73c3beb427ceaec1eb0260eaebc5937fea43bddbf7d8603a0cc8707c 2027-01-02T01:12:28.638880887Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T00:58:31.279858929Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:243a0f79fc76b4206d83d61012dbaa4234b1f8af5607c3b2508b02ab59e34eab 2027-01-02T00:58:31.066612137Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T01:15:19.353465974Z
wizard-google_wizardapps-wizard-google-1 sha256:5a2ad95fa36bb7dbb949fa8e2df3223c7824c2e6b5955719134be5b342202172 2027-01-02T01:02:39.946657011Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T01:03:00.520079247Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:1c4692cbc8e610fdb37e52fa24e0d2544e46ed316c1cfe6ff7e0d649e28177a8 2027-01-02T01:01:17.239610712Z
wizard-ux_wizardapps-wizard-ux-1 sha256:f5d1b4f444ed48a0afec63bd49ed04d130444b3c1bec967f8569833b0b3e8f83 2027-01-02T01:14:59.803003122Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:6b729ce13d1fef4e4b343a64a86db9e98e6efef26d6afee7a6b2240b878e03a8 2027-01-02T01:00:13.274338126Z
```
</details>
