# Promote 0.3.846 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.846 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.815 → 0.3.846)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#2915 [feature] Strong suggestion: the Apps column follows the split view, beside the side a click fills (switch, off by default)
- wizard-ux#2916 [fix] Recommended fix: opening other apps on the phone no longer stops Music playing
- wizard-ux#2917 [feature] Strong suggestion: Best for lines in the model menu (switch wizard/model-guidance)
- wizard-ux#2918 [fix] Recommended fix: the setup sheet approves an app's tested cloud model when that is all it waits for
- wizard-ux#2919 [fix] Recommended fix: iPhone TestFlight uploads from CI sign with the App Store profile (Jan's fix on current main)
- wizard-ux#2921 [feature] Strong suggestion: a Feedback step in the first chat's setup, after Messages (off by default)
- wizard-ux#2922 [feature] Strong suggestion: Recently updated apps in Settings for the quiet app updates switch (off by default)
- wizard-ux#2924 [feature] Strong suggestion: a tile with its app's menu shows ▾ and what is on; the ▾ opens it in one tap (off by default)
- wizard-ux#2926 [feature] Strong suggestion: alert cards in Chats get a quieter outline, the Wizard hat and one action row (off by default)
- wizard-ux#2928 [feature] Strong suggestion: Install beside a build handoff is on for everyone
- wizard-ux#2929 [feature] Strong suggestion: chat actions that fit the moment, on for everyone
- wizard-ux#2930 [feature] Strong suggestion: cool glowing tag icons in AI chats are on for everyone (switch removed)
- wizard-ux#2931 [feature] Strong suggestion: Inbox unread count and bold titles on for everyone
- wizard-ux#2932 [feature] Strong suggestion: the desktop Settings gear in the Apps column is on for everyone
- wizard-ux#2933 [feature] Strong suggestion: approved phone navigation on for everyone (switch removed)
- wizard-ux#2934 [maintenance] Maintenance: alert cards in one row, on for everyone
- wizard-ux#2935 [feature] Strong suggestion: reply link card at the top of the chat, preview under it with the menu pointer (off by default)
- wizard-ux#2937 [feature] Strong suggestion: desktop Apps column shows the phone's AI Chats and Messages icons and says Messages (switch, off)
- wizard-ux#2939 [maintenance] Maintenance: phone icons for AI Chats and Messages on desktop, on for everyone
- wizard-ux#2940 [feature] Strong suggestion: the desktop orb keeps one spot below the app, calm at rest, and Chats gets a flat purple mic (switch wizard/desktop-fixed-orb, Phone 0.10.130)
- wizard-ux#2941 [feature] Strong suggestion: the fixed desktop orb and flat Chats mic are on for everyone (switch removed)
- wizard-ux#2942 [maintenance] Maintenance: Reply link card at the top, on for everyone (switch removed)
- wizard-ux#2945 [feature] Strong suggestion: clear restarts — the pill says who is restarting, why and for how long (switch wizard/restart-notice)
- wizard-ux#2947 [fix] Recommended fix: desktop reply card and preview no longer cover chat messages
- wizard-ux#2949 [fix] Recommended fix: the orb's swipe hint sits above the orb, clear of its app icon
- wizard-ux#2951 [fix] Recommended fix: a new chat shows the model it was sent with, never the default
- wizard-ux#2952 [feature] Strong suggestion: answers to your own questions reach Inbox (switch wizard/answers-in-inbox, off)
- wizard-ux#2955 [fix] Recommended fix: Right ⌘ and the orb from the narrow Chats list start a new chat, not a reply into the chat behind it
- wizard-ux#2958 [fix] Recommended fix: desktop Chats with an empty Inbox shows New chat, never a blank right pane
- wizard-ux#2959 [fix] Recommended fix: the WizardOS update pill keeps its clock across reloads and tells the real start and length
- wizard-ux#2960 [feature] Onboarding with no switches: Feedback step and first-time tips on for every new setup
- wizard-ux#2961 [fix] Recommended fix: the desktop AI Chats menu is the phone's slot menu
- wizard-ux#2964 [feature] Strong suggestion: working clock in chats is on for everyone (switch removed)
- wizard-ux#2965 [feature] Strong suggestion: the Wizard switcher always shows at top left, on for everyone
- wizard-ux#2966 [maintenance] Maintenance: no switch left for quiet app updates
- wizard-ux#2967 [fix] Recommended fix: the model menus' Best for lines are on for everyone (switch removed)
- wizard-ux#2968 [maintenance] Maintenance: Settings › Devices, on for everyone (switch removed)
- wizard-ux#2969 [feature] Strong suggestion: restart notice is on for everyone (switch wizard/restart-notice removed)
- wizard-ux#2970 [feature] Switch-default: alerts look like alerts is on for everyone
- wizard-ux#2974 [fix] Recommended fix: the Wizard ID sheet names Airlock's release and request approval
- wizard-ux#2975 [maintenance] Maintenance: remove the dropped Messages tile menu-hint switch and code
- wizard-ux#2976 [fix] Recommended fix: setup checklist step descriptions, numbers and count are readable (4.5:1+)
- wizard-ux#2977 [fix] Recommended fix: setup checklist rows in the first chat open their step when tapped
- wizard-ux#2978 [fix] Recommended fix: every switch states its reason (DECISIONS #119); Sent's running count on for everyone
- wizard-ux#2981 [fix] Recommended fix: Settings › Devices on a Mac offers the Tailscale sign-in instead of promising an update
- wizard-ux#2983 [fix] Recommended fix: chats back from Archive no longer show a 'Back: … wrote' line
- wizard-ux#2984 [feature] Strong suggestion: Settings › Devices shows the onboarding's three phone steps and Not set up until a phone is paired (off by default)
- wizard-ux#2986 [fix] Recommended fix: a fresh Mac's first Opus chat stays on the signed-in Claude route
- wizard-ux#2987 [feature] Onboarding: Feedback step like the others (pinned, no 'Load failed', no sign-in); first-time tips folded into Finish
- wizard-ux#2988 [fix] Recommended fix: try every UI change on phone and desktop windows
- wizard-ux#2990 [fix] Recommended fix: desktop AI chats keep the phone's row colours and Inbox/Sent contrast
- wizard-ux#2995 [fix] Recommended fix: a wrapped alert placeholder puts the model name on its own row
- wizard-ux#2996 [feature] Strong suggestion: Look up explains a whole highlighted sentence or paragraph
- wizard-ux#2997 [feature] Strong suggestion: phone alert cards get 16px of room under the main action
- wizard-ux#2998 [feature] Strong suggestion: triple tap AI chats opens New chat ready to type
- wizard-ux#2999 [feature] Strong suggestion: triple tap AI chats opens New chat, on for everyone
- wizard-ux#3001 [feature] Strong suggestion: phone orb draws Home, AI Chats and Messages at the app glyphs' size
- wizard-ux#3002 [feature] Strong suggestion: Wizard's app tab bar reports a hold on a tab (Messages: hold Unread for Mark all read)
- wizard-ux#3007 [fix] Recommended fix: hidden navigation's handle no longer crosses AI chats' Inbox/Sent bar and +
- wizard-ux#3008 [feature] Home counts Claude accounts, not saved sign-ins
- wizard-ux#3009 [fix] Recommended fix: Messages phone tab bar is centred and its tabs keep their words
- wizard-ux#3010 [feature] Strong suggestion: new chat quick links stay on one row (What needs me? when narrow)
- wizard-ux#3011 [feature] Onboarding: honest Feedback sign-in line; Continue setup only on the pause line
- wizard-ux#3013 [feature] Strong suggestion: confirm pairs show one filled action and a quiet Cancel (Wizard UI kit + shell)
- wizard-ux#3014 [feature] Strong suggestion: WizardOS updates install overnight in your time, and Ask me offers Tonight
- wizard-ux#3016 [fix] Recommended fix: Google Play accepts the Android app again (targets Android 16 / API 36, Phone 0.10.133)
- wizard-ux#3019 [fix] Recommended fix: a long-press drag always keeps the pressed word
- wizard-ux#3020 [feature] Onboarding: past phone line stops pointing 'on the right'; Apps column tips clear of the Mac window buttons
- wizard-ux#3022 [feature] Android 16: call window clear of the system bars; comm-route guard proven on API 36
- wizard-ux#3026 [fix] Recommended fix: a tab hold tells the app where the held pill is (Messages' Mark all read over Unread)
- wizard-ux#3027 [fix] Recommended fix: the phone's Quick Search mic records and runs the spoken search
- wizard-ux#3028 [feature] Strong suggestion: Messages icon gets a short rear tail and a clearer gap
- wizard-ux#3029 [feature] Strong suggestion: updates show Automatic / Ask me / Off in plain words; Ask me asks once a day with Install now, Tonight or Skip (Refs wizard-os#1672)
- wizard-ux#3030 [feature] Onboarding: three steps; buttons under the list; feedback through the agent (Miguel, 16 Dec)
- wizard-ux#3031 [maintenance] Maintenance: Android device tests also run on an Android 16 (API 36) emulator
- wizard-ux#3032 [fix] Recommended fix: the Troubleshooter, a call or the assist orb open no longer let a page-process restart kill the app (Phone 0.10.135)
- wizard-ux#3033 [maintenance] Maintenance: Phone 0.10.136: release the long-press drag fix
- wizard-ux#3035 [feature] Voice note still sending: no stuck clock; count from the send (#3034)
- wizard-ux#3039 [feature] Strong suggestion: desktop reply's link card sits inside the reply, the chat keeps its width (switch wizard/reply-card-inline, off)
- wizard-ux#3041 [fix] Recommended fix: App Store search finds an app published moments ago, without Refresh
- wizard-ux#3042 [feature] Strong suggestion: links open in the installed Wizard app that handles them (off by default)
- wizard-ux#3045 [fix] Recommended fix: the phone switcher always lists the Wizard you came from
- wizard-ux#3048 [feature] Strong suggestion: desktop reply's link card is simply in the reply now, switch removed
- wizard-ux#3049 [feature] Strong suggestion: the desktop orb is a small 44 px button in the bottom-right corner (on for everyone)
- wizard-ux#3050 [feature] Lighter desktop Chats: smaller lighter circles, plum list, violet tabs, purple Draft (switch wizard/desktop-chats-look, off) (Refs #3040)
- wizard-ux#3051 [fix] Recommended fix: the AI Chats badge counts the unread rows Inbox shows
- wizard-ux#3052 [feature] Strong suggestion: whole-window Looks in a sandboxed frame and a Looks grid on Settings › Look (off by default)
- wizard-ux#3053 [feature] Fix: Claude sign-in in Welcome is blank under the browser boundary (a page that moves its own window keeps its services)
- wizard-ux#3054 [feature] Strong suggestion: desktop Chats keeps its lighter look, switch removed
- wizard-ux#3056 [feature] Strong suggestion: a paused phone reply folds into one capsule beside Reply, with Cancel / Resume / Attach on an arc (switch wizard/paused-reply-capsule, off)
- wizard-ux#3057 [feature] Strong suggestion: paused reply capsule stays on for everyone, switch removed
- wizard-ux#3059 [feature] Needs you line names each item and the earlier reply it came from
- wizard-ux#3061 [feature] Private agent: a picked model is sent, never swapped for the agent default
- wizard-ux#3062 [feature] Strong suggestion: Look up shows the source of a searched answer (switch wizard/lookup-research)
- wizard-ux#3064 [feature] Strong suggestion: iPhone push previews are opened on the phone, never readable by Apple
- wizard-ux#3065 [feature] Strong suggestion: Look up research is on for everyone, no switch
- wizard-ux#3068 [feature] Home-screen icons: draw the approved 12% wider hat
- wizard-ux#3069 [feature] Strong suggestion: phone AI Chats Sent badge, orb robot and Home hat sit where the approved mockup has them
- wizard-ux#3070 [feature] Model picker: Sign in rows for signed-out providers, Add a provider or model, no CLI text in sign-in card
- wizard-ux#3071 [feature] Onboarding: Importer step ticks at the walk's end, Done next step glows, skimmable Finish (sprint mode)
- wizard-agent-service#951 [fix] Recommended fix: the fast private model reaches Tinfoil only through the attested Tinfoil app
- wizard-agent-service#954 [maintenance] Maintenance: parity entry for the model menu's Best for lines
- wizard-agent-service#955 [feature] Strong suggestion: chat onboarding accepts a Feedback step
- wizard-agent-service#956 [maintenance] Maintenance: agent parity entry for the reply link card at the top (wizard-ux#2927)
- wizard-agent-service#957 [maintenance] Maintenance: agent parity entry for the fixed desktop orb's composer mic (wizard-ux#2938)
- wizard-agent-service#959 [fix] Recommended fix: the install guard judges only what installs on this box
- wizard-agent-service#960 [feature] Strong suggestion: the box can tell open apps a restart is coming (restart notice)
- wizard-agent-service#961 [feature] Strong suggestion: a restart notice reaches open apps at once
- wizard-agent-service#963 [feature] Strong suggestion: answers to the owner's own questions reach Inbox (switch wizard/answers-in-inbox, off)
- wizard-agent-service#965 [fix] Recommended fix: a failed first chat says why instead of only "didn't finish"
- wizard-agent-service#966 [maintenance] Maintenance: working-clock agent-parity entry reflects switch removal
- wizard-agent-service#967 [maintenance] Maintenance: model-guidance agent-parity entry matches switch-default (#1629)
- wizard-agent-service#968 [fix] Recommended fix: a tap on a skipped step's checklist row reopens it
- wizard-agent-service#970 [fix] Recommended fix: agents use the Claude app's sign-in after the alongside switch
- wizard-agent-service#971 [fix] Recommended fix: old open chats stay in the Chats list, so Inbox and Sent show the same chats
- wizard-agent-service#972 [feature] Strong suggestion: Look up explains a whole highlighted sentence or paragraph
- wizard-agent-service#973 [maintenance] Maintenance: parity inventory entry for the AI chats triple tap
- wizard-agent-service#974 [maintenance] Maintenance: parity entry for the AI chats triple tap, switch removed
- wizard-agent-service#975 [feature] Agent: bug reports and feature requests reach the Feedback app
- wizard-agent-service#976 [feature] Tinfoil agents: accept the DeepSeek V4.1 Flash 1214 snapshot (Refs humanitylabs-org/wizard-tinfoil#54)
- wizard-agent-service#977 [feature] Strong suggestion: the shell's app list carries the links an app opens (opens_links)
- wizard-agent-service#978 [maintenance] Maintenance: agent parity entry for the reply link card inside the reply
- wizard-agent-service#980 [fix] Recommended fix: the private agent is built after Tinfoil Connect on a fresh Wizard, and a failed build is retried
- wizard-agent-service#981 [feature] Strong suggestion: serve the owner's whole-window Looks from Files Look/looks/ with the Look CSP
- wizard-agent-service#982 [maintenance] Maintenance: agent parity entry for the paused reply capsule (wizard-ux#3055)
- wizard-agent-service#984 [fix] Recommended fix: open asks the agent stops listing no longer keep a thread on Needs you under a done reply
- wizard-agent-service#986 [fix] Recommended fix: a model Tinfoil adds later (Kimi) becomes a private agent choice
- wizard-agent-service#989 [fix] Recommended fix: Look up answers on the first tap after idle
- wizard-agent-service#990 [feature] Strong suggestion: Look up names what a term refers to from the wider thread and a quick web search (switch wizard/lookup-research)
- wizard-agent-service#992 [feature] Look up research: find the Search app as real installs register it
- wizard-agent-service#993 [feature] Strong suggestion: Look up research is on for everyone, no switch
- wizard-app-manager#1606 [fix] Recommended fix: wam check fails a direct, unverified Tinfoil call
- wizard-app-manager#1608 [maintenance] Maintenance: mirror WizardOS 0.3.814 onto latest (release train)
- wizard-app-manager#1609 [maintenance] Maintenance: mirror WizardOS 0.3.815 onto latest (release train)
- wizard-app-manager#1612 [fix] Recommended fix: apps get a reachable router address when the router runs on the host network
- wizard-app-manager#1613 [fix] Recommended fix: updating an app with a private image uses the image WAM already pulled
- wizard-app-manager#1614 [maintenance] Maintenance: mirror WizardOS stable 0.3.815 (release train, feature)
- wizard-app-manager#1615 [maintenance] Maintenance: mirror WizardOS 0.3.816 onto latest (release train)
- wizard-app-manager#1616 [maintenance] Maintenance: mirror WizardOS 0.3.817 onto latest (release train)
- wizard-app-manager#1617 [maintenance] Maintenance: mirror WizardOS 0.3.818 onto latest (release train)
- wizard-app-manager#1619 [feature] Strong suggestion: successful app updates stay out of the Notifications inbox (switch wizard/quiet-app-updates)
- wizard-app-manager#1620 [maintenance] Maintenance: mirror WizardOS 0.3.819 onto latest (release train)
- wizard-app-manager#1621 [maintenance] Maintenance: mirror WizardOS 0.3.820 onto latest (release train)
- wizard-app-manager#1622 [maintenance] Maintenance: mirror WizardOS 0.3.821 onto latest (release train)
- wizard-app-manager#1623 [maintenance] Maintenance: mirror WizardOS 0.3.822 onto latest (release train)
- wizard-app-manager#1624 [maintenance] Maintenance: mirror WizardOS 0.3.823 onto latest (release train)
- wizard-app-manager#1625 [maintenance] Maintenance: mirror WizardOS 0.3.824 onto latest (release train)
- wizard-app-manager#1626 [maintenance] Maintenance: mirror WizardOS 0.3.825 onto latest (release train)
- wizard-app-manager#1627 [maintenance] Maintenance: mirror WizardOS 0.3.826 onto latest (release train)
- wizard-app-manager#1628 [maintenance] Maintenance: mirror WizardOS 0.3.827 onto latest (release train)
- wizard-app-manager#1629 [maintenance] Maintenance: mirror WizardOS 0.3.828 onto latest (release train)
- wizard-app-manager#1630 [maintenance] Maintenance: mirror WizardOS 0.3.829 onto latest (release train)
- wizard-app-manager#1631 [maintenance] Maintenance: mirror WizardOS 0.3.830 onto latest (release train)
- wizard-app-manager#1632 [maintenance] Maintenance: mirror WizardOS 0.3.831 onto latest (release train)
- wizard-app-manager#1633 [feature] Strong suggestion: tell open apps before Hermes restarts and before the computer reboots (restart notice)
- wizard-app-manager#1634 [maintenance] Maintenance: mirror WizardOS 0.3.832 onto latest (release train)
- wizard-app-manager#1635 [maintenance] Maintenance: mirror WizardOS 0.3.833 onto latest (release train)
- wizard-app-manager#1636 [maintenance] Maintenance: mirror WizardOS 0.3.834 onto latest (release train)
- wizard-app-manager#1637 [maintenance] Maintenance: mirror WizardOS 0.3.835 onto latest (release train)
- wizard-app-manager#1638 [maintenance] Maintenance: mirror WizardOS 0.3.836 onto latest (release train)
- wizard-app-manager#1639 [maintenance] Maintenance: mirror WizardOS 0.3.837 onto latest (release train)
- wizard-app-manager#1640 [feature] Strong suggestion: updates status says when the running install started
- wizard-app-manager#1641 [maintenance] Maintenance: mirror WizardOS 0.3.838 onto latest (release train)
- wizard-app-manager#1642 [maintenance] Maintenance: mirror WizardOS 0.3.839 onto latest (release train)
- wizard-app-manager#1643 [maintenance] Maintenance: no switch left for quiet app updates
- wizard-app-manager#1644 [fix] Recommended fix: feature switches carry their reason (DECISIONS #119)
- wizard-app-manager#1646 [fix] Recommended fix: agent apps use the Claude app's live sign-in on alongside boxes
- wizard-app-manager#1648 [fix] Recommended fix: apps installed from a private repo get new releases through the hourly app updates
- wizard-app-manager#1649 [maintenance] Maintenance: mirror WizardOS 0.3.840 onto latest (release train)
- wizard-app-manager#1650 [maintenance] Maintenance: mirror WizardOS 0.3.841 onto latest (release train)
- wizard-app-manager#1651 [maintenance] Maintenance: mirror WizardOS 0.3.842 onto latest (release train)
- wizard-app-manager#1652 [feature] A fresh box never offers an update right after install (same commit is not an update)
- wizard-app-manager#1653 [maintenance] Maintenance: mirror WizardOS 0.3.843 onto latest (release train)
- wizard-app-manager#1654 [feature] Strong suggestion: WizardOS updates install overnight in your own time, and Ask me offers Tonight
- wizard-app-manager#1656 [fix] Recommended fix: a Store Update fills settings a new version newly requires
- wizard-app-manager#1657 [fix] Recommended fix: an app update whose source download failed for a moment is tried again, with GitHub's own reason
- wizard-app-manager#1658 [feature] Strong suggestion: updates check every 30 min overnight and wait for 30 quiet minutes; Ask me prompts once a day with Skip; Off mode (Refs wizard-os#1672)
- wizard-app-manager#1659 [feature] wizard-guide 1.6.0: problem reports go through the Feedback app
- wizard-app-manager#1660 [maintenance] Maintenance: mirror WizardOS 0.3.844 onto latest (release train)
- wizard-app-manager#1661 [feature] Strong suggestion: apps.json carries the links an app opens (wizard.md opens_links)
- wizard-app-manager#1662 [fix] Recommended fix: an Agent Service on the host gets its app grant keys too
- wizard-setup#11 [feature] Mac setup: ChatGPT signs in during the install, like Claude
- wizard-setup#13 [fix] Recommended fix: on a Mac, the Tailscale card stays folded after WizardOS takes over setup
- wizard-setup#15 [fix] Recommended fix: Change brain keeps the brain you have, and setup says what it's doing while it connects
- wizard-setup#16 [feature] ChatGPT sign-in starts on the strongest model the plan lists (gpt-6.3-astra)

