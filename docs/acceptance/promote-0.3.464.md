# Promote 0.3.464 (release train)

## Why

- 0.3.464 carries hotfix wizard-ux#1999, wizard-ux#1979, wizard-ux#1985, wizard-ux#1999, wizard-ux#1944, wizard-ux#2005, wizard-ux#1885, wizard-agent-service#671, wizard-ux#1884, wizard-ux#1910, wizard-ux#1975, wizard-ux#1985, wizard-ux#1843, wizard-ux#1972, wizard-ux#1841, wizard-ux#1884, wizard-ux#1910, wizard-ux#1969, wizard-ux#1971, wizard-ux#1970, wizard-ux#1975, wizard-ux#1985, wizard-agent-service#646, wizard-ux#1839, wizard-ux#1821, wizard-app-manager#1044, wizard-app-manager#1048, wizard-app-manager#1044, wizard-ux#1821, wizard-app-manager#1048, wizard-app-manager#1045, wizard-agent-service#642, wizard-agent-service#640, wizard-ux#1835, wizard-ux#1841, wizard-ux#1843, wizard-ux#1884, wizard-ux#1969, wizard-ux#1826, wizard-ux#1823, wizard-ux#1841, wizard-ux#1970, wizard-agent-service#635, wizard-ux#1815, wizard-ux#1841, wizard-ux#1812, wizard-ux#1999, wizard-ux#1822, wizard-ux#1892, wizard-agent-service#648, wizard-ux#1834, wizard-agent-service#698, wizard-ux#1967, wizard-ux#1831, wizard-ux#1841, wizard-ux#1970, wizard-ux#1971, wizard-ux#1969, wizard-agent-service#641, wizard-ux#1819, wizard-ux#1831, wizard-ux#1860, wizard-agent-service#672, wizard-agent-service#673: hotfix lane (wizard-os#434), shortened soak with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.436 → 0.3.464)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#1606 [feature] Strong suggestion: a new channel gets a fitting emoji from its name (switch wizard/channel-auto-emoji)
- wizard-ux#1623 [feature] Strong suggestion: phone tester builds are prereleases; the release train makes one public after a 72h soak (WOS_RELEASE_LANES, off)
- wizard-ux#1633 [feature] Strong suggestion: only Maps may use location, after the owner's own prompt (switch wizard/app-location, off)
- wizard-ux#1642 [feature] Strong suggestion: icons on the Android attach menu (switch wizard/attach-menu-icons)
- wizard-ux#1809 [feature] Strong suggestion: list the switch wizard/capture-inbox (your agent files what you drop in Files Inbox)
- wizard-ux#1812 [fix] Recommended fix: desktop AI apps Chats pane shows the Inbox · Tags · Sent tabs (switch wizard/chats-inbox)
- wizard-ux#1815 [fix] Recommended fix: a reply that needs nothing stays out of Inbox, and replies show in Sent
- wizard-ux#1819 [feature] Strong suggestion: Chats Inbox · Tags · Sent and the agent inbox are on for everyone (switches wizard/chats-inbox and wizard/agent-inbox removed)
- wizard-ux#1820 [feature] Strong suggestion: Search in Settings is on for everyone (switch wizard/settings-search removed)
- wizard-ux#1821 [fix] Recommended fix: with the browser boundary on, Files opens in its own tab instead of a blank window
- wizard-ux#1822 [feature] Strong suggestion: new Wizards start with Claude or ChatGPT, private AI offered after (switch wizard/standard-first-setup removed)
- wizard-ux#1823 [feature] Strong suggestion: Inbox keeps every thread until archived, no Ready / Recent split (switch wizard/inbox-until-archived, off)
- wizard-ux#1824 [feature] Strong suggestion: Continue saved background results is on for everyone (switch wizard/background-continue removed)
- wizard-ux#1825 [feature] Strong suggestion: hourly app updates are on for everyone (switch wizard/app-updates-hourly removed)
- wizard-ux#1826 [fix] Recommended fix: the first message after signing in inside the Welcome gets a reply on desktop
- wizard-ux#1827 [feature] Strong suggestion: Sign in to GitHub in Apps is on for everyone (switch wizard/github-signin removed)
- wizard-ux#1831 [feature] Strong suggestion: Chats Inbox holds only what needs you, as Signal-style rows that stay until archived (switch wizard/inbox-rows, off)
- wizard-ux#1832 [fix] Recommended fix: with the browser boundary on, TG style shows the chats again (its window stays same-origin, first-party listing only)
- wizard-ux#1833 [feature] Strong suggestion: app screens open without Tailscale for everyone (switch wizard/local-app-routes removed)
- wizard-ux#1834 [feature] Strong suggestion: Chats Tags: a chat carries several tags, Tags… adds or removes them, Archived is a tag view (switch wizard/chat-tags, off)
- wizard-ux#1835 [feature] Strong suggestion: Sent rows use the new Inbox rows, corrections move to the row's actions (switch wizard/sent-rows, off)
- wizard-ux#1839 [fix] Recommended fix: the Troubleshooter opens by itself only after a minute of real outage, not during a deploy
- wizard-ux#1841 [fix] Recommended fix: every thread is in Inbox or in Sent, never both (quiet replies stay in Sent, running sends in Sent › Working)
- wizard-ux#1842 [feature] Strong suggestion: the phone's side button can open Messenger's Agent chat for a note (switch, off)
- wizard-ux#1843 [feature] Strong suggestion: Chats title bar names the tab (Inbox with its count), Inbox's section row goes, sort in the filter menu (switch wizard/chats-title-bar, off)
- wizard-ux#1844 [feature] Strong suggestion: replies to Telegram and Slack chats are on for everyone (switch wizard/messaging-chat-replies removed)
- wizard-ux#1845 [feature] Strong suggestion: Apps wake your agent is on for everyone (switch wizard/app-wake removed)
- wizard-ux#1846 [feature] Strong suggestion: phone bar with a bigger orb, one badge on the ring, no orbit dots or sparkles, taller on iPhone (switch wizard/phone-nav, off)
- wizard-ux#1847 [fix] Recommended fix: the desktop model picker stays inside a narrow chat window
- wizard-ux#1848 [fix] Recommended fix: a thread mapped to a removed or wrong agent opens on its real agent again
- wizard-ux#1849 [feature] Strong suggestion: links open the app's own Android window for everyone (switch wizard/app-windows removed, phone 0.10.65)
- wizard-ux#1851 [feature] Strong suggestion: Camera and Attach on the side-button orb are on for everyone (switch wizard/assist-attach removed)
- wizard-ux#1852 [feature] Strong suggestion: Runtipi 4.12 sign-in key is on for everyone (switch wizard/runtipi-cli-key removed)
- wizard-ux#1853 [feature] Strong suggestion: installs show in the Apps column for everyone (switch wizard/install-in-sidebar removed)
- wizard-ux#1854 [feature] Strong suggestion: agents use what the box already does for everyone (switch wizard/capability-registry removed)
- wizard-ux#1855 [feature] Strong suggestion: the desktop-style phone Chats list is on for everyone (switch wizard/desktop-chats removed)
- wizard-ux#1856 [maintenance] Maintenance: the dropped App panel on the left is removed (switch wizard/app-panel-left and its code)
- wizard-ux#1857 [fix] Recommended fix: an old failed send shows Retry once Claude/ChatGPT is signed in again, and resends on its own
- wizard-ux#1858 [maintenance] Maintenance: remove the dropped capture inbox switch (wizard/capture-inbox)
- wizard-ux#1859 [feature] Strong suggestion: Needs you says why and Dismiss clears it for everyone (switch wizard/needs-you-reason removed)
- wizard-ux#1860 [feature] Strong suggestion: AI apps sidebar shows the Running view from the sweep card's Running link (switch wizard/ai-apps-running, off)
- wizard-ux#1861 [feature] Strong suggestion: Follow main is on for everyone (switch wizard/follow-main removed)
- wizard-ux#1862 [feature] Strong suggestion: a new channel with no emoji gets one picked by the fast model (switch wizard/channel-model-emoji)
- wizard-ux#1863 [feature] Strong suggestion: Add an app's search also finds apps in the App Store (off by default)
- wizard-ux#1864 [feature] Strong suggestion: app notifications reach a locked phone within seconds, pushed by your own Wizard (switch wizard/phone-push, off)
- wizard-ux#1866 [feature] Strong suggestion: list box switch wizard/phone-tester-builds (phone tester builds, off)
- wizard-ux#1867 [feature] Strong suggestion: Wizard for Mac's own updates in Settings › About & updates (off by default)
- wizard-ux#1868 [feature] Strong suggestion: Agents toggle for running code without asking, and approval cards that show Expired (switch wizard/agent-approvals, off)
- wizard-ux#1869 [feature] Strong suggestion: agent chat replies reach the phone as Chats notifications through the per-app path (switch wizard/phone-chat-replies, off)
- wizard-ux#1870 [feature] Strong suggestion: Share's People row shows Messenger's people in a window that never opened it (switch wizard/share-people-box)
- wizard-ux#1871 [feature] Strong suggestion: Settings shows a critical Wizard for Mac release as an important update (Refs humanitylabs-org/try-wizard#128)
- wizard-ux#1873 [maintenance] Maintenance: drop QA output folders committed by accident to the repo root and ignore them
- wizard-ux#1874 [feature] Strong suggestion: iPhone gets the phone's own media player for Music and Podcasts (switch wizard/lock-screen-player, off)
- wizard-ux#1876 [feature] Strong suggestion: Connected accounts shows and sets agent access under the browser boundary (switch wizard/boundary-agent-access, off)
- wizard-ux#1877 [feature] Strong suggestion: list box switch wizard/install-agent-builds (install apps your agent builds, off)
- wizard-ux#1878 [feature] Strong suggestion: Messenger icon count in a One UI-style corner badge with the exact number (switch wizard/phone-badge-look, off)
- wizard-ux#1879 [feature] Strong suggestion: bottom app bar layout on a desktop window of any width (switch wizard/desktop-bottom-bar)
- wizard-ux#1881 [feature] Strong suggestion: app links can open as a pop-up over the current screen (WizLinks.popup)
- wizard-ux#1884 [feature] Strong suggestion: Chats Sent lists threads, the same rows as Inbox, never in both (switch wizard/sent-threads, off)
- wizard-ux#1885 [fix] Recommended fix: every return to a thread lands on the message you were reading (Daily and every thread)
- wizard-ux#1886 [feature] Strong suggestion: list the box switch wizard/private-mode (private mode switch-over, off)
- wizard-ux#1888 [feature] Strong suggestion: Home › Resources shows the box's own backup health, with Include it for a left-out main agent (switch wizard/backup-health)
- wizard-ux#1890 [feature] Strong suggestion: the phone app opens in recovery mode after a frozen or unfinished start (switch wizard/phone-recovery-mode, off, Phone 0.10.71)
- wizard-ux#1891 [feature] Strong suggestion: list the private routing switch (wizard/private-routing, off)
- wizard-ux#1892 [feature] Strong suggestion: Settings › Privacy: Private mode row, Privacy check, switch-over sheet and Why it matters
- wizard-ux#1893 [feature] Strong suggestion: install sheet recommends private AI for apps that hold personal data (switch wizard/private-ai-nudge, off)
- wizard-ux#1894 [feature] Strong suggestion: list the result reader switch (wizard/result-reader, off)
- wizard-ux#1895 [feature] Strong suggestion: the orb opens the chosen agent's own thread with a where-it-went chip and one-tap move (switch wizard/private-routing, off)
- wizard-ux#1896 [fix] Recommended fix: a reply that stopped partway shows as stopped, not as an answer
- wizard-ux#1897 [fix] Recommended fix: the same message sent again after an unfinished reply shows as "Sent again", not a second copy
- wizard-ux#1898 [fix] Recommended fix: a chat link to /?open=<app> opens that app, not Wizard inside a '127.0.0.1' window
- wizard-ux#1899 [feature] Strong suggestion: Settings › Look is one list of looks: colours, own skins and New skin (switch wizard/skins-look-only)
- wizard-ux#1900 [feature] Strong suggestion: feature counts are shared only after the owner says Share to a clear prompt (switch wizard/feature-counts-ask, off)
- wizard-ux#1901 [maintenance] Maintenance: interface manual back under its 30000-byte budget
- wizard-ux#1903 [feature] Strong suggestion: Open / Send to inbox also move the private default agent's threads (box switch wizard/private-routing)
- wizard-ux#1904 [feature] Strong suggestion: home-screen apps open on their last screen, without Connecting, from files kept on the phone (switch wizard/pin-instant-open, off, Phone 0.10.72)
- wizard-ux#1905 [maintenance] Maintenance: the pinned-app emulator test sends the shell release before the app frame, as the shell does
- wizard-ux#1906 [feature] Strong suggestion: home-screen apps never open on a blank window, and Can't reach only when the box doesn't answer (switch wizard/pin-instant-open, Phone 0.10.73)
- wizard-ux#1907 [feature] Strong suggestion: Setup gets an optional Get set up list of accounts to connect (switch wizard/get-set-up, off)
- wizard-ux#1908 [fix] Recommended fix: every installed app can open its own Chats thread over its window
- wizard-ux#1909 [fix] Recommended fix: opening the Android app no longer switches phone notifications off and on again
- wizard-ux#1910 [feature] Strong suggestion: Smart inbox, Inbox holds only what blocks you and everything else finishes in Sent (switch wizard/smart-inbox, off)
- wizard-ux#1911 [fix] Recommended fix: a steered photo shows Wizard's copy in its own bubble, never a dead local preview
- wizard-ux#1912 [feature] Strong suggestion: list box switch wizard/shorter-app-updates (one-stop app updates, off)
- wizard-ux#1913 [feature] Strong suggestion: a first chat's reply can offer tap-to-pick answers (switch wizard/first-chat-goals, off)
- wizard-ux#1914 [feature] Strong suggestion: pin threads to the top of the Inbox, above today's Daily (switch wizard/inbox-pin-top, off)
- wizard-ux#1915 [maintenance] Maintenance: agent manual back under 30000 bytes
- wizard-ux#1916 [feature] Strong suggestion: install sheet's private AI card for every app that declares personal data, naming what it reads
- wizard-ux#1917 [feature] Strong suggestion: tap-to-answer buttons inside agent replies (switch wizard/reply-buttons)
- wizard-ux#1918 [maintenance] Maintenance: Smart inbox switch names its box half (wizard-agent-service#667)
- wizard-ux#1919 [feature] Strong suggestion: list the catch me up switch (wizard/catch-me-up, off)
- wizard-ux#1920 [fix] Recommended fix: Archive and Snooze on a linked thread go back to the thread with the link
- wizard-ux#1921 [feature] Strong suggestion: typed tasks can go quiet too, once Wizard's guess has proved right (switch wizard/smart-inbox, off)
- wizard-ux#1922 [feature] Tap the app in front for its first view is on for everyone (switch wizard/app-tap-home removed)
- wizard-ux#1923 [feature] Strong suggestion: undated chat titles for everyone (switch wizard/plain-chat-titles removed)
- wizard-ux#1924 [maintenance] Maintenance: Swipe away downloads on for everyone (remove wizard/download-swipe)
- wizard-ux#1925 [feature] Strong suggestion: your agent always has the Wizard interface manual (switch wizard/interface-manual removed)
- wizard-ux#1926 [feature] Strong suggestion: calm Agent Service restarts are on for everyone (switch wizard/graceful-restart removed)
- wizard-ux#1930 [fix] Recommended fix: archiving a background task's thread takes its Inbox row with it
- wizard-ux#1931 [feature] Strong suggestion: Smart inbox, information you asked for or set up lands in Inbox (wizard/smart-inbox)
- wizard-ux#1932 [fix] Recommended fix: Inbox row preview is plain text, not the agent's Markdown
- wizard-ux#1933 [feature] Strong suggestion: phone bar of four sections around the orb (Home, Chats, Messenger, Apps) instead of unlimited desks (switch wizard/phone-sections, off)
- wizard-ux#1934 [feature] Strong suggestion: the write guard is on for everyone (switch wizard/write-guard removed)
- wizard-ux#1935 [maintenance] Maintenance: COMPONENTS.md back under its size cap
- wizard-ux#1936 [feature] AI apps desktop sidebar follows Default Chats for everyone (switch wizard/sidebar-chats-view removed)
- wizard-ux#1937 [feature] Action cards in chat are on for everyone (switch wizard/action-cards removed)
- wizard-ux#1938 [feature] Strong suggestion: Swap sides is on for everyone (switch wizard/swap-sides removed)
- wizard-ux#1939 [feature] App switches in chat are on for everyone (switch wizard/chat-app-switches removed)
- wizard-ux#1940 [feature] Strong suggestion: phone notifications per app are on for everyone (switch wizard/phone-app-notifications removed, Phone 0.10.74)
- wizard-ux#1943 [fix] Recommended fix: a reporter rewrite replaces the reply it rewrites, its buttons drawn once
- wizard-ux#1944 [feature] Strong suggestion: Inbox alerts look like thread rows, marked only by a small bell (switch wizard/plain-alert-rows, off)
- wizard-ux#1945 [feature] AI apps desktop: one Full screen / Half screen group, only with two windows; Half again re-centres
- wizard-ux#1947 [maintenance] Maintenance: remove the dropped Android chat-notification clearing (switch wizard/clear-chat-notifications removed, Phone 0.10.75)
- wizard-ux#1951 [fix] Recommended fix: phone links an installed app owns (YouTube…) open in that app, not the browser panel
- wizard-ux#1952 [fix] Recommended fix: the phone bar's four tiles are evenly spaced around the orb
- wizard-ux#1953 [feature] Strong suggestion: the phone bar with the bigger orb is on for everyone (switch wizard/phone-nav removed)
- wizard-ux#1954 [fix] Recommended fix: no number on the orb while the four-section phone bar is on
- wizard-ux#1956 [feature] Strong suggestion: the phone bar's four sections are on for everyone (switch wizard/phone-sections removed)
- wizard-ux#1967 [feature] Strong suggestion: Tags on for everyone (switch wizard/chat-tags removed)
- wizard-ux#1968 [feature] Strong suggestion: catch me up is on for everyone (switch wizard/catch-me-up removed)
- wizard-ux#1969 [feature] Strong suggestion: Sent rows are on for everyone (switch wizard/sent-rows removed)
- wizard-ux#1970 [feature] Strong suggestion: Chats Inbox until archived is on for everyone, Working on top (switch wizard/inbox-until-archived removed)
- wizard-ux#1971 [feature] Strong suggestion: Chats Inbox rows are on for everyone (switch wizard/inbox-rows removed)
- wizard-ux#1972 [feature] Strong suggestion: Chats title bar names the tab for everyone (switch wizard/chats-title-bar removed)
- wizard-ux#1974 [feature] Strong suggestion: phone Apps tile opens a slim Favorites panel, holding it shows nine recent apps (switch wizard/apps-panel, off)
- wizard-ux#1975 [feature] Strong suggestion: Chats Sent lists threads for everyone (switch wizard/sent-threads removed)
- wizard-ux#1978 [fix] Recommended fix: with the phone bar on, holding the orb is the plain hold-to-command, not the radial
- wizard-ux#1979 [fix] Recommended fix: Smart inbox brings answers to what James asked, and check asks, to Inbox
- wizard-ux#1980 [feature] Strong suggestion: phone Chats has one bar; the Chats tile and the title's ▾ open a view switcher (switch wizard/chats-switcher, off)
- wizard-ux#1981 [fix] Recommended fix: a home-screen app's placeholder leaves within 2 s of the box answering, and Recorder's redirect is not read twice (Phone 0.10.76)
- wizard-ux#1982 [feature] Strong suggestion: Samsung Messenger icon badge no longer cut by the corner, about 25% bigger, with a faint shadow (switch wizard/phone-badge-look, Phone 0.10.77)
- wizard-ux#1983 [fix] Recommended fix: a reply with tap-to-answer buttons shows once, not twice
- wizard-ux#1984 [feature] Strong suggestion: a channel's What goes here… list for automatic chat tags (switch wizard/auto-tags, off)
- wizard-ux#1985 [feature] Strong suggestion: Inbox triage only with Smart inbox; off, nothing is routed out of Inbox (switch wizard/smart-inbox)
- wizard-ux#1986 [fix] Recommended fix: every reply-button row names the ask it answers
- wizard-ux#1987 [feature] Strong suggestion: AI apps app panel header loses the double-arrow Wider button that did nothing
- wizard-ux#1988 [feature] Strong suggestion: phone Chats has one bar and the Chats tile's view switcher for everyone (switch wizard/chats-switcher removed)
- wizard-ux#1993 [feature] Strong suggestion: For testers boxes offer phones the tester build (switch wizard/phone-tester-builds removed)
- wizard-ux#1995 [feature] Strong suggestion: new chat quick links: Catch me up, What's waiting on me, Plan my day (switch wizard/new-chat-chips, off)
- wizard-ux#1996 [fix] Recommended fix: a call stops the phone's player at once and frees the earphones; the podcast or song comes back after (Phone 0.10.78)
- wizard-ux#1999 [feature] Strong suggestion: desktop Chats sidebar draws the phone's Inbox and Sent rows and title bar (one design, on for everyone)
- wizard-ux#2000 [feature] Strong suggestion: reply buttons can tick things off in an app with no agent reply, and a tap never fails on the model lookup
- wizard-ux#2002 [fix] Recommended fix: every phone background-audio request gets an answer, so Music never waits on silence (Phone 0.10.79)
- wizard-ux#2003 [fix] Recommended fix: the phone Apps panel stars and opens agents' chats and leaves connectors out
- wizard-ux#2005 [feature] Strong suggestion: Chats alerts are plain thread rows for everyone (switch wizard/plain-alert-rows removed)
- wizard-ux#2006 [fix] Recommended fix: a background task you reply to leaves Inbox at once (no 3 s wait)
- wizard-ux#2009 [feature] Strong suggestion: the phone app opens Messenger calls in a call window (camera, earpiece / speaker / Bluetooth)
- wizard-ux#2010 [fix] Recommended fix: Inbox row after helper follow-through shows its time and sorts by it
- wizard-ux#2012 [fix] Recommended fix: the Chats switcher's Archived lists archived chats as rows with Restore, and Inbox has no Archived fold
- wizard-ux#2014 [fix] Recommended fix: Apps panel long-press offers Add to Home Screen again
- wizard-ux#2015 [feature] Strong suggestion: list the Catch me up clears Sent switch (wizard/catch-up-sent, off)
- wizard-agent-service#634 [feature] Strong suggestion: capture inbox: the agent files what the owner drops in Files Inbox, by his rules, undoable (switch wizard/capture-inbox)
- wizard-agent-service#635 [fix] Recommended fix: replies typed in a thread get a Sent row, and answers that need nothing stay out of Inbox
- wizard-agent-service#639 [feature] Strong suggestion: capture inbox: Photos is an inbox too (app batches, copy action, undo the app reads back; switch wizard/capture-inbox)
- wizard-agent-service#640 [fix] Recommended fix: parity gate fails only on a failed contract, not on the clock
- wizard-agent-service#641 [feature] Strong suggestion: the agent inbox and Sent log are on for everyone (the Service stops reading the wizard/agent-inbox switch)
- wizard-agent-service#642 [fix] Recommended fix: Wizard is behind tells the owner only what he can act on; red main is rerun once, then reported to the builder
- wizard-agent-service#643 [maintenance] Maintenance: background-continue parity entry says the Continue button is on for everyone
- wizard-agent-service#645 [fix] Recommended fix: the app list says which repo an installed app came from, so the shell can keep TG style's window unsealed
- wizard-agent-service#646 [fix] Recommended fix: a Chats list read never freezes the Agent Service on a cold disk (Hermes state.db reads run in the list worker)
- wizard-agent-service#647 [feature] Strong suggestion: app screens open without Tailscale for everyone (switch wizard/local-app-routes removed)
- wizard-agent-service#648 [feature] Strong suggestion: a chat can carry several tags; channels become tags (switch wizard/chat-tags, off)
- wizard-agent-service#651 [maintenance] Maintenance: old Wizard Uploads drop_ ids are always served (switch removed)
- wizard-agent-service#652 [fix] Recommended fix: agent runtime test no longer fails at random on folder name collisions
- wizard-agent-service#653 [feature] Strong suggestion: replies to Telegram and Slack chats are on for everyone (switch wizard/messaging-chat-replies removed)
- wizard-agent-service#654 [feature] Strong suggestion: apps wake the owner's agent through the box for everyone (switch wizard/app-wake removed)
- wizard-agent-service#655 [fix] Recommended fix: a deploy waiting for the heavy queue no longer alerts the owner
- wizard-agent-service#656 [fix] Recommended fix: an agent with no readable state.db never lists or pins the main agent's archived threads
- wizard-agent-service#657 [feature] Strong suggestion: agent filing and the Alerts channel are on for everyone (WIZARD_CHANNEL_AGENT_FILING switch removed)
- wizard-agent-service#658 [feature] Strong suggestion: agents always see what the box already does (switch wizard/capability-registry removed)
- wizard-agent-service#659 [maintenance] Maintenance: remove the dropped capture inbox (switch wizard/capture-inbox gone)
- wizard-agent-service#660 [feature] Strong suggestion: Needs you says why and Dismiss clears it for everyone (switch wizard/needs-you-reason removed)
- wizard-agent-service#661 [feature] Strong suggestion: an agent's new channel gets its emoji only with the owner's switch wizard/channel-auto-emoji
- wizard-agent-service#662 [feature] Strong suggestion: merged fixes go live by themselves on every box that follows main (switch wizard/follow-main removed)
- wizard-agent-service#663 [feature] Strong suggestion: a new channel can ask the fast model for one fitting emoji (POST /wizard/v1/channel-emoji, used only behind wizard/channel-model-emoji)
- wizard-agent-service#664 [feature] Strong suggestion: container agents run code without an approval nobody sees, and prompts wait an hour then show Expired (switch wizard/agent-approvals, off)
- wizard-agent-service#665 [feature] Strong suggestion: the box follows a phone's chat send and posts the reply to Notifications under Chats (switch wizard/phone-chat-replies, off)
- wizard-agent-service#670 [feature] Strong suggestion: turn private mode on / off on an existing box, plus the Privacy check data (switch wizard/private-mode, off)
- wizard-agent-service#671 [maintenance] Maintenance: reading-position parity entry names every return to a thread (wizard-ux#1882)
- wizard-agent-service#672 [feature] Strong suggestion: private mode, the orb names the agent each request is for (switch wizard/private-routing, off)
- wizard-agent-service#673 [feature] Strong suggestion: a fixed private model reads each finished background run and files it (switch wizard/result-reader, off)
- wizard-agent-service#674 [feature] Strong suggestion: private alerts arrive with no text, Daily and the sweep belong to the private agent (switch wizard/private-routing, off)
- wizard-agent-service#676 [feature] Strong suggestion: first chat opens with five choices and tips built from the pick (switch wizard/first-chat-goals, off)
- wizard-agent-service#677 [fix] Recommended fix: the Service no longer freezes on the running-turns read of Hermes' state.db (issue 584 round 4)
- wizard-agent-service#678 [fix] Recommended fix: app deliveries reach the main agent on the host or in its container
- wizard-agent-service#679 [feature] Strong suggestion: apps declare personal data themselves (personal_data), reported with what they read
- wizard-agent-service#680 [feature] Strong suggestion: the agent learns tap-to-answer reply buttons while the owner's switch is on
- wizard-agent-service#681 [feature] Strong suggestion: Smart inbox on the box, needs-you means a blocker and check-this asks wait in the agent inbox (switch wizard/smart-inbox, off)
- wizard-agent-service#682 [feature] Strong suggestion: "catch me up" runs one built catch-up of chats, apps and the agent inbox (switch wizard/catch-me-up, off)
- wizard-agent-service#683 [feature] Strong suggestion: typed tasks can go quiet too, once the typed guess has proved right (switch wizard/smart-inbox, off)
- wizard-agent-service#684 [feature] Strong suggestion: undated chat titles for everyone (switch wizard/plain-chat-titles removed)
- wizard-agent-service#685 [fix] Recommended fix: silent and agent-started runs leave archived threads archived
- wizard-agent-service#686 [feature] Strong suggestion: the shell's interface manual reaches every agent (switch wizard/interface-manual removed)
- wizard-agent-service#687 [maintenance] Maintenance: Bring your Wizard docs no longer name the removed hermes-history switch
- wizard-agent-service#689 [feature] Strong suggestion: the phone bar's pinned app follows the owner to every device (ui-preferences phoneSlot)
- wizard-agent-service#690 [feature] Strong suggestion: Chats list rows keep Hermes' pin, so Smart inbox can see a thread you pinned
- wizard-agent-service#691 [fix] Recommended fix: new agents run the Hermes engine with Claude subscription plugin 0.4.1 (Hermes unchanged)
- wizard-agent-service#692 [fix] Recommended fix: Chats list preview is one plain line (Markdown links as words, no button labels)
- wizard-agent-service#693 [feature] Action cards in chat are on for everyone (switch wizard/action-cards removed)
- wizard-agent-service#695 [fix] Recommended fix: chat titles stay short labels, never sentences or task lines
- wizard-agent-service#697 [fix] Recommended fix: reply buttons sit under the item they decide, named after it, with outcome labels
- wizard-agent-service#698 [feature] Strong suggestion: Tags on for everyone (switch wizard/chat-tags removed)
- wizard-agent-service#699 [feature] Strong suggestion: catch me up is on for everyone (switch wizard/catch-me-up removed)
- wizard-agent-service#700 [feature] Strong suggestion: ui-preferences keep the phone Apps panel's Favorites and Recent removals
- wizard-agent-service#701 [fix] Recommended fix: a spoken catch me up starts the catch-up
- wizard-agent-service#703 [feature] Strong suggestion: chats are tagged into the right channels from what they are about (switch wizard/auto-tags, off)
- wizard-agent-service#705 [maintenance] Maintenance: parity cell for reply buttons names the issue 1961 replay tests
- wizard-agent-service#706 [maintenance] Maintenance: chat-reply-buttons parity cell names each row's ask
- wizard-agent-service#708 [feature] Strong suggestion: new chat quick links: the agent answers What's waiting on me and Plan my day (switch wizard/new-chat-chips, off)
- wizard-agent-service#709 [feature] Strong suggestion: reply buttons can tick things off in an app with no agent turn, and a tap never fails on the model lookup
- wizard-agent-service#711 [fix] Recommended fix: Claude extra usage is released again after a top-up (no restart or manual reset)
- wizard-agent-service#713 [fix] Recommended fix: a reply into a thread with no saved model says what to do instead of 'could not deliver'
- wizard-agent-service#714 [fix] Recommended fix: a spoken message that opens a new chat is one Sent row that opens it
- wizard-agent-service#715 [fix] Recommended fix: a thread after helper follow-through keeps its time in the Chats list
- wizard-agent-service#716 [fix] Recommended fix: a thread archived while its run works comes back with the reply
- wizard-agent-service#718 [feature] Strong suggestion: catch me up clears Sent, whatever the age (switch wizard/catch-up-sent, off)
- wizard-agent-service#719 [fix] Recommended fix: bootstrap says an archived thread comes back with the reply
- wizard-app-manager#1038 [maintenance] Maintenance: mirror WizardOS 0.3.435 onto latest (release train)
- wizard-app-manager#1040 [maintenance] Maintenance: mirror WizardOS 0.3.436 onto latest (release train)
- wizard-app-manager#1041 [fix] Recommended fix: backup hard-link scan never follows swapped folders and stops on cancel
- wizard-app-manager#1042 [fix] Recommended fix: an app update that adds a connection no longer rolls back when its link is dropped mid-restart
- wizard-app-manager#1044 [fix] Recommended fix: the installer switches the browser boundary on only while every installed app opens inside it
- wizard-app-manager#1045 [fix] Recommended fix: apps behind the owner edge load their own files in Wizard's sandboxed window (Refs humanitylabs-org/wizard-messenger#413)
- wizard-app-manager#1048 [fix] Recommended fix: boxes with Files switch the browser boundary on (Files opens in its own tab)
- wizard-app-manager#1049 [feature] Strong suggestion: Automatic app updates run every hour for everyone (switch wizard/app-updates-hourly removed)
- wizard-app-manager#1050 [feature] Strong suggestion: Sign in to GitHub in Apps is on for everyone (switch wizard/github-signin removed)
- wizard-app-manager#1051 [maintenance] Maintenance: release signature check on for everyone (switch removed)
- wizard-app-manager#1052 [fix] Recommended fix: the browser boundary app check counts TG style from its own listing as opening
- wizard-app-manager#1055 [fix] Recommended fix: a release pin under a moved repo's old name still installs on boxes that follow the new name
- wizard-app-manager#1056 [feature] Strong suggestion: calm Agent Service restarts are on for everyone (switch wizard/graceful-restart removed)
- wizard-app-manager#1058 [fix] Recommended fix: one app's unreadable recipe folder never fails another app's rename or update; a rename rollback says whether the app is back
- wizard-app-manager#1059 [feature] Strong suggestion: wam signs with Runtipi 4.12's CLI key for everyone (switch wizard/runtipi-cli-key removed)
- wizard-app-manager#1060 [maintenance] Maintenance: mirror WizardOS stable 0.3.419 (release train, feature)
- wizard-app-manager#1061 [feature] Strong suggestion: a healthy host voice service fills Voice and Transcription in wam slots for everyone (switch wizard/capability-registry removed)
- wizard-app-manager#1062 [fix] Recommended fix: apps.json carries an app's agent_binding so it can deliver to an agent
- wizard-app-manager#1064 [feature] Strong suggestion: boxes opted into tester builds mirror the phone tester prerelease (switch wizard/phone-tester-builds, off)
- wizard-app-manager#1066 [feature] Strong suggestion: an app the agent builds installs with one owner tap (switch wizard/install-agent-builds, off)
- wizard-app-manager#1067 [feature] Strong suggestion: Resources shows the box's own backup health, with a safe Include it for a left-out main agent (switch wizard/backup-health)
- wizard-app-manager#1068 [fix] Recommended fix: an app update starts a half-running app again and never reports it stopped as a success
- wizard-app-manager#1069 [maintenance] Maintenance: mirror WizardOS stable 0.3.435 (release train, feature)
- wizard-app-manager#1070 [feature] Strong suggestion: WizardOS on stock Runtipi, behind the installer switch WIZARD_STOCK_RUNTIPI (off by default)
- wizard-app-manager#1071 [maintenance] Maintenance: mirror WizardOS 0.3.437 onto latest (release train)
- wizard-app-manager#1072 [maintenance] Maintenance: mirror WizardOS stable 0.3.436 (release train, feature)
- wizard-app-manager#1073 [maintenance] Maintenance: mirror WizardOS 0.3.438 onto latest (release train)
- wizard-app-manager#1075 [feature] Strong suggestion: app updates stop a running app once, for seconds (switch wizard/shorter-app-updates)
- wizard-app-manager#1076 [feature] Strong suggestion: the Wizard guide opens a first chat with five choices and a first win (switch wizard/first-chat-goals, off)
- wizard-app-manager#1077 [maintenance] Maintenance: mirror WizardOS 0.3.439 onto latest (release train)
- wizard-app-manager#1078 [feature] Strong suggestion: apps.json carries an app's personal-data label (personal_data)
- wizard-app-manager#1079 [maintenance] Maintenance: mirror WizardOS 0.3.440 onto latest (release train)
- wizard-app-manager#1080 [maintenance] Maintenance: mirror WizardOS 0.3.441 onto latest (release train)
- wizard-app-manager#1082 [maintenance] Maintenance: mirror WizardOS 0.3.443 onto latest (release train)
- wizard-app-manager#1085 [fix] Recommended fix: new installs get the Hermes engine with Claude subscription plugin 0.4.1 (Hermes unchanged), and For everyone keeps installing meanwhile
- wizard-app-manager#1087 [maintenance] Maintenance: mirror WizardOS 0.3.446 onto latest (release train)
- wizard-app-manager#1088 [maintenance] Maintenance: mirror WizardOS 0.3.447 onto latest (release train)
- wizard-app-manager#1090 [fix] Recommended fix: pictures and files the agent sends show in chat, not as 'file unavailable'
- wizard-app-manager#1091 [maintenance] Maintenance: mirror WizardOS 0.3.449 onto latest (release train)
- wizard-app-manager#1093 [maintenance] Maintenance: mirror WizardOS 0.3.451 onto latest (release train)
- wizard-app-manager#1094 [maintenance] Maintenance: mirror WizardOS 0.3.452 onto latest (release train)
- wizard-app-manager#1095 [maintenance] Maintenance: mirror WizardOS 0.3.453 onto latest (release train)
- wizard-app-manager#1096 [maintenance] Maintenance: mirror WizardOS 0.3.454 onto latest (release train)
- wizard-app-manager#1097 [maintenance] Maintenance: mirror WizardOS 0.3.455 onto latest (release train)
- wizard-app-manager#1098 [maintenance] Maintenance: mirror WizardOS 0.3.456 onto latest (release train)
- wizard-app-manager#1100 [feature] Strong suggestion: For testers boxes mirror the phone tester build (switch wizard/phone-tester-builds removed)
- wizard-app-manager#1101 [maintenance] Maintenance: mirror WizardOS 0.3.458 onto latest (release train)
- wizard-app-manager#1103 [feature] Strong suggestion: apps the agent builds install with one owner tap for everyone (switch wizard/install-agent-builds removed)
- wizard-app-manager#1105 [maintenance] Maintenance: mirror WizardOS 0.3.461 onto latest (release train)
- wizard-app-manager#1107 [maintenance] Maintenance: mirror WizardOS 0.3.462 onto latest (release train)
- default app agent: hermes-agent e8ae558f 2026.9.24-wizard2 -> hermes-agent 5876502e 2026.9.24-wizard3

