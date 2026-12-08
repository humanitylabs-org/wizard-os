# Promote 0.3.697 (release train)

## Why

- 0.3.697 carries hotfix wizard-ux#2531, wizard-ux#2555, wizard-ux#2521, wizard-ux#2537: hotfix lane (wizard-os#434), shortened soak with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.666 → 0.3.697)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2507 [feature] Strong suggestion: 48 px tag pictures in Agents, on for everyone (switch removed)
- wizard-ux#2509 [fix] Recommended fix: phone Music pauses when the Bluetooth speaker or headphones go away
- wizard-ux#2511 [feature] Strong suggestion: Welcome step "Bring what your old AI knows" before Say hello (switch wizard/bring-old-ai-onboarding)
- wizard-ux#2513 [fix] Recommended fix: nothing sits under the Mac window buttons (media viewer × clear of them)
- wizard-ux#2516 [fix] Recommended fix: phone bar Agents and Messages use the approved speech-bubble shapes
- wizard-ux#2517 [maintenance] Maintenance: switch wizard/bring-old-ai-onboarding also names Mac setup's step (try-wizard#316)
- wizard-ux#2521 [fix] Recommended fix: phone connect can be brief, one short line per state with the rest under More (Refs humanitylabs-org/try-wizard#327)
- wizard-ux#2525 [feature] Strong suggestion: Agents rows show an outline icon for every tag, never a raw emoji (switch wizard/tag-icon-fallback, off)
- wizard-ux#2526 [fix] Recommended fix: About & updates offers Sign in to Tailscale when the Wizard is signed out
- wizard-ux#2529 [fix] Recommended fix: Save on the Android app saves the photo, never the share sheet
- wizard-ux#2530 [fix] Recommended fix: reply shortcuts end with a blank line, ready to type
- wizard-ux#2531 [fix] Recommended fix: a phone paired during Mac setup opens that one setup, never a second Welcome
- wizard-ux#2532 [fix] Recommended fix: a back swipe moves the whole chat as one page in the phone app
- wizard-ux#2533 [fix] Recommended fix: hosted apps' pop-ups are opaque (shell sends --wz-panel, kit swap under any name, opacity check on app PRs)
- wizard-ux#2534 [fix] Recommended fix: the phone sends finished recordings to the Private agent in the background (Refs humanitylabs-org/wizard-recorder#51)
- wizard-ux#2535 [maintenance] Maintenance: app PRs run the opaque pop-ups check
- wizard-ux#2537 [fix] Recommended fix: Smart inbox learns that builder-filing replies don't need you, whatever their topic
- wizard-ux#2539 [fix] Recommended fix: reply shortcuts always add at the bottom of the reply box, two empty lines above
- wizard-ux#2540 [fix] Recommended fix: the desktop orb never sits on a sealed app's message box (browser boundary on)
- wizard-ux#2541 [feature] Strong suggestion: notifications like a Mac, one top-right stack (iOS banners on phones), behind wizard/mac-style-notifications
- wizard-ux#2542 [maintenance] Maintenance: test the app PR gate's Opaque pop-ups job
- wizard-ux#2543 [fix] Recommended fix: the Messages badge sits as high as the Agents badge on the phone bar
- wizard-ux#2546 [fix] Recommended fix: default reply shortcuts are short phrases saying their own word
- wizard-ux#2547 [feature] Strong suggestion: one app frame, Agents' header and tab bar for every app (switch wizard/app-frame)
- wizard-ux#2549 [fix] Recommended fix: the photo viewer stops at the first and last photo instead of wrapping round
- wizard-ux#2550 [fix] Recommended fix: the slid-out Apps column shows its names, Add an app and Tidy in Safari and the Mac app
- wizard-ux#2552 [fix] Recommended fix: in the Chats + Messenger view each opened app gets its own desk
- wizard-ux#2554 [feature] Remove the no-op switch wizard/hermes-promotion-updates (wizard-app-manager#1185)
- wizard-ux#2555 [fix] Recommended fix: a phone paired after Mac setup opens its one first chat and keeps the private AI offer; never stuck on an unreachable setup page (Refs try-wizard#342)
- wizard-ux#2556 [feature] Strong suggestion: Human Handoff for the host agent is on for everyone, switch removed
- wizard-ux#2557 [feature] Strong suggestion: double-tap Chats for Inbox, on for everyone (switch removed)
- wizard-ux#2558 [feature] Strong suggestion: Agents rows' outline icons for every tag are on for everyone
- wizard-ux#2559 [fix] Recommended fix: Messenger set to Badge keeps its notifications out of Chats (never "N alerts from Oscar")
- wizard-agent-service#870 [fix] Recommended fix: an owner's attached picture no longer shows "[file: … unavailable]" under it
- wizard-agent-service#872 [fix] Recommended fix: scheduled runs start while another agent is down, and keep the real reason when they fail
- wizard-agent-service#873 [maintenance] Maintenance: parity matrix names wizard-ux#2515's outline icons for every tag
- wizard-agent-service#875 [maintenance] Maintenance: parity entry for the whole-chat back swipe in the phone app
- wizard-agent-service#876 [fix] Recommended fix: Claude Fable replies no longer show Needs retry
- wizard-agent-service#877 [fix] Recommended fix: the vote list says which reply each vote was on (Refs humanitylabs-org/wizard-ux#2524)
- wizard-app-manager#1381 [maintenance] Maintenance: mirror WizardOS 0.3.659 onto latest (release train)
- wizard-app-manager#1382 [maintenance] Maintenance: mirror WizardOS 0.3.660 onto latest (release train)
- wizard-app-manager#1383 [maintenance] Maintenance: mirror WizardOS 0.3.661 onto latest (release train)
- wizard-app-manager#1384 [maintenance] Maintenance: mirror WizardOS 0.3.662 onto latest (release train)
- wizard-app-manager#1385 [maintenance] Maintenance: mirror WizardOS 0.3.663 onto latest (release train)
- wizard-app-manager#1386 [maintenance] Maintenance: mirror WizardOS 0.3.664 onto latest (release train)
- wizard-app-manager#1387 [maintenance] Maintenance: mirror WizardOS 0.3.665 onto latest (release train)
- wizard-app-manager#1388 [maintenance] Maintenance: mirror WizardOS 0.3.666 onto latest (release train)
- wizard-app-manager#1389 [maintenance] Maintenance: mirror WizardOS 0.3.667 onto latest (release train)
- wizard-app-manager#1390 [maintenance] Maintenance: mirror WizardOS 0.3.668 onto latest (release train)
- wizard-app-manager#1391 [maintenance] Maintenance: mirror WizardOS 0.3.669 onto latest (release train)
- wizard-app-manager#1393 [fix] Recommended fix: Settings changes work after a Tailscale sign-in that comes after setup (Store routes follow the tailnet)
- wizard-app-manager#1394 [maintenance] Maintenance: mirror WizardOS 0.3.670 onto latest (release train)
- wizard-app-manager#1395 [maintenance] Maintenance: mirror WizardOS stable 0.3.656 (release train, feature)
- wizard-app-manager#1396 [maintenance] Maintenance: mirror WizardOS 0.3.671 onto latest (release train)
- wizard-app-manager#1397 [maintenance] Maintenance: mirror WizardOS 0.3.672 onto latest (release train)
- wizard-app-manager#1398 [maintenance] Maintenance: mirror WizardOS 0.3.673 onto latest (release train)
- wizard-app-manager#1399 [maintenance] Maintenance: mirror WizardOS 0.3.674 onto latest (release train)
- wizard-app-manager#1400 [maintenance] Maintenance: mirror WizardOS 0.3.675 onto latest (release train)
- wizard-app-manager#1401 [maintenance] Maintenance: mirror WizardOS 0.3.676 onto latest (release train)
- wizard-app-manager#1402 [maintenance] Maintenance: mirror WizardOS 0.3.677 onto latest (release train)
- wizard-app-manager#1403 [feature] Strong suggestion: move an existing box to stock Runtipi and back (WIZARD_STOCK_RUNTIPI)
- wizard-app-manager#1405 [maintenance] Maintenance: mirror WizardOS 0.3.678 onto latest (release train)
- wizard-app-manager#1406 [maintenance] Maintenance: mirror WizardOS 0.3.679 onto latest (release train)
- wizard-app-manager#1407 [fix] Recommended fix: removing an app keeps its volumes/ data too, so a reinstall finds it
- wizard-app-manager#1408 [feature] Strong suggestion: a half-done move to or from stock Runtipi is undone or rerun cleanly
- wizard-app-manager#1409 [maintenance] Maintenance: mirror WizardOS 0.3.680 onto latest (release train)
- wizard-app-manager#1410 [maintenance] Maintenance: mirror WizardOS 0.3.681 onto latest (release train)
- wizard-app-manager#1411 [maintenance] Maintenance: mirror WizardOS 0.3.682 onto latest (release train)
- wizard-app-manager#1412 [maintenance] Maintenance: mirror WizardOS 0.3.683 onto latest (release train)
- wizard-app-manager#1413 [maintenance] Maintenance: mirror WizardOS 0.3.684 onto latest (release train)
- wizard-app-manager#1414 [maintenance] Maintenance: mirror WizardOS 0.3.685 onto latest (release train)
- wizard-app-manager#1415 [maintenance] Maintenance: mirror WizardOS 0.3.686 onto latest (release train)
- wizard-app-manager#1416 [maintenance] Maintenance: mirror WizardOS 0.3.687 onto latest (release train)
- wizard-app-manager#1417 [maintenance] Maintenance: mirror WizardOS 0.3.688 onto latest (release train)
- wizard-app-manager#1419 [fix] Recommended fix: app updates wait out Runtipi's other busy 409 instead of alerting 'Could not update'
- wizard-app-manager#1420 [maintenance] Maintenance: mirror WizardOS 0.3.689 onto latest (release train)
- wizard-app-manager#1421 [maintenance] Maintenance: mirror WizardOS 0.3.690 onto latest (release train)
- wizard-app-manager#1422 [maintenance] Maintenance: mirror WizardOS 0.3.691 onto latest (release train)
- wizard-app-manager#1423 [maintenance] Maintenance: mirror WizardOS 0.3.692 onto latest (release train)
- wizard-app-manager#1424 [maintenance] Maintenance: mirror WizardOS stable 0.3.666 (release train, feature)
- wizard-app-manager#1425 [feature] Strong suggestion: Human Handoff is on for every host-agent box, switch removed
- wizard-app-manager#1426 [maintenance] Maintenance: mirror WizardOS 0.3.693 onto latest (release train)
- wizard-app-manager#1427 [maintenance] Maintenance: mirror WizardOS 0.3.694 onto latest (release train)
- wizard-app-manager#1428 [fix] Recommended fix: WizardOS updates finish a relink an earlier update left half-done, and a failed link says why
- wizard-app-manager#1429 [maintenance] Maintenance: mirror WizardOS 0.3.695 onto latest (release train)
- wizard-app-manager#1430 [maintenance] Maintenance: mirror WizardOS 0.3.696 onto latest (release train)

