# Promote 0.3.1065 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.1065 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.1063 → 0.3.1065)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-agent-service#1105 [fix] Recommended fix: an agent's tool list holds only what that agent may use
- wizard-app-manager#2048 [maintenance] Maintenance: mirror WizardOS stable 0.3.1055 (release train, feature)
- wizard-app-manager#2049 [maintenance] Maintenance: mirror WizardOS 0.3.1056 onto latest (release train)
- wizard-app-manager#2050 [maintenance] Maintenance: mirror WizardOS stable 0.3.1056 (release train, feature)
- wizard-app-manager#2051 [maintenance] Maintenance: mirror WizardOS 0.3.1057 onto latest (release train)
- wizard-app-manager#2052 [maintenance] Maintenance: mirror WizardOS stable 0.3.1057 (release train, feature)
- wizard-app-manager#2053 [maintenance] Maintenance: mirror WizardOS 0.3.1058 onto latest (release train)
- wizard-app-manager#2054 [maintenance] Maintenance: mirror WizardOS stable 0.3.1058 (release train, feature)
- wizard-app-manager#2055 [maintenance] Maintenance: mirror WizardOS 0.3.1059 onto latest (release train)
- wizard-app-manager#2056 [maintenance] Maintenance: mirror WizardOS 0.3.1060 onto latest (release train)
- wizard-app-manager#2059 [maintenance] Maintenance: mirror WizardOS stable 0.3.1060 (release train, fix)
- wizard-app-manager#2060 [maintenance] Maintenance: mirror WizardOS 0.3.1061 onto latest (release train)
- wizard-app-manager#2061 [maintenance] Maintenance: mirror WizardOS stable 0.3.1061 (release train, fix)
- wizard-app-manager#2062 [maintenance] Maintenance: mirror WizardOS 0.3.1062 onto latest (release train)
- wizard-app-manager#2063 [feature] Keep an app's sockets out of stock Runtipi's pre-update copy
- wizard-app-manager#2064 [maintenance] Maintenance: mirror WizardOS stable 0.3.1062 (release train, feature)
- wizard-app-manager#2065 [maintenance] Maintenance: mirror WizardOS 0.3.1063 onto latest (release train)
- wizard-app-manager#2066 [maintenance] Maintenance: mirror WizardOS stable 0.3.1063 (release train, feature)
- wizard-app-manager#2067 [maintenance] Maintenance: mirror WizardOS 0.3.1064 onto latest (release train)
- wizard-app-manager#2068 [fix] Recommended fix: an app update that adds a one-shot job no longer fails on stock Runtipi

## Evidence

## Installed upgrade 0.3.1063 → 0.3.1065 on a disposable KVM guest

**Result: PASSED** (20270102T124634Z → 20270102T131724Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.1.3 (2027.1.1) · stable · local 2973acab88a1) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `66795ca0d0026db5…`.