## Evidence

## Installed upgrade 0.3.436 → 0.3.464 on a disposable KVM guest

**Result: PASSED** (20261128T201915Z → 20261128T203238Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v0.23.5 (2026.9.24) · stable · local a428f5344f77) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `32b143d31ad86a70…`.

- Install 0.3.436 (public command, agent-run, `WIZARD_STRICT=1`): done in 490 s; release.json 0.3.436 pinned.
- Upgrade to 0.3.464: done in 200 s; release.json 0.3.464 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `aa2c48d3…`, .env `b8c295a1…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-28T20:25:01.491253324Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-11-28T20:25:01.269563292Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-28T20:23:41.852176787Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-11-28T20:23:41.621056975Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-28T20:25:27.334968453Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-11-28T20:25:27.602644841Z
runtipi sha256:fc318eea1496d796777e9cbb9eebab6b696717242f12a710d35e074f0c9a5bb7 2026-11-28T20:28:48.667943487Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-11-28T20:20:33.124803359Z
runtipi-queue sha256:a6b49ed79df2bc842eb3df93bdf5250d1abed236350b3e4560932e805253946c 2026-11-28T20:20:33.338428653Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-11-28T20:20:48.576908746Z
runtipi-wizard-release-index-1 sha256:fc318eea1496d796777e9cbb9eebab6b696717242f12a710d35e074f0c9a5bb7 2026-11-28T20:28:44.482621932Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-28T20:25:12.95237558Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-11-28T20:25:12.731099745Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-28T20:23:30.487037158Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-11-28T20:23:30.288433661Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:cb5b4a8028881ec1666bdfab208abfc7f7795de931de74fcedbd7a048d0d0b27 2026-11-28T20:30:37.591722417Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-28T20:24:27.01814015Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:629c29911e68b2088e43ccdd21c0c8d57841eb021bc7951bbf9e2e2087e40924 2026-11-28T20:24:26.596418131Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-11-28T20:24:48.562207448Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-11-28T20:24:48.308099786Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-11-28T20:26:22.642419244Z
wizard-ux_wizardapps-wizard-ux-1 sha256:36874399576420ef4a415e417c7886109637e645769b3c74aa204da02345fa80 2026-11-28T20:30:29.95778929Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-11-28T20:26:03.638457573Z
```
</details>