## Evidence

## Installed upgrade 0.3.666 → 0.3.697 on a disposable KVM guest

**Result: PASSED** (20261208T042517Z → 20261208T045217Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.6 (2026.9.24) · stable · local a6d60eda2aa6) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `80ad16b56fe56111…`.

- Install 0.3.666 (public command, agent-run, `WIZARD_STRICT=1`): done in 1089 s; release.json 0.3.666 pinned.
- Upgrade to 0.3.697: done in 321 s; release.json 0.3.697 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `eb4ca77b…`, .env `45d4752c…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T04:31:42.72824344Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-08T04:31:42.542074291Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T04:34:50.837930027Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T04:34:50.829216129Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T04:34:50.819160329Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T04:34:50.839336811Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-08T04:34:50.83656543Z
contacts_wizardapps-contacts-1 sha256:c5ba3deef00c7758561a0f03c26f44f10589263d40e732b8748e0d1f38f6dd89 2026-12-08T04:36:30.535111464Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T04:30:12.537507874Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-08T04:30:12.364321794Z
messenger_wizardapps-call-auth-1 sha256:907b85a06eb4e9e293a83627afbf1da01d789a3c4d9ca7b3e5ac1955d2b3dcb8 2026-12-08T04:45:33.445261143Z
messenger_wizardapps-call-tunnel-1 sha256:907b85a06eb4e9e293a83627afbf1da01d789a3c4d9ca7b3e5ac1955d2b3dcb8 2026-12-08T04:45:33.469691075Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-08T04:45:49.298147533Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-08T04:45:49.368273295Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-08T04:45:49.36497148Z
messenger_wizardapps-instagram-1 sha256:cfba25bf06e97412c5ea60e3c237b6e07b17a8681d2d1c2f7c97db2608fa664d 2026-12-08T04:45:49.198175175Z
messenger_wizardapps-line-1 sha256:1a4adecbf5a23147505a75f404941784174b2ae69aa560731f5ef5afcdc9666a 2026-12-08T04:45:49.305527756Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-08T04:45:49.281341931Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-08T04:45:33.458261699Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-08T04:45:35.023360216Z
messenger_wizardapps-messenger-1 sha256:907b85a06eb4e9e293a83627afbf1da01d789a3c4d9ca7b3e5ac1955d2b3dcb8 2026-12-08T04:45:36.202554314Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-08T04:45:33.457754925Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-08T04:45:49.260613162Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-08T04:45:32.538896646Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-08T04:45:49.248804111Z
messenger_wizardapps-telegram-1 sha256:4eac98c972a3dd306380a9b6ba9e94e7f317a2814948c788afb3128bbcba6bca 2026-12-08T04:45:49.392521178Z
messenger_wizardapps-translation-1 sha256:907b85a06eb4e9e293a83627afbf1da01d789a3c4d9ca7b3e5ac1955d2b3dcb8 2026-12-08T04:45:33.470622435Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-08T04:45:49.180456408Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-08T04:45:49.205693096Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T04:32:08.123248854Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-08T04:32:08.342727706Z
runtipi sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-08T04:44:54.567360545Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-08T04:26:42.628265477Z
runtipi-queue sha256:c71e1fed771e837b535e8dc6f54f09b6048190b71e85003d02afc07e6542f0df 2026-12-08T04:26:42.796054316Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-08T04:26:57.994337456Z
runtipi-wizard-release-index-1 sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-08T04:44:50.887451891Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T04:31:52.909970629Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-08T04:31:52.734357161Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T04:29:55.322883764Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-08T04:29:55.147566328Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:53d2b33c4d3cb91a39dfaf708a3843af79fdbf358b0cf1edb24e782cf63ea305 2026-12-08T04:48:05.056417732Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T04:36:03.926144097Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-08T04:36:03.909500872Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T04:45:14.34723603Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-08T04:45:13.893130621Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T04:31:25.942640572Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-08T04:31:25.721862047Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-08T04:33:02.842869879Z
wizard-google_wizardapps-wizard-google-1 sha256:db89bbcc8e4ff075f33f6debba8918c5ff1ee9c886b73675aafb5b7ec140f6c6 2026-12-08T04:35:09.107006052Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-08T04:35:30.105368064Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:4585de14b55a0ef1110cf9f0cbabb62524b97165ef0e40c200e26be3b62ef90f 2026-12-08T04:33:45.639705762Z
wizard-ux_wizardapps-wizard-ux-1 sha256:0f64fc2aa59742db8484ef3c93ea883ed28550382f5dccebd81f3220555b3284 2026-12-08T04:47:48.705473049Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-08T04:32:44.666702412Z
```
</details>
