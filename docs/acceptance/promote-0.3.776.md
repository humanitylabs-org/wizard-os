# Promote 0.3.776 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.776 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.766 → 0.3.776)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2779 [feature] Strong suggestion: the Android app ships to Google Play internal testing from CI (Play build without the self-updater)
- wizard-ux#2782 [maintenance] Maintenance: the iPhone app compiles in CI and uploads to TestFlight from main
- wizard-ux#2798 [fix] Recommended fix: phone bar slot fallback name says Messages
- wizard-ux#2800 [feature] Strong suggestion: optional Working section at the bottom of Inbox (off by default)
- wizard-ux#2802 [fix] Recommended fix: a voice note still sends when the phone locks right after Send (Phone 0.10.125)
- wizard-ux#2803 [fix] Recommended fix: the open chat stays in Inbox while the agent works
- wizard-ux#2805 [feature] Wizard update ready: no false banner on owner boxes (ship ux-version.txt; fallback keeps first-check files)
- wizard-ux#2811 [feature] Chat Copy keeps the Markdown source (text/markdown + HTML marker)
- wizard-ux#2812 [fix] Recommended fix: an agent-built app preview opens once it answers, and Open never shows its raw error page
- wizard-ux#2813 [maintenance] Maintenance: keep COMPONENTS.md under its 14800-byte cap (main's Responsive feature contracts is red)
- wizard-ux#2815 [feature] Phone: no window bar over an open AI chat, only its own header
- wizard-ux#2817 [fix] Recommended fix: Send to inbox can be undone, and Chats search finds a chat in the background
- wizard-ux#2819 [fix] Recommended fix: Smart inbox: a thread you reply to from Inbox moves to Sent at once
- wizard-ux#2820 [fix] Recommended fix: the onboarding's phone pane reaches Phone Setup again (QR, link and Sign in back; Tailscale ready ticks step 1)
- wizard-ux#2821 [feature] Strong suggestion: Sent's running count, a calm long-task note (Settings switch), three once-only first-time tips after the onboarding
- wizard-agent-service#921 [maintenance] Maintenance: parity entry for Working chats at the bottom of Inbox
- wizard-agent-service#923 [fix] Recommended fix: an archived chat leaves Sent and shows in Archived without Hermes' state.db
- wizard-agent-service#925 [feature] Agent parity: chat Copy keeps the Markdown source
- wizard-agent-service#926 [fix] Recommended fix: Telegram/Slack replies from WizardOS reach Hermes on a multiplexed gateway
- wizard-agent-service#927 [maintenance] Maintenance: agent parity entry for the agent-built app preview fix
- wizard-agent-service#929 [fix] Recommended fix: the agent finds chats sent to the inbox instead of saying they are gone
- wizard-agent-service#930 [fix] Recommended fix: Send to inbox and Open refresh the Chats list before they answer
- wizard-agent-service#932 [fix] Recommended fix: catch me up lists only chat sources, not every cron session

## Evidence

## Installed upgrade 0.3.766 → 0.3.776 on a disposable KVM guest

**Result: PASSED** (20261211T124641Z → 20261211T131407Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.0.2 (2026.9.24) · stable · local 750c82d8c6ea) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `e6ae0c2230877274…`.

- Install 0.3.766 (public command, agent-run, `WIZARD_STRICT=1`): done in 1133 s; release.json 0.3.766 pinned.
- Upgrade to 0.3.776: done in 368 s; release.json 0.3.776 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `f876377c…`, .env `509dbb59…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-11T12:52:56.822403256Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-11T12:52:56.559074788Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-11T12:56:05.71433745Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-11T12:56:05.726552356Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-11T12:56:05.730361738Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-11T12:56:05.707344125Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-11T12:56:05.730362544Z
contacts_wizardapps-contacts-1 sha256:f78d4aeebc7903c6a445e7480e2d765dc0f67e6d235564e66f1f556172e60612 2026-12-11T12:57:58.761911611Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-11T12:51:25.316570395Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-11T12:51:25.100894851Z
messenger_wizardapps-call-auth-1 sha256:9b1186bc7f27508861c978cfb0795fe2bfa85156294e62dc636125d082e6b1ea 2026-12-11T13:08:01.3585011Z
messenger_wizardapps-call-tunnel-1 sha256:9b1186bc7f27508861c978cfb0795fe2bfa85156294e62dc636125d082e6b1ea 2026-12-11T13:08:01.367409318Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-11T13:08:21.035895266Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-11T13:08:21.080415112Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-11T13:08:21.105693189Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2026-12-11T13:08:21.032769766Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2026-12-11T13:08:21.133076591Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-11T13:08:21.122628567Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-11T13:08:01.349416298Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-11T13:08:04.252503389Z
messenger_wizardapps-messenger-1 sha256:9b1186bc7f27508861c978cfb0795fe2bfa85156294e62dc636125d082e6b1ea 2026-12-11T13:08:06.053617089Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-11T13:08:01.375869309Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-11T13:08:21.079361357Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-11T13:08:00.446503235Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-11T13:08:21.111477345Z
messenger_wizardapps-telegram-1 sha256:97fc21dc8e4cc17c223c987baa71d0ec76c12b9f929875aab98722bb08305e25 2026-12-11T13:08:21.09121805Z
messenger_wizardapps-translation-1 sha256:9b1186bc7f27508861c978cfb0795fe2bfa85156294e62dc636125d082e6b1ea 2026-12-11T13:08:01.360457069Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-11T13:08:21.166542264Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-11T13:08:21.062761974Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-11T12:53:22.773994098Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-11T12:53:23.06621848Z
runtipi sha256:f2d6da26f0bfa88d0cbd7a23c6dbe60a8fb5826bb0e3a421e0174b2a3ec41772 2026-12-11T13:07:16.030900717Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-11T12:48:02.584873519Z
runtipi-queue sha256:c92b338bd0ca80a8a8af2544fbeeeea09cf250bfc7c572b1d4e50b71c5b2c285 2026-12-11T12:48:02.785204811Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-11T12:48:18.013189542Z
runtipi-wizard-release-index-1 sha256:f2d6da26f0bfa88d0cbd7a23c6dbe60a8fb5826bb0e3a421e0174b2a3ec41772 2026-12-11T13:07:12.055343783Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-11T12:53:08.555390329Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-11T12:53:08.346515723Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-11T12:51:12.628474645Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-11T12:51:12.433237131Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:b531711df0496247a31492e875c04791e70380559f40d1053a759a26a006ab28 2026-12-11T13:10:54.516520269Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-11T12:57:28.393033532Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-11T12:57:28.40360759Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-11T13:07:39.110426795Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-11T13:07:38.647836971Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-11T12:52:41.111521347Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-11T12:52:40.855281935Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-11T12:54:16.824857139Z
wizard-google_wizardapps-wizard-google-1 sha256:db89bbcc8e4ff075f33f6debba8918c5ff1ee9c886b73675aafb5b7ec140f6c6 2026-12-11T12:56:26.119462201Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-11T12:56:53.018523884Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:ac4584fa6ec37903d9878968e47306a031752f8492cdcbc2db1bd0b4c15978ad 2026-12-11T12:55:07.891187876Z
wizard-ux_wizardapps-wizard-ux-1 sha256:7af9957b6fd707589b7c7a4540c25e497ab969a90c72abe8a3695bec487b735b 2026-12-11T13:10:37.492086394Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-11T12:53:58.143919515Z
```
</details>
