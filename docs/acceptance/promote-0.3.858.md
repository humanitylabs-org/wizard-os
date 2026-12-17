# Promote 0.3.858 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.858 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.857 → 0.3.858)

**Classification: fix** (every change is a Recommended fix or maintenance).

- wizard-ux#3126 [fix] Unread-at-latest on for everyone, switch removed
- wizard-agent-service#1003 [fix] Recommended fix: the phone's Wizard checks reach every device (ui-preferences wizardReach)

## Evidence

## Installed upgrade 0.3.857 → 0.3.858 on a disposable KVM guest

**Result: PASSED** (20261217T215905Z → 20261217T222605Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.0.6 (2026.9.24) · stable · local bfc3c81caa28) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `e6ae0c2230877274…`.

- Install 0.3.857 (public command, agent-run, `WIZARD_STRICT=1`): done in 1074 s; release.json 0.3.857 pinned.
- Upgrade to 0.3.858: done in 337 s; release.json 0.3.858 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `1427c100…`, .env `52aa6492…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T22:05:11.975308636Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-17T22:05:11.810017169Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T22:08:20.937508103Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T22:08:19.149699403Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T22:08:19.13596265Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T22:08:19.143189654Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T22:08:19.146641312Z
contacts_wizardapps-contacts-1 sha256:cacea6413405af7efdaae645a67f890109dc8a3b5f138162491a2e56e87306a8 2026-12-17T22:09:57.336560723Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T22:03:46.687660035Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-17T22:03:46.521951091Z
messenger_wizardapps-call-auth-1 sha256:a4821576c72a443bd96fc421b2f959da20b1214e66d3b3e209935c68f2776d96 2026-12-17T22:19:07.996340252Z
messenger_wizardapps-call-tunnel-1 sha256:a4821576c72a443bd96fc421b2f959da20b1214e66d3b3e209935c68f2776d96 2026-12-17T22:19:08.005413983Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-17T22:19:23.720519252Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-17T22:19:23.655501213Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-17T22:19:23.812463283Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2026-12-17T22:19:23.603912773Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2026-12-17T22:19:23.814975548Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-17T22:19:23.743623305Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-17T22:19:08.102521412Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-17T22:19:09.842191751Z
messenger_wizardapps-messenger-1 sha256:a4821576c72a443bd96fc421b2f959da20b1214e66d3b3e209935c68f2776d96 2026-12-17T22:19:11.063046922Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-17T22:19:08.102924779Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-17T22:19:23.828873219Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-17T22:19:07.159389585Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-17T22:19:23.815087682Z
messenger_wizardapps-telegram-1 sha256:97fc21dc8e4cc17c223c987baa71d0ec76c12b9f929875aab98722bb08305e25 2026-12-17T22:19:23.747245094Z
messenger_wizardapps-translation-1 sha256:a4821576c72a443bd96fc421b2f959da20b1214e66d3b3e209935c68f2776d96 2026-12-17T22:19:07.941442569Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-17T22:19:23.584912396Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-17T22:19:23.74120006Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T22:05:34.32430087Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-17T22:05:34.559746837Z
runtipi sha256:f0f3d241fc3d534f78cd8f7a6d405b8cedaaf084ecc42251e34c7d7b929a257c 2026-12-17T22:18:24.676838661Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-17T22:00:25.131267648Z
runtipi-queue sha256:43337eefeadfb4e41a3ca19fc469f0bc93db4c318438767eea89c427c1bea657 2026-12-17T22:00:25.314754121Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-17T22:00:40.497963545Z
runtipi-wizard-release-index-1 sha256:f0f3d241fc3d534f78cd8f7a6d405b8cedaaf084ecc42251e34c7d7b929a257c 2026-12-17T22:18:20.356556221Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T22:05:21.419083678Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-17T22:05:21.236974805Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T22:03:32.140285959Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-17T22:03:31.968653993Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:6a6d7947aa6f5b6d2195251f02925ce0713c5b477f7daf8ccda96b61007b6b31 2026-12-17T22:21:42.242852083Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T22:09:32.395681314Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-17T22:09:32.386799962Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T22:18:46.913128322Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-17T22:18:46.27495316Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T22:04:59.217847719Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-17T22:04:59.020311382Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-17T22:06:25.67094956Z
wizard-google_wizardapps-wizard-google-1 sha256:05490cabf84f51ea6540b2da50707a6a89c2d40afb5454c0700f4709f1fcc7f2 2026-12-17T22:08:38.593440288Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T22:09:01.056991499Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:1c4692cbc8e610fdb37e52fa24e0d2544e46ed316c1cfe6ff7e0d649e28177a8 2026-12-17T22:07:11.829052177Z
wizard-ux_wizardapps-wizard-ux-1 sha256:80256cd9d836575115db8d21bc78edbaf33baf56d0edff63c01c8c91163ddb2f 2026-12-17T22:21:24.364479194Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-17T22:06:08.403241571Z
```
</details>
