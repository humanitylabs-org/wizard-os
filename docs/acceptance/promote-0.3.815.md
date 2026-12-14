# Promote 0.3.815 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.815 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.776 → 0.3.815)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2828 [maintenance] Maintenance: remove the dropped Chats/Messenger matched-pair switch and code
- wizard-ux#2829 [feature] Dev pipeline: withdrawn switches leave Try new features at once
- wizard-ux#2830 [fix] Recommended fix: onboarding's Meet chat never shows in Sent while setup is unfinished
- wizard-ux#2831 [maintenance] Maintenance: remove the dropped TG style Chats sizing switch and its code
- wizard-ux#2833 [fix] Recommended fix: Music stations keep playing after the first song on the phone apps (Phone 0.10.126)
- wizard-ux#2836 [feature] Phone bar: smaller icons and names, as before the big icons (switch wizard/phone-bar-compact, off)
- wizard-ux#2837 [feature] Strong suggestion: AI chats rows draw muted-neon WizardOS outline icons (switch, off by default)
- wizard-ux#2839 [fix] Recommended fix: Claude slots run on the subscription, the native extra-usage route says so
- wizard-ux#2841 [fix] Recommended fix: the long-task Done toast and phone banner are opaque, and every stylesheet's pop-ups are checked
- wizard-ux#2842 [feature] Strong suggestion: phone bar tile sizing on for everyone (switch removed)
- wizard-ux#2843 [feature] Strong suggestion: muted-neon WizardOS outline icons in AI chats are on for everyone
- wizard-ux#2844 [fix] Recommended fix: an app's tab bar fades into its page colour on the phone, no lighter band above the phone bar
- wizard-ux#2846 [fix] Recommended fix: chat onboarding steps lead with their benefit, plus one line on what they do
- wizard-ux#2847 [fix] Recommended fix: a Mac Dock icon keeps its app in its own window instead of handing it to the main Wizard
- wizard-ux#2848 [fix] Recommended fix: a PDF opens as its pages in the viewer on phones (Refs humanitylabs-org/wizard-messenger#768)
- wizard-ux#2850 [fix] Recommended fix: long-pressing a link opens the link menu and selects nothing
- wizard-ux#2851 [fix] Recommended fix: a long voice take follows its transcription job instead of timing out at 195 s
- wizard-ux#2853 [feature] Strong suggestion: AI chats tags show their own symbol in cool glowing tints (switch, off by default)
- wizard-ux#2856 [feature] Strong suggestion: Messages tile opens the app's own filters (switch, off by default)
- wizard-ux#2857 [fix] Recommended fix: opening a third app on the phone no longer stops a running Recorder meeting
- wizard-ux#2859 [fix] Recommended fix: a chat switch card finds a switch that shipped after the page loaded
- wizard-ux#2861 [feature] Strong suggestion: Messages tile menu shows networks as one row of icons you can toggle; tile menu on for everyone
- wizard-ux#2864 [fix] Recommended fix: the Android app's thread scroll bar no longer runs over the composer and dock (Phone 0.10.127)
- wizard-ux#2865 [fix] Recommended fix: Wizard Social's installed id has its house sigil in the shell
- wizard-ux#2868 [feature] Strong suggestion: apps get Wizard's own Allow sheet for an account app's permission
- wizard-ux#2869 [feature] Strong suggestion: Resources looks like the AI chats folder menu (switch, off by default)
- wizard-ux#2870 [feature] Strong suggestion: the long-task note says which chat is done and opens it on tap (off by default)
- wizard-ux#2871 [feature] Strong suggestion: alerts look like alerts in Inbox, pushes and alert-born chats (switch wizard/alert-labels, Phone 0.10.128)
- wizard-ux#2872 [feature] Strong suggestion: long-task done note is on for everyone
- wizard-ux#2875 [fix] Recommended fix: Sent's running count sits centred in its badge
- wizard-ux#2876 [feature] Strong suggestion: Messages tile networks wrap onto rows as small marks with no white discs, readable on every skin (Refs humanitylabs-org/wizard-ux#2874)
- wizard-ux#2877 [feature] Strong suggestion: Resources' folder-menu look is on for everyone
- wizard-ux#2880 [fix] Recommended fix: a safety-filter refusal says so in the thread and offers another model first
- wizard-ux#2881 [fix] Recommended fix: phone apps menu Recent lists every recent app, newest right above the thumb
- wizard-ux#2884 [feature] Strong suggestion: phone store button and native version guard on Jan's lanes
- wizard-ux#2885 [fix] Recommended fix: Sent's running count and the first-time tips each behind their own off-by-default switch
- wizard-ux#2886 [feature] Strong suggestion: Settings › Devices lists paired phones with last seen, Unpair and Pair another phone (off by default)
- wizard-ux#2887 [feature] Strong suggestion: one busy state for buttons that start work in the app kit
- wizard-ux#2888 [fix] Recommended fix: Sent badge centring tests turn on the count's new switch
- wizard-ux#2889 [fix] Recommended fix: Android releases publish as Latest again (one release line, re-lands #2591)
- wizard-ux#2890 [fix] Recommended fix: talking to the orb no longer leaves a gap in a phone meeting; stops say where they came from
- wizard-ux#2891 [fix] Recommended fix: an app link can open a page inside the app, so Social's Switch on YouTube lands on Google's step
- wizard-ux#2894 [feature] Strong suggestion: a counting working clock and a clear may-be-stuck warning in chats (off by default)
- wizard-ux#2896 [feature] Strong suggestion: Inbox number and AI Chats badge count unread chats, bold means unread (switch wizard/unread-inbox-count)
- wizard-ux#2899 [feature] Strong suggestion: a Settings gear beneath Add an app in the desktop Apps column (off by default)
- wizard-ux#2900 [fix] Recommended fix: phone Settings › Notifications rows stack so app names stay readable
- wizard-ux#2902 [feature] Approved phone navigation: robot AI Chats, double Messages, white selected place, soft orb aura (off by default)
- wizard-ux#2903 [fix] Recommended fix: a shell switch that sends personal data to a cloud never starts on by itself (DECISIONS #118)
- wizard-ux#2905 [fix] Recommended fix: a Sent row shows the working mark whenever its chat says Working
- wizard-ux#2907 [fix] Recommended fix: four cloud switches for the Agent Service's Tinfoil reads, off until the owner turns them on (DECISIONS #118)
- wizard-ux#2908 [fix] Recommended fix: an agent-built app's preview opens in the split view beside its chat
- wizard-ux#2909 [feature] Strong suggestion: apps can hold a live voice call (WizardApp.voice.call), off by default
- wizard-ux#2911 [fix] Recommended fix: switching chats on the AI apps desktop slides only the messages; the message bar stays put
- wizard-ux#2912 [maintenance] Maintenance: undo the Tinfoil cloud switches (#2907): DECISIONS #118 was amended, attested Tinfoil is private
- wizard-agent-service#933 [maintenance] Maintenance: parity entry for muted-neon outline icons in AI chats rows
- wizard-agent-service#934 [fix] Recommended fix: Claude out of extra usage names a quota, not a generic failure
- wizard-agent-service#936 [fix] Recommended fix: long voice takes run as a job a retry joins, not one request cut at 180 s
- wizard-agent-service#937 [maintenance] Maintenance: parity entry for cool glowing tag icons in AI chats rows
- wizard-agent-service#939 [fix] Recommended fix: a snoozed chat wakes on the agent's visible reply, not on a silent machine turn
- wizard-agent-service#941 [maintenance] Maintenance: agent parity entry for alerts look like alerts (wizard-ux#2867)
- wizard-agent-service#943 [fix] Recommended fix: a provider safety-filter refusal is named and points at another model
- wizard-agent-service#944 [feature] Strong suggestion: wizard-os plugin realtime voice call route for ChatGPT (POST /realtime/chatgpt/calls)
- wizard-agent-service#945 [feature] Strong suggestion: Phone Setup tells the shell when each phone was last seen
- wizard-agent-service#946 [maintenance] Maintenance: agent parity entry for the working clock in chats
- wizard-agent-service#947 [maintenance] Maintenance: agent parity entry for Inbox counts unread chats (wizard-ux#2895)
- wizard-agent-service#948 [fix] Recommended fix: new agents get the Hermes v0.23.6-wizard2 engine (lock copy; Claude subscription plugin 0.3.0)
- wizard-agent-service#950 [fix] Recommended fix: result reader, alert triage, auto tags and the typed guess send nothing to Tinfoil until the owner turns their cloud switch on (DECISIONS #118)
- wizard-agent-service#952 [fix] Recommended fix: the service's model provider hosts are declared as owner-routed (DECISIONS 118)
- wizard-agent-service#953 [maintenance] Maintenance: undo the Tinfoil cloud switches (#950): DECISIONS #118 was amended, attested Tinfoil is private
- wizard-app-manager#1542 [maintenance] Maintenance: mirror WizardOS 0.3.762 onto latest (release train)
- wizard-app-manager#1543 [maintenance] Maintenance: mirror WizardOS 0.3.763 onto latest (release train)
- wizard-app-manager#1544 [maintenance] Maintenance: mirror WizardOS stable 0.3.763 (release train, feature)
- wizard-app-manager#1545 [maintenance] Maintenance: mirror WizardOS 0.3.764 onto latest (release train)
- wizard-app-manager#1546 [maintenance] Maintenance: mirror WizardOS 0.3.765 onto latest (release train)
- wizard-app-manager#1547 [maintenance] Maintenance: mirror WizardOS 0.3.766 onto latest (release train)
- wizard-app-manager#1548 [maintenance] Maintenance: mirror WizardOS stable 0.3.766 (release train, feature)
- wizard-app-manager#1549 [maintenance] Maintenance: mirror WizardOS 0.3.767 onto latest (release train)
- wizard-app-manager#1550 [maintenance] Maintenance: mirror WizardOS 0.3.768 onto latest (release train)
- wizard-app-manager#1551 [maintenance] Maintenance: mirror WizardOS 0.3.769 onto latest (release train)
- wizard-app-manager#1552 [maintenance] Maintenance: mirror WizardOS 0.3.770 onto latest (release train)
- wizard-app-manager#1553 [maintenance] Maintenance: mirror WizardOS 0.3.771 onto latest (release train)
- wizard-app-manager#1554 [maintenance] Maintenance: mirror WizardOS 0.3.772 onto latest (release train)
- wizard-app-manager#1555 [maintenance] Maintenance: mirror WizardOS 0.3.773 onto latest (release train)
- wizard-app-manager#1556 [maintenance] Maintenance: mirror WizardOS 0.3.774 onto latest (release train)
- wizard-app-manager#1557 [maintenance] Maintenance: mirror WizardOS 0.3.775 onto latest (release train)
- wizard-app-manager#1558 [maintenance] Maintenance: mirror WizardOS 0.3.776 onto latest (release train)
- wizard-app-manager#1559 [maintenance] Maintenance: mirror WizardOS stable 0.3.776 (release train, feature)
- wizard-app-manager#1560 [feature] Dev pipeline: withdrawn feature switches leave Try new features at once
- wizard-app-manager#1561 [maintenance] Maintenance: mirror WizardOS 0.3.777 onto latest (release train)
- wizard-app-manager#1562 [maintenance] Maintenance: mirror WizardOS 0.3.778 onto latest (release train)
- wizard-app-manager#1563 [maintenance] Maintenance: mirror WizardOS 0.3.779 onto latest (release train)
- wizard-app-manager#1564 [maintenance] Maintenance: mirror WizardOS 0.3.780 onto latest (release train)
- wizard-app-manager#1565 [maintenance] Maintenance: mirror WizardOS 0.3.781 onto latest (release train)
- wizard-app-manager#1566 [maintenance] Maintenance: mirror WizardOS 0.3.782 onto latest (release train)
- wizard-app-manager#1568 [fix] Recommended fix: a hung docker client never keeps an app stopped for its backup
- wizard-app-manager#1569 [maintenance] Maintenance: mirror WizardOS 0.3.783 onto latest (release train)
- wizard-app-manager#1570 [maintenance] Maintenance: mirror WizardOS 0.3.784 onto latest (release train)
- wizard-app-manager#1571 [maintenance] Maintenance: mirror WizardOS 0.3.785 onto latest (release train)
- wizard-app-manager#1572 [maintenance] Maintenance: mirror WizardOS 0.3.786 onto latest (release train)
- wizard-app-manager#1573 [maintenance] Maintenance: mirror WizardOS 0.3.787 onto latest (release train)
- wizard-app-manager#1574 [maintenance] Maintenance: mirror WizardOS 0.3.788 onto latest (release train)
- wizard-app-manager#1575 [maintenance] Maintenance: mirror WizardOS 0.3.789 onto latest (release train)
- wizard-app-manager#1576 [maintenance] Maintenance: mirror WizardOS 0.3.790 onto latest (release train)
- wizard-app-manager#1577 [maintenance] Maintenance: mirror WizardOS 0.3.791 onto latest (release train)
- wizard-app-manager#1578 [maintenance] Maintenance: mirror WizardOS 0.3.792 onto latest (release train)
- wizard-app-manager#1579 [maintenance] Maintenance: mirror WizardOS 0.3.793 onto latest (release train)
- wizard-app-manager#1580 [maintenance] Maintenance: mirror WizardOS 0.3.794 onto latest (release train)
- wizard-app-manager#1581 [maintenance] Maintenance: mirror WizardOS 0.3.795 onto latest (release train)
- wizard-app-manager#1583 [fix] Recommended fix: wam hand-overrides and wam doctor list every hand-written app override
- wizard-app-manager#1585 [maintenance] Maintenance: mirror WizardOS 0.3.796 onto latest (release train)
- wizard-app-manager#1586 [fix] Recommended fix: private and other installs never leave an app's trusted hosts empty; image pulls try every GitHub login
- wizard-app-manager#1587 [maintenance] Maintenance: mirror WizardOS 0.3.797 onto latest (release train)
- wizard-app-manager#1588 [maintenance] Maintenance: mirror WizardOS 0.3.798 onto latest (release train)
- wizard-app-manager#1589 [maintenance] Maintenance: mirror WizardOS 0.3.799 onto latest (release train)
- wizard-app-manager#1590 [maintenance] Maintenance: mirror WizardOS 0.3.800 onto latest (release train)
- wizard-app-manager#1591 [maintenance] Maintenance: mirror WizardOS 0.3.801 onto latest (release train)
- wizard-app-manager#1592 [maintenance] Maintenance: mirror WizardOS 0.3.802 onto latest (release train)
- wizard-app-manager#1593 [maintenance] Maintenance: mirror WizardOS 0.3.803 onto latest (release train)
- wizard-app-manager#1594 [maintenance] Maintenance: mirror WizardOS 0.3.804 onto latest (release train)
- wizard-app-manager#1595 [maintenance] Maintenance: mirror WizardOS 0.3.805 onto latest (release train)
- wizard-app-manager#1596 [maintenance] Maintenance: mirror WizardOS 0.3.806 onto latest (release train)
- wizard-app-manager#1597 [maintenance] Maintenance: mirror WizardOS 0.3.807 onto latest (release train)
- wizard-app-manager#1598 [maintenance] Maintenance: mirror WizardOS 0.3.808 onto latest (release train)
- wizard-app-manager#1599 [maintenance] Maintenance: mirror WizardOS 0.3.809 onto latest (release train)
- wizard-app-manager#1600 [fix] Recommended fix: wam check fails a cloud switch on by default; doctor switches off one the owner never turned on (DECISIONS #118)
- wizard-app-manager#1601 [maintenance] Maintenance: mirror WizardOS 0.3.810 onto latest (release train)
- wizard-app-manager#1602 [maintenance] Maintenance: mirror WizardOS 0.3.811 onto latest (release train)
- wizard-app-manager#1603 [fix] Recommended fix: Hermes lock moves to v0.23.6-wizard2 (Claude subscription plugin 0.3.0, Hermes unchanged)
- wizard-app-manager#1604 [maintenance] Maintenance: mirror WizardOS 0.3.812 onto latest (release train)
- wizard-app-manager#1605 [fix] Recommended fix: wam check fails an undeclared direct call to a model provider's API (DECISIONS #118)
- wizard-app-manager#1607 [maintenance] Maintenance: mirror WizardOS 0.3.813 onto latest (release train)
- wizard-troubleshooter#76 [fix] Recommended fix: the reply check names the provider that refused it
- default app agent: hermes-agent e66a6afc 0.23.6-wizard1 -> hermes-agent d347a81b 0.23.6-wizard2