- Install 0.3.1063 (public command, agent-run, `WIZARD_STRICT=1`, For everyone channel): done in 1225 s; release.json 0.3.1063 pinned.
- Upgrade to 0.3.1065: done in 398 s; release.json 0.3.1065 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `0145d658…`, .env `e52bab53…`, SOUL.md `5f8092dc…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T12:53:11.391496694Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2027-01-02T12:53:10.584855803Z
browser_wizardapps-browser-handoff-1 sha256:cd1396e073762a1aed176b8e3c948295a91f39316ecdc8aad10ba2ebe98e51db 2027-01-02T12:53:10.586114981Z
browser_wizardapps-browser-reader-1 sha256:7bad38dd280b964796db17355d403acea4794af9bfc060db0165ccbac7df3605 2027-01-02T12:53:10.842762863Z
connected-accounts_wizardapps-google-broker-1 sha256:02a9879c871b7cf2de075d6406e7d00009374154ade1b81c44fc400a3846eeb1 2027-01-02T12:56:41.629475482Z
connected-accounts_wizardapps-media-worker-1 sha256:02a9879c871b7cf2de075d6406e7d00009374154ade1b81c44fc400a3846eeb1 2027-01-02T12:56:38.735817307Z
connected-accounts_wizardapps-private-worker-1 sha256:02a9879c871b7cf2de075d6406e7d00009374154ade1b81c44fc400a3846eeb1 2027-01-02T12:56:38.73756375Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:02a9879c871b7cf2de075d6406e7d00009374154ade1b81c44fc400a3846eeb1 2027-01-02T12:56:38.745863658Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:02a9879c871b7cf2de075d6406e7d00009374154ade1b81c44fc400a3846eeb1 2027-01-02T12:56:38.695340684Z
contacts_wizardapps-contacts-1 sha256:3ed2b2d6f92e4b4fce1ae0ea0e6759f05799626387ec288962e947565ab7d3dc 2027-01-02T12:58:52.583217936Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T12:51:14.31360825Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2027-01-02T12:51:14.116483406Z
messenger_wizardapps-call-auth-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T13:09:41.004603951Z
messenger_wizardapps-call-tunnel-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T13:09:41.011457945Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2027-01-02T13:10:02.141030276Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2027-01-02T13:10:02.058019515Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2027-01-02T13:10:02.069729627Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2027-01-02T13:10:02.100331173Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2027-01-02T13:10:02.154185501Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2027-01-02T13:10:02.049526788Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2027-01-02T13:09:41.015153849Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2027-01-02T13:09:43.575568694Z
messenger_wizardapps-messenger-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T13:09:45.519273101Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2027-01-02T13:09:41.007732996Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2027-01-02T13:10:02.161016126Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2027-01-02T13:09:40.157690392Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2027-01-02T13:10:01.977858765Z
messenger_wizardapps-telegram-1 sha256:309cab5d413116b091a0791585bd8bcea559e4ccbcb9194195bd1fa5560b915f 2027-01-02T13:10:02.143776776Z
messenger_wizardapps-translation-1 sha256:ba6e6ab93d6fc7eecd5ab6c65f10db87c345dfb3f675940073af6cfbc3cb6477 2027-01-02T13:09:41.02008082Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2027-01-02T13:10:01.960108956Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2027-01-02T13:10:02.162203954Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T12:53:41.207981255Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2027-01-02T12:53:41.444775149Z
runtipi sha256:b49cd81a786ae58d4f3890414b7258fc581e0d0c285c3bd436a1f3b8f3a040fa 2027-01-02T13:08:43.675187031Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2027-01-02T12:47:56.348949564Z
runtipi-queue sha256:8080b109cf21c965a4bc0015e93b1b64c07f435b1586a959990f7de742934b43 2027-01-02T12:47:56.558436807Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2027-01-02T12:48:11.806839025Z
runtipi-wizard-release-index-1 sha256:b49cd81a786ae58d4f3890414b7258fc581e0d0c285c3bd436a1f3b8f3a040fa 2027-01-02T13:08:39.063503698Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T12:53:25.799286323Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2027-01-02T12:53:25.503489775Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T12:51:01.821426129Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2027-01-02T12:51:01.585062116Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:4278d891b54230c215b311f48d4031c19086ea2bf57107de57f65fae69f09104 2027-01-02T13:12:29.534146136Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T12:58:07.675968826Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2027-01-02T12:58:07.678424654Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T13:09:18.708022455Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:8ae36f4a1d6c05dbc472ff7658c5b5a96ce9c4c3516104253aea6d8e66cac4af 2027-01-02T13:09:18.182984903Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T13:09:07.562040682Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:ad05799dd8cf2be9bbf8425c6e9a6ffd96bd2844b33b8a1064c7eb46fb8a49f5 2027-01-02T13:09:06.96597083Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T12:54:39.327354808Z
wizard-google_wizardapps-wizard-google-1 sha256:5a2ad95fa36bb7dbb949fa8e2df3223c7824c2e6b5955719134be5b342202172 2027-01-02T12:57:00.545469671Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2027-01-02T12:57:27.694209312Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:1c4692cbc8e610fdb37e52fa24e0d2544e46ed316c1cfe6ff7e0d649e28177a8 2027-01-02T12:55:39.17612497Z
wizard-ux_wizardapps-wizard-ux-1 sha256:9deb96e8276c2a084f3763c092570c42307d7dda8c1da1f23c0ab38f14b7ec47 2027-01-02T12:51:39.580470476Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:6b729ce13d1fef4e4b343a64a86db9e98e6efef26d6afee7a6b2240b878e03a8 2027-01-02T12:54:18.785333437Z
```
</details>
