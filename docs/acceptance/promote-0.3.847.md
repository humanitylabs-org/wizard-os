# Promote 0.3.847 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.847 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.846 → 0.3.847)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#3079 [fix] Recommended fix: the phone orb keeps recording take after take instead of saying Didn't catch that
- wizard-ux#3080 [fix] Recommended fix: phone Chats shows a voice take's notes beside the orb, not at the top
- wizard-ux#3081 [feature] Strong suggestion: send a shared reply to a Messenger person from the share sheet, with a slim Sent bar (switch wizard/share-send, off)
- wizard-ux#3083 [feature] Strong suggestion: the WizardOS folder in Chats gets a stronger violet and a bolder name and bolt
- wizard-ux#3086 [feature] Strong suggestion: phone orb's resting Home hat is smaller and sits 2 px lower
- wizard-ux#3089 [fix] Recommended fix: desktop AI Chats list sits on the phone's black background
- wizard-ux#3090 [fix] Recommended fix: Copy image in the chat image viewer's right-click / long-press menu
- wizard-ux#3091 [feature] Strong suggestion: the share sheet's send-in-place sheet is on for everyone
- wizard-ux#3092 [fix] Recommended fix: AI chats single tap waits out the double-tap window, so double and triple taps never flash the menu
- wizard-ux#3094 [feature] Reply box shows its bottom after Quote or a reply shortcut (#3085)
- wizard-ux#3097 [fix] Recommended fix: reply card item rows stack above the summary again
- wizard-ux#3101 [maintenance] Maintenance: COMPONENTS.md back under its size limit (main's shared-features is red)
- wizard-agent-service#995 [feature] Strong suggestion: private agents write handles, repos, URLs and sources as tappable links
- wizard-agent-service#997 [fix] Recommended fix: the private agent is built on a fresh stock-Runtipi Wizard, and helper errors name their step
- wizard-app-manager#1663 [maintenance] Maintenance: mirror WizardOS 0.3.845 onto latest (release train)
- wizard-app-manager#1664 [maintenance] Maintenance: mirror WizardOS 0.3.846 onto latest (release train)
- wizard-app-manager#1666 [maintenance] Maintenance: mirror WizardOS stable 0.3.846 (release train, feature)
- wizard-app-manager#1667 [fix] Recommended fix: a stock box runs the release's shell and Agent Service images even when the Wizard store lags

## Evidence

## Installed upgrade 0.3.846 → 0.3.847 on a disposable KVM guest

**Result: PASSED** (20261217T113352Z → 20261217T115928Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.0.6 (2026.9.24) · stable · local bfc3c81caa28) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `e6ae0c2230877274…`.

- Install 0.3.846 (public command, agent-run, `WIZARD_STRICT=1`): done in 1085 s; release.json 0.3.846 pinned.
- Upgrade to 0.3.847: done in 321 s; release.json 0.3.847 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `1427c100…`, .env `9b5ab384…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T11:40:50.478283293Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-17T11:40:50.219098927Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T11:44:02.278212381Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T11:43:59.006031206Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T11:43:59.022295329Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T11:44:02.626347446Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T11:43:59.016547521Z
contacts_wizardapps-contacts-1 sha256:cacea6413405af7efdaae645a67f890109dc8a3b5f138162491a2e56e87306a8 2026-12-17T11:45:44.116678888Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T11:39:13.173417712Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-17T11:39:13.004234002Z
messenger_wizardapps-call-auth-1 sha256:db8eef41ff3b3673234ebc31a9f6a489982da023b0686d14461c3fbdaebdfc96 2026-12-17T11:54:16.805287279Z
messenger_wizardapps-call-tunnel-1 sha256:db8eef41ff3b3673234ebc31a9f6a489982da023b0686d14461c3fbdaebdfc96 2026-12-17T11:54:16.800434239Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-17T11:54:32.80216798Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-17T11:54:32.793747251Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-17T11:54:32.864146518Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2026-12-17T11:54:32.800233175Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2026-12-17T11:54:32.904503004Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-17T11:54:32.791348905Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-17T11:54:16.799162696Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-17T11:54:19.338897226Z
messenger_wizardapps-messenger-1 sha256:db8eef41ff3b3673234ebc31a9f6a489982da023b0686d14461c3fbdaebdfc96 2026-12-17T11:54:20.744133348Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-17T11:54:16.837966876Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-17T11:54:32.918005123Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-17T11:54:15.818189815Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-17T11:54:32.785871662Z
messenger_wizardapps-telegram-1 sha256:97fc21dc8e4cc17c223c987baa71d0ec76c12b9f929875aab98722bb08305e25 2026-12-17T11:54:32.913899469Z
messenger_wizardapps-translation-1 sha256:db8eef41ff3b3673234ebc31a9f6a489982da023b0686d14461c3fbdaebdfc96 2026-12-17T11:54:16.770299747Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-17T11:54:32.911115247Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-17T11:54:32.904165296Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T11:41:19.048727694Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-17T11:41:19.331786467Z
runtipi sha256:f0f3d241fc3d534f78cd8f7a6d405b8cedaaf084ecc42251e34c7d7b929a257c 2026-12-17T11:53:38.732005499Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-17T11:35:27.63752661Z
runtipi-queue sha256:43337eefeadfb4e41a3ca19fc469f0bc93db4c318438767eea89c427c1bea657 2026-12-17T11:35:28.007525445Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-17T11:35:43.409035917Z
runtipi-wizard-release-index-1 sha256:f0f3d241fc3d534f78cd8f7a6d405b8cedaaf084ecc42251e34c7d7b929a257c 2026-12-17T11:53:34.041433668Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T11:41:01.01187821Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-17T11:41:00.694190753Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T11:38:57.512447681Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-17T11:38:57.340753075Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:154a3ed9d56209bfb6a7b014b47cb78d55b67d4b708de9db7d06b7f5d74bce0d 2026-12-17T11:56:46.899469996Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T11:45:11.821148377Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-17T11:45:11.819837236Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T11:53:58.12202899Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-17T11:53:57.714308421Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T11:40:30.29098967Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-17T11:40:30.0486879Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-17T11:42:11.048928376Z
wizard-google_wizardapps-wizard-google-1 sha256:05490cabf84f51ea6540b2da50707a6a89c2d40afb5454c0700f4709f1fcc7f2 2026-12-17T11:44:19.741155057Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T11:44:37.820864927Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:1c4692cbc8e610fdb37e52fa24e0d2544e46ed316c1cfe6ff7e0d649e28177a8 2026-12-17T11:42:56.433299105Z
wizard-ux_wizardapps-wizard-ux-1 sha256:1bde5b800f1b32c98cf97f8650f7fb515908e5776959d6a9908b84e178d3f9d4 2026-12-17T11:56:27.115011645Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-17T11:41:52.91211278Z
```
</details>
