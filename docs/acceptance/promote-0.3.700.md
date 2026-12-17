# Promote 0.3.700 (release train)

## Why

- 0.3.700 carries hotfix wizard-ux#2569: hotfix lane (wizard-os#434), shortened soak with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.697 → 0.3.700)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2560 [fix] Recommended fix: a reply's failure reason shows for everyone
- wizard-ux#2561 [feature] Strong suggestion: private agent ready ahead on for everyone (switch wizard/private-agent-ahead removed)
- wizard-ux#2562 [feature] Strong suggestion: short app names in the bar on for everyone (switch wizard/app-short-names removed)
- wizard-ux#2563 [fix] Recommended fix: Repair the agent's Wizard connection is on for everyone
- wizard-ux#2569 [feature] Get Wizard on your phone banner; a phone joining a set-up Wizard opens straight into its chat (sprint mode)
- wizard-agent-service#878 [feature] Strong suggestion: private agent ready ahead on for everyone (switch wizard/private-agent-ahead removed)
- wizard-app-manager#1431 [maintenance] Maintenance: mirror WizardOS 0.3.697 onto latest (release train)
- wizard-app-manager#1432 [maintenance] Maintenance: mirror WizardOS stable 0.3.697 (release train, feature)
- wizard-app-manager#1433 [fix] Recommended fix: the gateway token repair runs for everyone
- wizard-app-manager#1434 [maintenance] Maintenance: mirror WizardOS 0.3.698 onto latest (release train)

## Evidence

The promotion run skipped the rig (a sprint-mode skip input, reverted in wizard-os#1433). The upgrade test was then run by hand on the KVM rig (oscar-main, public os.sh, public mirror), before the wizard-app-manager stable mirror (#1438) merged:

## Installed upgrade 0.3.697 → 0.3.700 on a disposable KVM guest

**Result: PASSED** (20261208T064500Z → 20261208T071610Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.6 (2026.9.24) · stable · local a6d60eda2aa6) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `80ad16b56fe56111…`.

- Install 0.3.697 (public command, agent-run, `WIZARD_STRICT=1`): done in 1324 s; release.json 0.3.697 pinned.
- Upgrade to 0.3.700: done in 324 s; release.json 0.3.700 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `eb4ca77b…`, .env `0fdf727a…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T06:55:33.559068938Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-08T06:55:33.395760755Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T06:59:25.741995148Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T06:59:23.563658304Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T06:59:23.535958442Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T06:59:23.53577993Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T06:59:23.535927555Z
contacts_wizardapps-contacts-1 sha256:8ea337a99444fc4d089a571dd73050334cc573ce2f5cc21ab8bf1d77ca4fbdcf 2026-12-08T07:01:19.165392498Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T06:52:48.366379675Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-08T06:52:48.124164794Z
messenger_wizardapps-call-auth-1 sha256:1e51dcf18de8644578cc3190821b8e89c0caeae976de3ab7f55db0a34067ebef 2026-12-08T07:09:17.910408897Z
messenger_wizardapps-call-tunnel-1 sha256:1e51dcf18de8644578cc3190821b8e89c0caeae976de3ab7f55db0a34067ebef 2026-12-08T07:09:17.899656944Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-08T07:09:33.36024422Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-08T07:09:33.393804119Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-08T07:09:33.384473627Z
messenger_wizardapps-instagram-1 sha256:cfba25bf06e97412c5ea60e3c237b6e07b17a8681d2d1c2f7c97db2608fa664d 2026-12-08T07:09:33.393804038Z
messenger_wizardapps-line-1 sha256:1a4adecbf5a23147505a75f404941784174b2ae69aa560731f5ef5afcdc9666a 2026-12-08T07:09:33.329769394Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-08T07:09:33.273610146Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-08T07:09:17.887310517Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-08T07:09:19.290646326Z
messenger_wizardapps-messenger-1 sha256:1e51dcf18de8644578cc3190821b8e89c0caeae976de3ab7f55db0a34067ebef 2026-12-08T07:09:20.40703136Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-08T07:09:17.902550712Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-08T07:09:33.372121551Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-08T07:09:17.146855336Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-08T07:09:33.394376086Z
messenger_wizardapps-telegram-1 sha256:4eac98c972a3dd306380a9b6ba9e94e7f317a2814948c788afb3128bbcba6bca 2026-12-08T07:09:33.385266727Z
messenger_wizardapps-translation-1 sha256:1e51dcf18de8644578cc3190821b8e89c0caeae976de3ab7f55db0a34067ebef 2026-12-08T07:09:17.914085555Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-08T07:09:33.29947794Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-08T07:09:33.383523406Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T06:56:16.859597367Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-08T06:56:17.053576823Z
runtipi sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-08T07:08:45.777037598Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-08T06:46:56.141877281Z
runtipi-queue sha256:c71e1fed771e837b535e8dc6f54f09b6048190b71e85003d02afc07e6542f0df 2026-12-08T06:46:55.778059583Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-08T06:47:21.818033131Z
runtipi-wizard-release-index-1 sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-08T07:08:42.000435863Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T06:55:48.602371841Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-08T06:55:48.39074713Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T06:52:17.304494787Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-08T06:52:16.937820864Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:74bcdd8c39f81fa7c1156db87dd39e2093fe12518eb6ce939dbbd7e8e650a2c7 2026-12-08T07:12:04.52855473Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T07:00:53.083785929Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-08T07:00:53.076042128Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T07:09:03.429634063Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-08T07:09:03.166445179Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T06:54:51.785907267Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-08T06:54:51.56760114Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-08T06:57:30.571629808Z
wizard-google_wizardapps-wizard-google-1 sha256:db89bbcc8e4ff075f33f6debba8918c5ff1ee9c886b73675aafb5b7ec140f6c6 2026-12-08T06:59:48.431746458Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T07:00:11.337260778Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:4585de14b55a0ef1110cf9f0cbabb62524b97165ef0e40c200e26be3b62ef90f 2026-12-08T06:58:16.418700842Z
wizard-ux_wizardapps-wizard-ux-1 sha256:e3db3a0a2496f2b94eff4d421b633a0d3c5216f3452c703bda314a4f3d26e98b 2026-12-08T07:11:39.567924776Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-08T06:57:13.150059375Z
```
</details>