## Evidence

## Installed upgrade 0.3.776 → 0.3.815 on a disposable KVM guest

**Result: PASSED** (20261214T111550Z → 20261214T114458Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.0.3 (2026.9.24) · stable · local 0d1146454c1f) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `e6ae0c2230877274…`.

- Install 0.3.776 (public command, agent-run, `WIZARD_STRICT=1`): done in 1209 s; release.json 0.3.776 pinned.
- Upgrade to 0.3.815: done in 398 s; release.json 0.3.815 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `d28d3df8…`, .env `461804b3…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-14T11:22:16.88931453Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-14T11:22:16.648335022Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-14T11:25:32.707621573Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-14T11:25:30.064133836Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-14T11:25:30.085339258Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-14T11:25:30.051706558Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-14T11:25:30.131256841Z
contacts_wizardapps-contacts-1 sha256:bc21b0346f531d55bcf3759f1f03df668fa0f0ba6bb1f5fa50f395f9dd680ea7 2026-12-14T11:27:24.845164685Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-14T11:20:38.577374167Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-14T11:20:38.374104031Z
messenger_wizardapps-call-auth-1 sha256:4e3d75a1b4da1ccbcdcfc538067d189dc54520a80199197c35328379b529ee05 2026-12-14T11:38:28.135002131Z
messenger_wizardapps-call-tunnel-1 sha256:4e3d75a1b4da1ccbcdcfc538067d189dc54520a80199197c35328379b529ee05 2026-12-14T11:38:28.146865479Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-14T11:38:49.24741586Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-14T11:38:49.254465813Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-14T11:38:49.205987556Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2026-12-14T11:38:49.092630716Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2026-12-14T11:38:49.222255993Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-14T11:38:49.096518919Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-14T11:38:28.211609341Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-14T11:38:30.486336404Z
messenger_wizardapps-messenger-1 sha256:4e3d75a1b4da1ccbcdcfc538067d189dc54520a80199197c35328379b529ee05 2026-12-14T11:38:32.130467521Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-14T11:38:28.221194105Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-14T11:38:49.254151057Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-14T11:38:27.203708227Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-14T11:38:49.198207042Z
messenger_wizardapps-telegram-1 sha256:97fc21dc8e4cc17c223c987baa71d0ec76c12b9f929875aab98722bb08305e25 2026-12-14T11:38:49.243266671Z
messenger_wizardapps-translation-1 sha256:4e3d75a1b4da1ccbcdcfc538067d189dc54520a80199197c35328379b529ee05 2026-12-14T11:38:28.16555371Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-14T11:38:49.226706563Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-14T11:38:49.202883003Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-14T11:22:43.218529767Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-14T11:22:43.532710342Z
runtipi sha256:a09ba2e343b9f4397ad90e3c39691fedf67ad5a7f0112204d8f8500a6ad9e0d7 2026-12-14T11:37:42.458665268Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-14T11:17:12.976350903Z
runtipi-queue sha256:b88d9adc356e6b754d0e22610752aec36b9f79f472ed3bdc6b99fc7e898dca1b 2026-12-14T11:17:13.180197375Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-14T11:17:28.409469219Z
runtipi-wizard-release-index-1 sha256:a09ba2e343b9f4397ad90e3c39691fedf67ad5a7f0112204d8f8500a6ad9e0d7 2026-12-14T11:37:38.0094435Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-14T11:22:27.624193715Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-14T11:22:27.408121714Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-14T11:20:26.239967247Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-14T11:20:26.033827386Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:3f3ec586061b9304cdf6a132841b48003d3785f36cd4cc8a7c6bd3ff6b960bec 2026-12-14T11:41:37.084527005Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-14T11:26:56.31877175Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-14T11:26:56.297514775Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-14T11:38:04.749574709Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-14T11:38:04.180527513Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-14T11:21:58.673591382Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-14T11:21:58.440597975Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-14T11:23:39.930320589Z
wizard-google_wizardapps-wizard-google-1 sha256:fc4193ab18cec0433613579811012d704c4bfd3d6828d4d6c05d84b1c30109fd 2026-12-14T11:25:53.715194096Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-14T11:26:18.216053927Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:ac4584fa6ec37903d9878968e47306a031752f8492cdcbc2db1bd0b4c15978ad 2026-12-14T11:40:56.584088128Z
wizard-ux_wizardapps-wizard-ux-1 sha256:5770374232e8b918709e3f14da2a66f475ada1d31f063b7dd17133753b38dfce 2026-12-14T11:41:20.82159893Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-14T11:23:19.366971957Z
```
</details>