## Evidence

## Installed upgrade 0.3.815 → 0.3.846 on a disposable KVM guest

**Result: PASSED** (20261217T081912Z → 20261217T084339Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.0.6 (2026.9.24) · stable · local bfc3c81caa28) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `e6ae0c2230877274…`.

- Install 0.3.815 (public command, agent-run, `WIZARD_STRICT=1`): done in 1046 s; release.json 0.3.815 pinned.
- Upgrade to 0.3.846: done in 305 s; release.json 0.3.846 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `1427c100…`, .env `8fdea1fa…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T08:25:05.977959544Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-17T08:25:05.575649218Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T08:28:09.533254517Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T08:28:06.224668492Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T08:28:06.25661139Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T08:28:09.798253098Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-17T08:28:06.253804172Z
contacts_wizardapps-contacts-1 sha256:cacea6413405af7efdaae645a67f890109dc8a3b5f138162491a2e56e87306a8 2026-12-17T08:29:43.196455552Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T08:23:41.094266089Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-17T08:23:40.814810628Z
messenger_wizardapps-call-auth-1 sha256:68b1d37ad07ae95b1c5511a4696eef0eafd191675e39f0bbe640cb0625854026 2026-12-17T08:38:42.617143173Z
messenger_wizardapps-call-tunnel-1 sha256:68b1d37ad07ae95b1c5511a4696eef0eafd191675e39f0bbe640cb0625854026 2026-12-17T08:38:42.657851326Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-17T08:38:57.943753945Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-17T08:38:57.993867747Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-17T08:38:58.006979885Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2026-12-17T08:38:57.931175018Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2026-12-17T08:38:57.974012227Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-17T08:38:57.949249321Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-17T08:38:42.640127898Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-17T08:38:44.132099683Z
messenger_wizardapps-messenger-1 sha256:68b1d37ad07ae95b1c5511a4696eef0eafd191675e39f0bbe640cb0625854026 2026-12-17T08:38:45.41695907Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-17T08:38:42.588916149Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-17T08:38:57.966124488Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-17T08:38:41.797307759Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-17T08:38:57.904005158Z
messenger_wizardapps-telegram-1 sha256:97fc21dc8e4cc17c223c987baa71d0ec76c12b9f929875aab98722bb08305e25 2026-12-17T08:38:57.998258376Z
messenger_wizardapps-translation-1 sha256:68b1d37ad07ae95b1c5511a4696eef0eafd191675e39f0bbe640cb0625854026 2026-12-17T08:38:42.612265848Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-17T08:38:57.97369335Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-17T08:38:57.976180521Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T08:25:26.993669819Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-17T08:25:27.244362077Z
runtipi sha256:f0f3d241fc3d534f78cd8f7a6d405b8cedaaf084ecc42251e34c7d7b929a257c 2026-12-17T08:38:03.641795144Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-17T08:20:25.913268508Z
runtipi-queue sha256:43337eefeadfb4e41a3ca19fc469f0bc93db4c318438767eea89c427c1bea657 2026-12-17T08:20:26.077836953Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-17T08:20:41.309633039Z
runtipi-wizard-release-index-1 sha256:f0f3d241fc3d534f78cd8f7a6d405b8cedaaf084ecc42251e34c7d7b929a257c 2026-12-17T08:37:59.944105973Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T08:25:14.850680638Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-17T08:25:14.669243531Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T08:23:27.411404888Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-17T08:23:27.20187134Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:825516202b3ece1a3df501ff4adfae9e20624926f097a9dc3bd90e99a7605a06 2026-12-17T08:41:02.538411332Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T08:29:17.261826777Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-17T08:29:17.260575875Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T08:38:25.478670013Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-17T08:38:25.027717048Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T08:24:52.816760437Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-17T08:24:52.580040032Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-17T08:26:16.405256598Z
wizard-google_wizardapps-wizard-google-1 sha256:05490cabf84f51ea6540b2da50707a6a89c2d40afb5454c0700f4709f1fcc7f2 2026-12-17T08:28:28.865676739Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-17T08:28:48.118932012Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:1c4692cbc8e610fdb37e52fa24e0d2544e46ed316c1cfe6ff7e0d649e28177a8 2026-12-17T08:27:01.11788841Z
wizard-ux_wizardapps-wizard-ux-1 sha256:e9978e18c44558411b4ea71d64a4a61e45ec99af6f2928805c529be80b087c79 2026-12-17T08:40:47.08695422Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-17T08:25:59.631902951Z
```
</details>
