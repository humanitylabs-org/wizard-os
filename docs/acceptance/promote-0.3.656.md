# Promote 0.3.656 (release train)

## Why

- 0.3.656 carries hotfix wizard-app-manager#1372: hotfix lane (wizard-os#434), shortened soak with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.634 → 0.3.656)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2474 [feature] Strong suggestion: wide desktop with Chats left, Apps right and two centre panels (switch wizard/two-sidebars, off)
- wizard-ux#2475 [fix] Recommended fix: a home-screen app that never loads shows loading with Reload instead of a frozen old picture (Phone 0.10.110)
- wizard-ux#2477 [fix] Recommended fix: the orb inside an app shows the recording bar with Cancel and Pause (Refs wizard-podcasts#42)
- wizard-ux#2478 [fix] Recommended fix: the in-app orb stays bottom-right in an open Messenger chat
- wizard-ux#2480 [fix] Recommended fix: a reply arriving in the open thread stops at its first line
- wizard-ux#2481 [fix] Recommended fix: an open Working chat re-reads only its last pages, with a whole read every minute
- wizard-ux#2485 [fix] Recommended fix: a chat with an active follow-up watcher stays Working
- wizard-ux#2486 [feature] Strong suggestion: AI chats on the phone as two tabs, Inbox and Sent, one list per chat (switch wizard/inbox-sent-tabs, off)
- wizard-ux#2487 [feature] Strong suggestion: filled phone bar (Home, Agents, Messages, Apps), 10 px taller, behind a switch
- wizard-ux#2488 [feature] Strong suggestion: an app may draw its own header on the phone (titlebar.set({own: true}))
- wizard-ux#2489 [feature] Strong suggestion: filled phone bar is on for everyone, switch removed
- wizard-ux#2490 [feature] Strong suggestion: Inbox and Sent tabs on for everyone (switch removed)
- wizard-agent-service#848 [fix] Recommended fix: a Working chat is no longer rebuilt on every read while other chats' turns run (idle CPU, round 6)
- wizard-agent-service#849 [maintenance] Maintenance: parity entry for the two-sidebars chats bar (Inbox · Tags · Working · Sent)
- wizard-agent-service#850 [fix] Recommended fix: a Working chat's re-read no longer fetches the whole page from Hermes while nothing in it changed (idle CPU, round 7)
- wizard-agent-service#851 [fix] Recommended fix: the Chats list no longer re-reads every run of a scheduled chat after any queue write (idle CPU, round 8)
- wizard-agent-service#852 [fix] Recommended fix: Chats list first posts reuse each queued send's parsed words instead of re-parsing every saved request on each build (idle CPU, round 9)
- wizard-agent-service#853 [fix] Recommended fix: a Schedules read re-projects only the jobs that changed, not every job after any write (idle CPU, round 10)
- wizard-agent-service#854 [fix] Recommended fix: a box names its quiet CPU use (5%+ windows log hot frames, last 15 kept in list-cache) (idle CPU, round 11)
- wizard-agent-service#855 [fix] Recommended fix: Chats list and run polls stop re-reading what has not changed (idle CPU, round 12)
- wizard-agent-service#856 [fix] Recommended fix: the speed meter profiles one minute in ten instead of every minute, and history rebuilds stop re-scanning reply text (idle CPU, round 13)
- wizard-agent-service#857 [fix] Recommended fix: the pages of an open long chat share one walk of its rows in state.db (idle CPU, round 14)
- wizard-agent-service#858 [maintenance] Maintenance: parity entry for a reply stopping at its first line
- wizard-agent-service#859 [maintenance] Maintenance: the parity contract names the shell's tail re-read of an open chat (idle CPU, round 15)
- wizard-agent-service#860 [fix] Recommended fix: a routed agent's open chat is read again from memory while it is unchanged (idle CPU, round 16)
- wizard-agent-service#861 [fix] Recommended fix: a private agent's open chat stays read from memory when a file it named is old or gone (idle CPU, round 17)
- wizard-agent-service#862 [fix] Recommended fix: a chat read without view=wizard is answered from memory while it is unchanged (idle CPU, round 20)
- wizard-agent-service#863 [fix] Recommended fix: a finished run re-ranks the attention list once, not on every read of it; speed windows split CPU by thread (idle CPU, round 21)
- wizard-agent-service#864 [maintenance] Maintenance: parity entry for a chat with an active follow-up staying Working
- wizard-app-manager#1348 [maintenance] Maintenance: mirror WizardOS 0.3.632 onto latest (release train)
- wizard-app-manager#1349 [maintenance] Maintenance: mirror WizardOS 0.3.633 onto latest (release train)
- wizard-app-manager#1350 [fix] Recommended fix: WizardOS updates restart Hermes only when something it loads changed
- wizard-app-manager#1351 [maintenance] Maintenance: mirror WizardOS 0.3.634 onto latest (release train)
- wizard-app-manager#1352 [maintenance] Maintenance: mirror WizardOS stable 0.3.596 (release train, feature)
- wizard-app-manager#1353 [maintenance] Maintenance: mirror WizardOS 0.3.635 onto latest (release train)
- wizard-app-manager#1354 [maintenance] Maintenance: mirror WizardOS 0.3.636 onto latest (release train)
- wizard-app-manager#1355 [maintenance] Maintenance: mirror WizardOS 0.3.637 onto latest (release train)
- wizard-app-manager#1357 [maintenance] Maintenance: mirror WizardOS 0.3.639 onto latest (release train)
- wizard-app-manager#1358 [maintenance] Maintenance: mirror WizardOS 0.3.640 onto latest (release train)
- wizard-app-manager#1359 [maintenance] Maintenance: mirror WizardOS 0.3.641 onto latest (release train)
- wizard-app-manager#1360 [maintenance] Maintenance: mirror WizardOS 0.3.642 onto latest (release train)
- wizard-app-manager#1361 [maintenance] Maintenance: mirror WizardOS stable 0.3.615 (release train, feature)
- wizard-app-manager#1362 [maintenance] Maintenance: mirror WizardOS 0.3.643 onto latest (release train)
- wizard-app-manager#1363 [maintenance] Maintenance: mirror WizardOS 0.3.644 onto latest (release train)
- wizard-app-manager#1364 [maintenance] Maintenance: mirror WizardOS 0.3.645 onto latest (release train)
- wizard-app-manager#1365 [maintenance] Maintenance: mirror WizardOS 0.3.646 onto latest (release train)
- wizard-app-manager#1366 [maintenance] Maintenance: mirror WizardOS 0.3.647 onto latest (release train)
- wizard-app-manager#1367 [maintenance] Maintenance: mirror WizardOS 0.3.648 onto latest (release train)
- wizard-app-manager#1368 [maintenance] Maintenance: mirror WizardOS 0.3.649 onto latest (release train)
- wizard-app-manager#1369 [maintenance] Maintenance: mirror WizardOS 0.3.650 onto latest (release train)
- wizard-app-manager#1370 [maintenance] Maintenance: mirror WizardOS stable 0.3.634 (release train, feature)
- wizard-app-manager#1371 [maintenance] Maintenance: mirror WizardOS 0.3.651 onto latest (release train)
- wizard-app-manager#1372 [fix] Recommended fix: the Mac window reaches the Store and Updates as the owner before a Tailscale sign-in

## Evidence

## Installed upgrade 0.3.634 → 0.3.656 on a disposable KVM guest

**Result: PASSED** (20261207T082805Z → 20261207T084105Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.6 (2026.9.24) · stable · local a6d60eda2aa6) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `80ad16b56fe56111…`.

- Install 0.3.634 (public command, agent-run, `WIZARD_STRICT=1`): done in 443 s; release.json 0.3.634 pinned.
- Upgrade to 0.3.656: done in 123 s; release.json 0.3.656 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `a5296b1f…`, .env `139d7e11…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-07T08:33:24.851743798Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-07T08:33:24.726940553Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-07T08:32:10.068737511Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-07T08:32:09.953509476Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-07T08:33:47.197705918Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-07T08:33:47.367349943Z
runtipi sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-07T08:36:55.685916583Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-07T08:29:09.226527701Z
runtipi-queue sha256:c71e1fed771e837b535e8dc6f54f09b6048190b71e85003d02afc07e6542f0df 2026-12-07T08:29:09.355601957Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-07T08:29:24.502079501Z
runtipi-wizard-release-index-1 sha256:54b56526c5e6d7e52e1d94d48855eb0cf8764bcc2a053bc89e6fa6cf75f160d7 2026-12-07T08:36:52.302398104Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-07T08:33:33.546243218Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-07T08:33:33.412767732Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-07T08:31:57.000518Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-07T08:31:56.883568726Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:694d6e26ec877cc223ac06765e2618bdd1ac4efe4d339e5c3e758a4cb1e40cbe 2026-12-07T08:38:05.956992706Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-07T08:37:06.144390096Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-07T08:37:05.952896902Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-07T08:33:10.626628775Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-07T08:33:10.489435646Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-07T08:34:23.564605027Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:4585de14b55a0ef1110cf9f0cbabb62524b97165ef0e40c200e26be3b62ef90f 2026-12-07T08:34:59.80703148Z
wizard-ux_wizardapps-wizard-ux-1 sha256:a03a55bdbfb08d088d904686ce4d4436c6d4727d372019e247794d37955e5671 2026-12-07T08:37:56.099830719Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-07T08:34:09.810467905Z
```
</details>
