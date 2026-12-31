# Promote 0.3.1017 (release train)

## Why

- Testers are everyone for now (Miguel, 8 Dec 2026: For testers builds go to For everyone too until launch; release_train.TESTERS_ARE_EVERYONE): 0.3.1017 goes to For everyone right after its For testers cut, with no open release-blocker issue, recorded as a fast-track.

## What changes (0.3.887 → 0.3.1017)

**Classification: feature** (launch-phase fast-track, DECISIONS #93): it carries changes that are not provably fixes.

- wizard-ux#3173 [fix] Recommended fix: a Messenger note leaves the phone's shade once its chat is read (Phone 0.10.141)
- wizard-ux#3175 [fix] Recommended fix: the Settings cog is back top right on the phone, in Classic and every Look
- wizard-ux#3176 [fix] Recommended fix: no Look draws under a phone's status bar; its frame and Settings cog start below it
- wizard-ux#3179 [feature] Chats: Copy and Share under the owner's own messages
- wizard-ux#3180 [fix] Recommended fix: a selection dragged past the thread's edge scrolls it and keeps growing (Phone 0.10.142)
- wizard-ux#3182 [feature] Strong suggestion: hold a chat to peek at its latest messages above its actions
- wizard-ux#3184 [feature] Strong suggestion: compact Settings and editable personal skins (switch wizard/compact-settings)
- wizard-ux#3187 [feature] Keep chats on this device saves on mobile data by default; Wi-Fi only is the opt-out (switch wizard/keep-chats-offline)
- wizard-ux#3189 [fix] Recommended fix: agent threads open while Wizard is slow and keep a saved copy offline
- wizard-ux#3190 [fix] Recommended fix: holding an alert or a waiting task in Chats shows its peek card too
- wizard-ux#3191 [fix] Recommended fix: Messages is named Messages on boxes set up before 10 Dec (Refs humanitylabs-org/wizard-messenger#937)
- wizard-ux#3193 [fix] Recommended fix: Looks on, Settings has one Look page (Display folded in, Classic's colours as dots)
- wizard-ux#3196 [feature] Strong suggestion: Reader wears its own blue bookmark icon, distinct from Notes
- wizard-ux#3198 [fix] Recommended fix: narrow desktop window, the orb back in the centre of the bottom bar like the phone
- wizard-ux#3200 [fix] Recommended fix: the floating orb keeps its side when the phone turns and comes back to its portrait spot (Phone 0.10.143)
- wizard-ux#3202 [fix] Recommended fix: the now playing bars go when an app closes its player (Refs humanitylabs-org/wizard-os#1803)
- wizard-ux#3203 [feature] Strong suggestion: Projects switch: folders become projects with a coordinator chat, an instructions & memory note and an overview of what needs you, runs and is done
- wizard-ux#3205 [feature] Strong suggestion: Looks can show Home's server, AI usage, status and notifications (read-only Look API ops)
- wizard-ux#3207 [fix] Recommended fix: an open chat's reads are saved to the box at most once per few seconds, so a run in steps no longer trips the write guard
- wizard-ux#3208 [feature] Strong suggestion: Terminal Look splits open apps from the rest, and Wizard's ⌥ keys work inside every Look
- wizard-ux#3210 [feature] Desktop Apps column: Add an app right below Recent Apps
- wizard-ux#3212 [fix] Recommended fix: a tap on Send in a chat sends on the touch itself, even when the iPhone drops the click
- wizard-ux#3215 [fix] Recommended fix: desktop AI Chats tabs and New chat line up with the message box
- wizard-ux#3216 [feature] Strong suggestion: desktop Chats Stop looks like the phone's Stop
- wizard-ux#3218 [feature] Looks: every built-in Look shows alerts and drafts, same information as Classic
- wizard-ux#3220 [feature] Strong suggestion: one global desktop title bar across apps (switch wizard/global-title-bar)
- wizard-ux#3222 [fix] Recommended fix: a thread's saved copy goes as soon as Wizard answers again
- wizard-ux#3223 [feature] Strong suggestion: one global desktop title bar across apps on for everyone
- wizard-ux#3225 [fix] Recommended fix: the Needs you line is one compact row with one Mark done per thread
- wizard-ux#3228 [fix] Recommended fix: Esc at an app's start hides the desktop app pane, like its Hide (Esc) button
- wizard-ux#3229 [fix] Recommended fix: the WizardOS update notice stays in the global title bar when Split View focus changes
- wizard-ux#3232 [feature] Strong suggestion: Set a reminder in a reply opens a date and time picker (switch wizard/reminder-picker)
- wizard-ux#3233 [feature] Strong suggestion: accent reply buttons, the recommended one filled (switch wizard/accent-reply-buttons)
- wizard-ux#3234 [feature] Strong suggestion: accent reply buttons on for everyone (switch removed)
- wizard-ux#3235 [feature] Strong suggestion: Set a reminder's picker is on for everyone
- wizard-ux#3238 [fix] Recommended fix: Lock left/right in an app's right-click menu opens that app on that side and locks it
- wizard-ux#3239 [fix] Recommended fix: Full screen keeps the Apps column on the desktop
- wizard-ux#3241 [feature] Strong suggestion: softer label on the alternative to a recommended reply button
- wizard-ux#3242 [feature] Strong suggestion: softer secondary reply label on for everyone, switch removed
- wizard-ux#3243 [fix] Recommended fix: split view works with the desktop title bar again (drop the Apps column follows the split switch)
- wizard-ux#3244 [fix] Recommended fix: Ask AI trims a long answer and says when another subscription took over
- wizard-ux#3246 [feature] Strong suggestion: Swap sides button in the desktop title bar (switch wizard/swap-sides-button, off by default)
- wizard-ux#3248 [fix] Recommended fix: the orb no longer covers New chat when AI chats is on the right
- wizard-ux#3250 [fix] Recommended fix: a new chat's suggestion chips stand beside the app in Split View
- wizard-ux#3251 [feature] Swap sides button is on for everyone (switch wizard/swap-sides-button removed)
- wizard-ux#3253 [feature] Strong suggestion: About & updates in compact rows and tabs (switch wizard/about-updates-rows)
- wizard-ux#3254 [fix] Recommended fix: About & updates in rows is on for everyone
- wizard-ux#3256 [feature] Strong suggestion: radio lists for stacked chat questions on the phone (switch wizard/stacked-question-lists)
- wizard-ux#3257 [feature] Radio lists for stacked questions: on for everyone, switch removed
- wizard-ux#3258 [fix] Recommended fix: Share on a chat's PDF or photo offers Messages before it was ever opened
- wizard-ux#3259 [feature] Strong suggestion: Share on a chat's file card, and attach chat files from an app's + menu (switch wizard/quick-file-share, off)
- wizard-ux#3261 [feature] Strong suggestion: long-press the Sent tab in AI Chats for Archive (switch wizard/sent-archive-shortcut, off)
- wizard-ux#3262 [feature] Strong suggestion: Archive on the Sent tab is on for everyone
- wizard-ux#3264 [fix] Recommended fix: a phone report is never refused for something new in it
- wizard-ux#3266 [fix] Recommended fix: a changed build of an installed app shows as its own preview with Save, not the installed app
- wizard-ux#3267 [fix] Recommended fix: Open on a build saved in another window shows that build, and an older link keeps the newer preview
- wizard-ux#3269 [fix] Recommended fix: opening and leaving chats quickly no longer pauses workspace sync
- wizard-ux#3270 [feature] Strong suggestion: App checks in Settings › Schedules
- wizard-ux#3272 [fix] Recommended fix: every Look shows Inbox and Working on its main screen, Sent behind one button
- wizard-ux#3275 [fix] Recommended fix: Morning Report's mug sits centred in the phone orb
- wizard-ux#3276 [feature] Strong suggestion: phone orb's resting Home hat sits 2 px higher, same size
- wizard-ux#3277 [fix] Recommended fix: the phone orb wears the Apps grid when the Apps tile does
- wizard-ux#3279 [feature] Strong suggestion: AI Chats: clearer unread rows and a waiting mark in Sent (switch wizard/clear-chat-marks, off)
- wizard-ux#3280 [maintenance] Maintenance: AI Chats' clearer unread rows and waiting mark, on for everyone
- wizard-ux#3282 [fix] Recommended fix: a new chat held back without a model can be sent again
- wizard-ux#3284 [fix] Recommended fix: Lock left/right in a split app's header menu moves that app there and locks it
- wizard-ux#3285 [fix] Recommended fix: a read Inbox row no longer looks brighter than an unread one
- wizard-ux#3287 [fix] Recommended fix: a follow-up's reply that returns a chat to Inbox shows unread
- wizard-ux#3289 [fix] Recommended fix: an attached photo opens in the viewer before it is sent
- wizard-ux#3291 [fix] Recommended fix: the phone's chat hold menu has no Mark done
- wizard-ux#3294 [fix] Recommended fix: a notice in the message box never pushes + and Send out of it
- wizard-ux#3295 [feature] Strong suggestion: desktop AI Chats' bottom tab bar is 288 px wide
- wizard-ux#3297 [feature] Strong suggestion: lines between Inbox drafts and a small space before chats (switch wizard/draft-dividers, off)
- wizard-ux#3299 [feature] Strong suggestion: Desktop Apps sidebar icons share one visual weight, with the crescent Calendar
- wizard-ux#3300 [feature] Strong suggestion: lines between Inbox drafts on for everyone (switch removed)
- wizard-ux#3302 [fix] Recommended fix: the update notice is one slim line that covers no app
- wizard-ux#3303 [fix] Recommended fix: an app's home-screen icon opens Wizard without waiting on the box (Phone 0.10.144)
- wizard-ux#3304 [feature] Strong suggestion: USB phone switch, so the main agent can use the phone plugged into the box (off)
- wizard-ux#3305 [feature] Strong suggestion: list box switch wizard/disk-space (disk cleanup and warning, off)
- wizard-ux#3308 [fix] Recommended fix: the chats list stays docked beside the conversation in Split View
- wizard-ux#3310 [feature] Strong suggestion: Close button beside Hide in desktop app headers (switch wizard/header-close, off)
- wizard-ux#3313 [fix] Recommended fix: Morning Report's mug sits centred in the app picker
- wizard-ux#3314 [fix] Recommended fix: closing an app in desktop Split View leaves the other app alone, with its Hide button
- wizard-ux#3315 [fix] Recommended fix: "Back after a restart" can be dismissed and never floats over a list
- wizard-ux#3320 [feature] Strong suggestion: Chats opens on your projects, and a project is one conversation (switch wizard/projects, off)
- wizard-ux#3321 [feature] Strong suggestion: Close button beside Hide in desktop app headers is on for everyone
- wizard-ux#3322 [feature] Strong suggestion: Settings › Resources shows what is left, with the fuel meter (switch wizard/resources-left, off)
- wizard-ux#3324 [fix] Recommended fix: hiding an app by key in desktop Split View leaves the other app alone, with its Hide button
- wizard-ux#3325 [feature] Strong suggestion: Settings › Resources shows what is left, for everyone
- wizard-ux#3328 [fix] Recommended fix: Home (⌥H) in desktop Split View puts both apps away and brings them back
- wizard-ux#3329 [feature] Strong suggestion: AI usage meter above Settings in the desktop Apps rail (switch wizard/rail-usage-meter, off)
- wizard-ux#3333 [fix] Recommended fix: the ◫ on desktop Home (⌥H) sits below the title bar and takes its click
- wizard-ux#3334 [fix] Recommended fix: a look at AI Chats or Home in a narrow window keeps the desktop split (Refs humanitylabs-org/wizard-ux#3332)
- wizard-ux#3335 [feature] Strong suggestion: AI usage meter above Settings in the desktop Apps rail for everyone
- wizard-ux#3337 [fix] Recommended fix: Turn off device access leads to Tailscale on boxes where the installer runs it (Refs humanitylabs-org/wizard-ux#3336)
- wizard-ux#3342 [feature] Strong suggestion: softer unread rows in Nebula's AI Chats Inbox (switch wizard/soft-unread-rows, off)
- wizard-ux#3343 [fix] Recommended fix: the saved-helper Needs you panel stays put while Chats refreshes (Refs humanitylabs-org/wizard-ux#3339)
- wizard-ux#3344 [fix] Recommended fix: round all four corners of the unread highlight in the AI Chats Inbox (Refs humanitylabs-org/wizard-ux#3340)
- wizard-ux#3345 [feature] Strong suggestion: softer unread rows on for everyone (switch wizard/soft-unread-rows removed)
- wizard-ux#3346 [feature] Keep AI Chats visible when opening a desktop app (switch wizard/apps-beside-chats, off)
- wizard-ux#3347 [feature] Strong suggestion: apps open beside AI Chats on for everyone (switch wizard/apps-beside-chats removed)
- wizard-ux#3352 [fix] Recommended fix: a draft's last line, + and Send take touches with the navigation hidden
- wizard-ux#3353 [feature] Projects: the chats a project starts show in the main Inbox
- wizard-ux#3354 [fix] Recommended fix: a project's Needs you row opens its main chat
- wizard-ux#3355 [feature] Strong suggestion: hold a chat in a project's Threads on the phone for its actions (switch wizard/projects, off)
- wizard-ux#3357 [fix] Recommended fix: lifting the finger after a hold in the phone's chat lists never picks an action (Refs humanitylabs-org/wizard-ux#3356)
- wizard-ux#3359 [fix] Recommended fix: no empty dot on the AI Chats row when nothing is waiting
- wizard-ux#3361 [fix] Recommended fix: other agents' saved chats open while Wizard can't be reached (Refs humanitylabs-org/wizard-ux#3360)
- wizard-ux#3363 [fix] Recommended fix: a private agent's chat is never stored on the device after an offline restart (Refs humanitylabs-org/wizard-ux#3362)
- wizard-ux#3365 [fix] Recommended fix: one online visit is enough for the phone app to open offline
- wizard-ux#3367 [fix] Recommended fix: the Inbox tab and AI Chats badge count only the unread chats Inbox shows
- wizard-ux#3369 [feature] Strong suggestion: pinned projects on top of Inbox, two-line project cards (switch wizard/projects)
- wizard-ux#3371 [fix] Recommended fix: keep the AI usage meter level as the desktop Apps rail expands
- wizard-ux#3373 [fix] Recommended fix: a photo that stops uploading becomes Not sent with Retry, never a permanent bubble
- wizard-ux#3396 [feature] Strong suggestion: notifications like a Mac for everyone (switch removed)
- wizard-ux#3397 [fix] Recommended fix: when your Wizard is off, the phone names it and shows the way to another Wizard without scrolling (Phone 0.10.145)
- wizard-ux#3398 [fix] Recommended fix: in the Mac window, the Apps column starts right under the title bar
- wizard-ux#3399 [fix] Recommended fix: Mark unread is offered on a read chat of any age, not only today's
- wizard-ux#3400 [feature] Strong suggestion: pinned project cards line up with the Inbox chat rows (switch wizard/projects)
- wizard-ux#3401 [fix] Recommended fix: an open pinned project stays lit in Inbox in the Desks view
- wizard-ux#3402 [fix] Recommended fix: a project shows Needs you only when a decision is pending (Refs humanitylabs-org/wizard-ux#3379)
- wizard-ux#3403 [feature] Strong suggestion: apps can open an AI chat at one reply, and ask if it is still there
- wizard-ux#3405 [fix] Recommended fix: the model name in the message box is shown whole
- wizard-agent-service#1016 [feature] Parity: Copy and Share under the owner's own messages (ux#3177)
- wizard-agent-service#1017 [maintenance] Maintenance: parity offline check expects standard routed threads kept on the device
- wizard-agent-service#1018 [fix] Recommended fix: private agents on Tinfoil can be created on restricted-runtime boxes
- wizard-agent-service#1020 [fix] Recommended fix: the private agent's web search sidecar verifies the Tinfoil websearch enclave
- wizard-agent-service#1021 [feature] Strong suggestion: Projects: each folder can hold a project note and a coordinator chat, and its chats get the note
- wizard-agent-service#1022 [feature] Strong suggestion: Projects: threads a project's coordinator opens join that project
- wizard-agent-service#1024 [fix] Recommended fix: a send into a deleted chat fails with a clear message, and Stop ends a refused send
- wizard-agent-service#1025 [feature] Strong suggestion: agents may mark the reply button they recommend as primary
- wizard-agent-service#1026 [fix] Recommended fix: a Sent row whose chat no longer exists leaves the active list
- wizard-agent-service#1028 [fix] Recommended fix: Ask AI keeps the answer it already showed
- wizard-agent-service#1029 [maintenance] Maintenance: parity entry for stacked question lists
- wizard-agent-service#1030 [maintenance] Maintenance: parity entry for sharing a chat's file in fewer taps
- wizard-agent-service#1032 [maintenance] Maintenance: parity entry for Archive on the Sent tab
- wizard-agent-service#1033 [fix] Recommended fix: phone reports land on the box, whatever is new in them
- wizard-agent-service#1034 [maintenance] Maintenance: agent parity entry covers a build that previews next to the installed app
- wizard-agent-service#1036 [feature] Strong suggestion: schedule one approved read-only app action
- wizard-agent-service#1037 [maintenance] Maintenance: agent parity entry for clearer unread rows and the waiting mark
- wizard-agent-service#1040 [fix] Recommended fix: opening a chat no longer freezes the Agent Service
- wizard-agent-service#1042 [fix] Recommended fix: helper follow-ups and saved results no longer freeze the Agent Service
- wizard-agent-service#1043 [maintenance] Maintenance: agent parity entry for opening a draft's pictures in the viewer
- wizard-agent-service#1044 [maintenance] Maintenance: agent parity entry for the phone hold menu
- wizard-agent-service#1045 [maintenance] Maintenance: agent parity entry for the Inbox draft dividers
- wizard-agent-service#1046 [maintenance] Maintenance: parity entry for Inbox draft dividers, now on for everyone
- wizard-agent-service#1048 [fix] Recommended fix: agents without a container no longer make healthy agents show as not responding
- wizard-agent-service#1050 [feature] Strong suggestion: agents can see which apps keep crashing (wizard_apps)
- wizard-agent-service#1051 [feature] Strong suggestion: the main agent can use the Android phone plugged into the box (switch wizard/usb-phone, off)
- wizard-agent-service#1052 [feature] Strong suggestion: wizard_remind list shows whether each reminder fired and which chat it arrived in
- wizard-agent-service#1053 [feature] Strong suggestion: agents can read how full the disk is (wizard_disk; App Manager switch wizard/disk-space, off)
- wizard-agent-service#1054 [feature] Strong suggestion: two devices can edit one project note without losing an edit (noteWas)
- wizard-agent-service#1056 [fix] Recommended fix: Settings › Devices lists the owner's phones on boxes where the installer runs Tailscale
- wizard-agent-service#1057 [feature] App health text: crash alerts are on for everyone
- wizard-agent-service#1058 [feature] Projects: say when a project chat only recaps the threads it opened
- wizard-agent-service#1059 [feature] Agent parity: the hold menu in a project's Threads (data only)
- wizard-agent-service#1060 [maintenance] Maintenance: agent parity entry for offline chat lists (Refs humanitylabs-org/wizard-ux#3360)
- wizard-agent-service#1064 [fix] Recommended fix: the USB phone tools say what is true about this box's helper
- wizard-agent-service#1065 [fix] Recommended fix: daily jobs follow the owner's time zone, and the agent can change it
- wizard-agent-service#1066 [maintenance] Maintenance: the attention-triage check no longer expires
- wizard-agent-service#1067 [fix] Recommended fix: new agents get the Hermes v0.23.6-wizard3 engine, so Claude safety refusals show as refusals
- wizard-agent-service#1069 [fix] Recommended fix: Clear all in Catch me up clears everything it counted, and nothing before the answer
- wizard-agent-service#1073 [feature] Strong suggestion: Calendar can save the owner's time zone
- wizard-app-manager#1752 [maintenance] Maintenance: mirror WizardOS 0.3.887 onto latest (release train)
- wizard-app-manager#1753 [maintenance] Maintenance: mirror WizardOS stable 0.3.887 (release train, feature)
- wizard-app-manager#1754 [maintenance] Maintenance: mirror WizardOS 0.3.888 onto latest (release train)
- wizard-app-manager#1755 [maintenance] Maintenance: mirror WizardOS 0.3.889 onto latest (release train)
- wizard-app-manager#1756 [maintenance] Maintenance: mirror WizardOS 0.3.890 onto latest (release train)
- wizard-app-manager#1758 [feature] Strong suggestion: Tailscale keeps itself up to date, and status flags an old one with the one fix
- wizard-app-manager#1759 [maintenance] Maintenance: mirror WizardOS 0.3.891 onto latest (release train)
- wizard-app-manager#1760 [maintenance] Maintenance: mirror WizardOS 0.3.892 onto latest (release train)
- wizard-app-manager#1761 [maintenance] Maintenance: mirror WizardOS 0.3.893 onto latest (release train)
- wizard-app-manager#1762 [maintenance] Maintenance: mirror WizardOS 0.3.894 onto latest (release train)
- wizard-app-manager#1764 [maintenance] Maintenance: mirror WizardOS 0.3.895 onto latest (release train)
- wizard-app-manager#1765 [maintenance] Maintenance: mirror WizardOS 0.3.896 onto latest (release train)
- wizard-app-manager#1766 [maintenance] Maintenance: mirror WizardOS 0.3.897 onto latest (release train)
- wizard-app-manager#1767 [maintenance] Maintenance: mirror WizardOS 0.3.898 onto latest (release train)
- wizard-app-manager#1768 [maintenance] Maintenance: mirror WizardOS 0.3.899 onto latest (release train)
- wizard-app-manager#1769 [maintenance] Maintenance: mirror WizardOS 0.3.900 onto latest (release train)
- wizard-app-manager#1770 [maintenance] Maintenance: mirror WizardOS 0.3.901 onto latest (release train)
- wizard-app-manager#1771 [maintenance] Maintenance: mirror WizardOS 0.3.902 onto latest (release train)
- wizard-app-manager#1772 [maintenance] Maintenance: mirror WizardOS 0.3.903 onto latest (release train)
- wizard-app-manager#1773 [maintenance] Maintenance: mirror WizardOS 0.3.904 onto latest (release train)
- wizard-app-manager#1774 [maintenance] Maintenance: mirror WizardOS 0.3.905 onto latest (release train)
- wizard-app-manager#1775 [maintenance] Maintenance: mirror WizardOS 0.3.906 onto latest (release train)
- wizard-app-manager#1776 [maintenance] Maintenance: mirror WizardOS 0.3.907 onto latest (release train)
- wizard-app-manager#1777 [maintenance] Maintenance: mirror WizardOS 0.3.908 onto latest (release train)
- wizard-app-manager#1778 [maintenance] Maintenance: mirror WizardOS 0.3.909 onto latest (release train)
- wizard-app-manager#1780 [maintenance] Maintenance: mirror WizardOS 0.3.910 onto latest (release train)
- wizard-app-manager#1781 [maintenance] Maintenance: mirror WizardOS 0.3.911 onto latest (release train)
- wizard-app-manager#1782 [maintenance] Maintenance: mirror WizardOS 0.3.912 onto latest (release train)
- wizard-app-manager#1784 [maintenance] Maintenance: mirror WizardOS 0.3.914 onto latest (release train)
- wizard-app-manager#1785 [fix] Recommended fix: boxes move to the Browser app with the sign-in handoff when the release pins its new repo
- wizard-app-manager#1786 [maintenance] Maintenance: mirror WizardOS 0.3.915 onto latest (release train)
- wizard-app-manager#1787 [maintenance] Maintenance: mirror WizardOS 0.3.916 onto latest (release train)
- wizard-app-manager#1788 [maintenance] Maintenance: mirror WizardOS 0.3.917 onto latest (release train)
- wizard-app-manager#1789 [maintenance] Maintenance: mirror WizardOS 0.3.918 onto latest (release train)
- wizard-app-manager#1790 [maintenance] Maintenance: mirror WizardOS 0.3.919 onto latest (release train)
- wizard-app-manager#1791 [maintenance] Maintenance: mirror WizardOS 0.3.920 onto latest (release train)
- wizard-app-manager#1792 [maintenance] Maintenance: mirror WizardOS 0.3.921 onto latest (release train)
- wizard-app-manager#1793 [maintenance] Maintenance: mirror WizardOS 0.3.922 onto latest (release train)
- wizard-app-manager#1794 [maintenance] Maintenance: mirror WizardOS 0.3.923 onto latest (release train)
- wizard-app-manager#1795 [maintenance] Maintenance: mirror WizardOS 0.3.924 onto latest (release train)
- wizard-app-manager#1796 [maintenance] Maintenance: mirror WizardOS 0.3.925 onto latest (release train)
- wizard-app-manager#1797 [maintenance] Maintenance: mirror WizardOS 0.3.926 onto latest (release train)
- wizard-app-manager#1798 [maintenance] Maintenance: mirror WizardOS 0.3.927 onto latest (release train)
- wizard-app-manager#1799 [maintenance] Maintenance: mirror WizardOS 0.3.928 onto latest (release train)
- wizard-app-manager#1800 [maintenance] Maintenance: mirror WizardOS 0.3.929 onto latest (release train)
- wizard-app-manager#1801 [fix] Recommended fix: a private agent no longer makes the whole backup fail
- wizard-app-manager#1802 [maintenance] Maintenance: mirror WizardOS 0.3.930 onto latest (release train)
- wizard-app-manager#1804 [fix] Recommended fix: default app copies run again after Browser moved repo (#1803)
- wizard-app-manager#1805 [maintenance] Maintenance: mirror WizardOS 0.3.931 onto latest (release train)
- wizard-app-manager#1806 [maintenance] Maintenance: mirror WizardOS 0.3.932 onto latest (release train)
- wizard-app-manager#1807 [maintenance] Maintenance: mirror WizardOS 0.3.933 onto latest (release train)
- wizard-app-manager#1808 [maintenance] Maintenance: mirror WizardOS 0.3.934 onto latest (release train)
- wizard-app-manager#1809 [maintenance] Maintenance: mirror WizardOS 0.3.935 onto latest (release train)
- wizard-app-manager#1810 [maintenance] Maintenance: mirror WizardOS 0.3.936 onto latest (release train)
- wizard-app-manager#1811 [fix] Recommended fix: boxes installed before 25 October can update WizardOS again (Browser's old install record)
- wizard-app-manager#1812 [maintenance] Maintenance: mirror WizardOS 0.3.937 onto latest (release train)
- wizard-app-manager#1813 [maintenance] Maintenance: mirror WizardOS 0.3.938 onto latest (release train)
- wizard-app-manager#1814 [maintenance] Maintenance: mirror WizardOS 0.3.939 onto latest (release train)
- wizard-app-manager#1815 [maintenance] Maintenance: mirror WizardOS 0.3.940 onto latest (release train)
- wizard-app-manager#1816 [maintenance] Maintenance: mirror WizardOS 0.3.941 onto latest (release train)
- wizard-app-manager#1818 [maintenance] Maintenance: mirror WizardOS 0.3.942 onto latest (release train)
- wizard-app-manager#1819 [maintenance] Maintenance: mirror WizardOS 0.3.943 onto latest (release train)
- wizard-app-manager#1820 [maintenance] Maintenance: mirror WizardOS 0.3.944 onto latest (release train)
- wizard-app-manager#1821 [fix] Recommended fix: a build of an app you already have previews next to it, and agent builds install on stock Runtipi
- wizard-app-manager#1822 [maintenance] Maintenance: mirror WizardOS 0.3.945 onto latest (release train)
- wizard-app-manager#1824 [fix] Recommended fix: wam build-link accepts a changed copy of an app we ship
- wizard-app-manager#1825 [maintenance] Maintenance: mirror WizardOS 0.3.946 onto latest (release train)
- wizard-app-manager#1826 [maintenance] Maintenance: mirror WizardOS 0.3.947 onto latest (release train)
- wizard-app-manager#1829 [feature] Strong suggestion: the owner door approves scheduled app checks
- wizard-app-manager#1830 [fix] Recommended fix: a long backup cleanup is no longer cut off, and a stopped run never locks the next one out
- wizard-app-manager#1831 [maintenance] Maintenance: mirror WizardOS 0.3.948 onto latest (release train)
- wizard-app-manager#1833 [fix] Recommended fix: restarting the Agent Service keeps its app keys working on stock Runtipi
- wizard-app-manager#1834 [maintenance] Maintenance: mirror WizardOS 0.3.949 onto latest (release train)
- wizard-app-manager#1836 [maintenance] Maintenance: mirror WizardOS 0.3.950 onto latest (release train)
- wizard-app-manager#1837 [fix] Recommended fix: a backup no longer fails when a database's helper file disappears while it starts
- wizard-app-manager#1838 [feature] Strong suggestion: app checks are read with GET through the owner door
- wizard-app-manager#1840 [maintenance] Maintenance: mirror WizardOS 0.3.951 onto latest (release train)
- wizard-app-manager#1841 [maintenance] Maintenance: mirror WizardOS 0.3.952 onto latest (release train)
- wizard-app-manager#1842 [fix] Recommended fix: switching an alongside box to standard works on rootless Docker
- wizard-app-manager#1843 [maintenance] Maintenance: mirror WizardOS 0.3.953 onto latest (release train)
- wizard-app-manager#1844 [maintenance] Maintenance: mirror WizardOS 0.3.954 onto latest (release train)
- wizard-app-manager#1845 [maintenance] Maintenance: mirror WizardOS 0.3.955 onto latest (release train)
- wizard-app-manager#1847 [maintenance] Maintenance: mirror WizardOS 0.3.956 onto latest (release train)
- wizard-app-manager#1848 [fix] Recommended fix: backup undo is no longer disturbed by the network watch
- wizard-app-manager#1850 [fix] Recommended fix: backup undo brings back the data of an app you had removed
- wizard-app-manager#1851 [maintenance] Maintenance: mirror WizardOS 0.3.957 onto latest (release train)
- wizard-app-manager#1855 [fix] Recommended fix: switching an alongside box to standard no longer copies every app's data
- wizard-app-manager#1856 [maintenance] Maintenance: mirror WizardOS 0.3.958 onto latest (release train)
- wizard-app-manager#1857 [fix] Recommended fix: rootless Docker boxes can create extra and private agents
- wizard-app-manager#1859 [maintenance] Maintenance: mirror WizardOS 0.3.959 onto latest (release train)
- wizard-app-manager#1860 [fix] Recommended fix: a restored nightly backup turns messaging and jobs back on
- wizard-app-manager#1861 [fix] Recommended fix: a backup undo that failed once can be finished
- wizard-app-manager#1862 [maintenance] Maintenance: mirror WizardOS 0.3.960 onto latest (release train)
- wizard-app-manager#1863 [maintenance] Maintenance: mirror WizardOS 0.3.961 onto latest (release train)
- wizard-app-manager#1864 [maintenance] Maintenance: mirror WizardOS 0.3.962 onto latest (release train)
- wizard-app-manager#1865 [maintenance] Maintenance: mirror WizardOS 0.3.963 onto latest (release train)
- wizard-app-manager#1867 [fix] Recommended fix: extra agents work on rootless Docker with the docker command only in ~/bin
- wizard-app-manager#1868 [maintenance] Maintenance: mirror WizardOS 0.3.964 onto latest (release train)
- wizard-app-manager#1870 [maintenance] Maintenance: mirror WizardOS 0.3.965 onto latest (release train)
- wizard-app-manager#1871 [fix] Recommended fix: a fresh Messenger no longer reads stopped because of its finished setup job (#1869)
- wizard-app-manager#1872 [maintenance] Maintenance: mirror WizardOS 0.3.966 onto latest (release train)
- wizard-app-manager#1873 [maintenance] Maintenance: mirror WizardOS 0.3.967 onto latest (release train)
- wizard-app-manager#1874 [maintenance] Maintenance: mirror WizardOS 0.3.968 onto latest (release train)
- wizard-app-manager#1875 [maintenance] Maintenance: mirror WizardOS 0.3.969 onto latest (release train)
- wizard-app-manager#1876 [maintenance] Maintenance: mirror WizardOS 0.3.970 onto latest (release train)
- wizard-app-manager#1877 [maintenance] Maintenance: mirror WizardOS 0.3.971 onto latest (release train)
- wizard-app-manager#1878 [maintenance] Maintenance: mirror WizardOS 0.3.972 onto latest (release train)
- wizard-app-manager#1879 [maintenance] Maintenance: mirror WizardOS 0.3.973 onto latest (release train)
- wizard-app-manager#1880 [fix] Recommended fix: an app whose private route got lost opens again by itself
- wizard-app-manager#1881 [maintenance] Maintenance: mirror WizardOS 0.3.974 onto latest (release train)
- wizard-app-manager#1882 [maintenance] Maintenance: mirror WizardOS 0.3.975 onto latest (release train)
- wizard-app-manager#1883 [maintenance] Maintenance: mirror WizardOS 0.3.976 onto latest (release train)
- wizard-app-manager#1884 [maintenance] Maintenance: mirror WizardOS 0.3.977 onto latest (release train)
- wizard-app-manager#1885 [maintenance] Maintenance: mirror WizardOS 0.3.978 onto latest (release train)
- wizard-app-manager#1886 [maintenance] Maintenance: mirror WizardOS 0.3.979 onto latest (release train)
- wizard-app-manager#1888 [feature] Strong suggestion: free caches and warn the owner before the disk fills (switch wizard/disk-space, off)
- wizard-app-manager#1889 [maintenance] Maintenance: mirror WizardOS 0.3.980 onto latest (release train)
- wizard-app-manager#1890 [maintenance] Maintenance: mirror WizardOS 0.3.981 onto latest (release train)
- wizard-app-manager#1891 [maintenance] Maintenance: mirror WizardOS 0.3.982 onto latest (release train)
- wizard-app-manager#1892 [maintenance] Maintenance: mirror WizardOS 0.3.983 onto latest (release train)
- wizard-app-manager#1893 [maintenance] Maintenance: mirror WizardOS 0.3.984 onto latest (release train)
- wizard-app-manager#1894 [maintenance] Maintenance: mirror WizardOS 0.3.985 onto latest (release train)
- wizard-app-manager#1895 [maintenance] Maintenance: mirror WizardOS 0.3.986 onto latest (release train)
- wizard-app-manager#1896 [maintenance] Maintenance: mirror WizardOS 0.3.987 onto latest (release train)
- wizard-app-manager#1897 [maintenance] Maintenance: mirror WizardOS 0.3.988 onto latest (release train)
- wizard-app-manager#1898 [feature] Strong suggestion: check an app's listing the same way wizard-os does
- wizard-app-manager#1899 [fix] Recommended fix: the Agent Service learns the owner's phones from the host's Tailscale
- wizard-app-manager#1900 [maintenance] Maintenance: mirror WizardOS 0.3.989 onto latest (release train)
- wizard-app-manager#1901 [maintenance] Maintenance: mirror WizardOS 0.3.990 onto latest (release train)
- wizard-app-manager#1902 [maintenance] Maintenance: mirror WizardOS 0.3.991 onto latest (release train)
- wizard-app-manager#1903 [maintenance] Maintenance: mirror WizardOS 0.3.992 onto latest (release train)
- wizard-app-manager#1904 [maintenance] Maintenance: mirror WizardOS 0.3.993 onto latest (release train)
- wizard-app-manager#1905 [maintenance] Maintenance: mirror WizardOS 0.3.994 onto latest (release train)
- wizard-app-manager#1906 [maintenance] Maintenance: mirror WizardOS 0.3.995 onto latest (release train)
- wizard-app-manager#1907 [maintenance] Maintenance: mirror WizardOS 0.3.996 onto latest (release train)
- wizard-app-manager#1908 [maintenance] Maintenance: mirror WizardOS 0.3.997 onto latest (release train)
- wizard-app-manager#1909 [maintenance] Maintenance: mirror WizardOS 0.3.998 onto latest (release train)
- wizard-app-manager#1910 [maintenance] Maintenance: mirror WizardOS 0.3.999 onto latest (release train)
- wizard-app-manager#1911 [maintenance] Maintenance: mirror WizardOS 0.3.1000 onto latest (release train)
- wizard-app-manager#1912 [maintenance] Maintenance: mirror WizardOS 0.3.1001 onto latest (release train)
- wizard-app-manager#1913 [maintenance] Maintenance: mirror WizardOS 0.3.1002 onto latest (release train)
- wizard-app-manager#1914 [maintenance] Maintenance: mirror WizardOS 0.3.1003 onto latest (release train)
- wizard-app-manager#1924 [fix] Recommended fix: wam agent-runtime says how to replace a hand-installed helper
- wizard-app-manager#1925 [maintenance] Maintenance: mirror WizardOS 0.3.1004 onto latest (release train)
- wizard-app-manager#1926 [fix] Recommended fix: every app gets the owner's one time zone
- wizard-app-manager#1927 [maintenance] Maintenance: mirror WizardOS 0.3.1005 onto latest (release train)
- wizard-app-manager#1928 [fix] Recommended fix: Hermes lock moves to v0.23.6-wizard3, so Claude safety refusals show as refusals
- wizard-app-manager#1929 [maintenance] Maintenance: mirror WizardOS 0.3.1006 onto latest (release train)
- wizard-app-manager#1930 [fix] Recommended fix: leaving or joining alongside mode no longer stops at a file with group root (#1916)
- wizard-app-manager#1931 [maintenance] Maintenance: mirror WizardOS 0.3.1007 onto latest (release train)
- wizard-app-manager#1932 [maintenance] Maintenance: mirror WizardOS 0.3.1008 onto latest (release train)
- wizard-app-manager#1933 [fix] Recommended fix: leaving alongside mode installs the agent runtime helper (#1917)
- wizard-app-manager#1934 [maintenance] Maintenance: mirror WizardOS 0.3.1009 onto latest (release train)
- wizard-app-manager#1935 [maintenance] Maintenance: mirror WizardOS 0.3.1010 onto latest (release train)
- wizard-app-manager#1936 [maintenance] Maintenance: mirror WizardOS 0.3.1011 onto latest (release train)
- wizard-app-manager#1937 [fix] Recommended fix: PDFs and other files sent in chat open in the main agent
- wizard-app-manager#1938 [maintenance] Maintenance: mirror WizardOS 0.3.1012 onto latest (release train)
- wizard-app-manager#1939 [maintenance] Maintenance: mirror WizardOS 0.3.1013 onto latest (release train)
- wizard-troubleshooter#79 [feature] Strong suggestion: the guardian tells you once when an installed app keeps crashing (app-crash-alerts switch, off)
- wizard-troubleshooter#80 [fix] Recommended fix: crash alerts forget the old crash loop after a recovery (app-crash-alerts switch, off)
- wizard-troubleshooter#81 [feature] Crash alerts are on for everyone: app-crash-alerts switch removed
- wizard-setup#22 [feature] Setup: Robert's onboarding redesign (name, Connect your AI, Getting ready)
- wizard-setup#23 [feature] Setup: no '<name> is awake' card, straight into the first chat (Robert)
- default app agent: hermes-agent d347a81b 0.23.6-wizard2 -> hermes-agent 43783c72 0.23.6-wizard3
- default app browser: browser 4c313284 155.0.8059.40 -> browser 3a347778 155.0.8059.46

## Evidence

## Installed upgrade 0.3.887 → 0.3.1017 on a disposable KVM guest

**Result: PASSED** (20261231T222434Z → 20261231T225652Z UTC)

**Rig.** Disposable KVM guest on oscar-main (Ubuntu 24.04 cloud image overlay, 4 vCPU, 8 GB, user-mode NAT, loopback-only SSH). Root stock Hermes (Hermes Agent v1.1.2 (2026.9.24) · stable · local d8778557d325) from the official installer (`--skip-setup`) + `hermes gateway install`; Tailscale joined to a local headscale with a pre-auth key (stands in for the owner's approval); a test-only `tailscale` wrapper simulates HTTPS turned on. Headscale has no Serve, so installs end box-only. Nothing ran on a real box. Upgrade release base: public mirror. os.sh sha256 `66795ca0d0026db5…`.

- Install 0.3.887 (public command, agent-run, `WIZARD_STRICT=1`, For everyone channel): done in 1240 s; release.json 0.3.887 pinned.
- Upgrade to 0.3.1017: done in 474 s; release.json 0.3.1017 pinned, 27 checks, 0 failed.
- Hermes config.yaml/.env/SOUL.md: identical (config.yaml `cc5927b8…`, .env `74135778…`, SOUL.md `36c1f5a2…`).
- After: Hermes API /health 200, gateway active, shell 302, `wizard doctor` FAIL 0, `wam doctor` FAIL 0.
- Maintenance helper: root before, root after.

<details><summary>Containers after the upgrade</summary>

```
browser_wizardapps-browser-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-31T22:51:39.907182971Z
browser_wizardapps-browser-engine-1 sha256:0dc9356ce1428962cddcf938dab712a8c56de79adc326f9138298f13df440071 2026-12-31T22:51:38.850024983Z
browser_wizardapps-browser-handoff-1 sha256:cd1396e073762a1aed176b8e3c948295a91f39316ecdc8aad10ba2ebe98e51db 2026-12-31T22:51:38.852010633Z
browser_wizardapps-browser-reader-1 sha256:7bad38dd280b964796db17355d403acea4794af9bfc060db0165ccbac7df3605 2026-12-31T22:51:39.174389349Z
connected-accounts_wizardapps-google-broker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-31T22:34:55.483162933Z
connected-accounts_wizardapps-media-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-31T22:34:53.359939628Z
connected-accounts_wizardapps-private-worker-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-31T22:34:53.402412458Z
connected-accounts_wizardapps-wizard-connectors-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-31T22:34:53.380712952Z
connected-accounts_wizardapps-wizard-connectors-calendar-1 sha256:d056de1c644922c2c986fd9708ba59c10531638d84c7d6e0212572c18a0331c8 2026-12-31T22:34:53.416443103Z
contacts_wizardapps-contacts-1 sha256:3ed2b2d6f92e4b4fce1ae0ea0e6759f05799626387ec288962e947565ab7d3dc 2026-12-31T22:36:26.582698483Z
files_wizardapps-files-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-31T22:29:23.261958039Z
files_wizardapps-files-engine-1 sha256:a469ea076d4a1b4b1d86a41d130f2f536cd9da996a2b1fb39c0d7635f9d89b9a 2026-12-31T22:29:23.054628829Z
messenger_wizardapps-call-auth-1 sha256:122fdd7db910251ece49396a237243dddc8571941fa5fbc8da2b734a9a4dec74 2026-12-31T22:47:47.079743885Z
messenger_wizardapps-call-tunnel-1 sha256:122fdd7db910251ece49396a237243dddc8571941fa5fbc8da2b734a9a4dec74 2026-12-31T22:47:47.03428025Z
messenger_wizardapps-dots-1 sha256:ef02327c496a707e7aea242cc012673708a70b56664948f6c8352c75850cc326 2026-12-31T22:48:07.737285523Z
messenger_wizardapps-facebook-1 sha256:ddb17fb65f52e2166ed73643f47b95a4638521150f7434087f4e0423680b0b1e 2026-12-31T22:48:07.727162783Z
messenger_wizardapps-gmessages-1 sha256:afeca2d14a01fac919c8fb94b04bf812db78e29425ceafe042508d7aea9e50a8 2026-12-31T22:48:07.669376846Z
messenger_wizardapps-instagram-1 sha256:c1a5a0d4bd54cfb77d2f6dcd2924f0028118bc1e4b3f4f75158a5519c66dde0c 2026-12-31T22:48:07.671121123Z
messenger_wizardapps-line-1 sha256:3b7945b08b8ffb0f2560256ab47eb689e7636f7959315585a5eb6ba13005de06 2026-12-31T22:48:07.734200585Z
messenger_wizardapps-linkedin-1 sha256:db88d8c2c4a0397d00777f856771a7d3174ee4ec0436a1fd5f56330cb91cb6b0 2026-12-31T22:48:07.653354952Z
messenger_wizardapps-livekit-1 sha256:25cd902de7cacbd5f1f779f6a6ac1eae20ba8f56b0935934ce6b0ab80d1e3d20 2026-12-31T22:47:47.037683033Z
messenger_wizardapps-matrix-1 sha256:2cdc84f1de4687af89e4b7b1fe7b5f93e0ee7913243b63f79b05319cb6a8f525 2026-12-31T22:47:49.608962919Z
messenger_wizardapps-messenger-1 sha256:122fdd7db910251ece49396a237243dddc8571941fa5fbc8da2b734a9a4dec74 2026-12-31T22:47:51.117511824Z
messenger_wizardapps-postgres-1 sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73 2026-12-31T22:47:47.087532596Z
messenger_wizardapps-signal-1 sha256:39afa721aa69472b2e91c75bd7d81a739e47f7e480fc0ff5ac8247af28eb2d0a 2026-12-31T22:48:07.743865407Z
messenger_wizardapps-signin-browser-1 sha256:11ffb8c2c1d53c42ec178dbc1ca6f710863043311dc16f3b375cc67d857010f5 2026-12-31T22:47:46.179219445Z
messenger_wizardapps-slack-1 sha256:167df19c4fdd62077f4acc475f0cd9111dfbb5ae4bcf961fffb3a4d0c9df219e 2026-12-31T22:48:07.745874018Z
messenger_wizardapps-telegram-1 sha256:309cab5d413116b091a0791585bd8bcea559e4ccbcb9194195bd1fa5560b915f 2026-12-31T22:48:07.665396572Z
messenger_wizardapps-translation-1 sha256:122fdd7db910251ece49396a237243dddc8571941fa5fbc8da2b734a9a4dec74 2026-12-31T22:47:47.031024419Z
messenger_wizardapps-twitter-1 sha256:7f70378b4bd00530f790c9282ff844cefd7900be955c998012b30ebbebc158cd 2026-12-31T22:48:07.635208821Z
messenger_wizardapps-whatsapp-1 sha256:c807054cb015d0f5c90d20d85aac216d062b4a6f4ae834b931fd5e7f03e27391 2026-12-31T22:48:07.715718756Z
notifications_wizardapps-notifications-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-31T22:31:34.566523047Z
notifications_wizardapps-notifications-engine-1 sha256:4c599cf0818965782f93f652bd843e92714992e84d6b88ad17713dc0951cda1f 2026-12-31T22:31:34.893431775Z
runtipi sha256:4ef1c4aa3b0faa355ff0960c5d3bb8c8471fd6d40530bac8e70ab3a9205ccb9a 2026-12-31T22:47:00.943895222Z
runtipi-db sha256:c0e9c0e9bac7e4c1834b698217a03ee5c708de30d313c84a506972de0e24b059 2026-12-31T22:25:56.117686449Z
runtipi-queue sha256:8080b109cf21c965a4bc0015e93b1b64c07f435b1586a959990f7de742934b43 2026-12-31T22:25:56.317688769Z
runtipi-reverse-proxy sha256:4cda3393930dceff030e144b46260e96e1337c9cfaa4fed81c90cb8f4d498f57 2026-12-31T22:26:11.540543013Z
runtipi-wizard-release-index-1 sha256:4ef1c4aa3b0faa355ff0960c5d3bb8c8471fd6d40530bac8e70ab3a9205ccb9a 2026-12-31T22:46:56.785269404Z
secret-drop_wizardapps-secret-drop-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-31T22:31:16.303696423Z
secret-drop_wizardapps-secret-drop-engine-1 sha256:29ebc6a7846e6036afc471dc6ddcee31a9cac3a0ce8f00d59cd1186c80c03302 2026-12-31T22:31:16.084721118Z
transcriber_wizardapps-transcriber-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-31T22:29:08.483523555Z
transcriber_wizardapps-transcriber-engine-1 sha256:2163775b6df5e451a71200e8f675fed68dbd8ab184fc604453d549e486f22fd2 2026-12-31T22:29:08.26918481Z
wizard-agent-service_wizardapps-wizard-agent-service-1 sha256:5094e53e856133fb0661ceb2fe8f84d7227a5c23d64c13192d460753c4cea9f0 2026-12-31T22:50:57.318962607Z
wizard-calendar_wizardapps-wizard-calendar-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-31T22:36:18.746488669Z
wizard-calendar_wizardapps-wizard-calendar-dav-1 sha256:c74545ef669a3166646ec13438a31b5d0bfff198d8ba7ecd214c0a5f40f03fb4 2026-12-31T22:36:18.751103382Z
wizard-chatgpt_wizardapps-wizard-chatgpt-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-31T22:47:24.141788158Z
wizard-chatgpt_wizardapps-wizard-chatgpt-engine-1 sha256:ccf95ad740e5089dc6a0647fa76a48b099eccad06fdd142ee36995bd48dd633a 2026-12-31T22:47:23.587258458Z
wizard-claude_wizardapps-wizard-claude-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-31T22:30:46.520679864Z
wizard-claude_wizardapps-wizard-claude-engine-1 sha256:bb4812461d21852967e3d89187c66c89e8c45a82878dbf81ad6972d7eef83ee1 2026-12-31T22:30:46.27687802Z
wizard-connection-router_wizardapps-wizard-connection-router-1 sha256:71e9721efc3904c76862b83613d6e88a1c5edff26432152f3727073fde417ecf 2026-12-31T22:32:31.64368189Z
wizard-google_wizardapps-wizard-google-1 sha256:5a2ad95fa36bb7dbb949fa8e2df3223c7824c2e6b5955719134be5b342202172 2026-12-31T22:35:00.748768421Z
wizard-microsoft_wizardapps-wizard-microsoft-1 sha256:1b668429b3511ab407d8e00648891631b0b1a4d7e15e3ca70f38ab5b91ad4ab4 2026-12-31T22:35:22.97250947Z
wizard-tinfoil_wizardapps-wizard-tinfoil-1 sha256:1c4692cbc8e610fdb37e52fa24e0d2544e46ed316c1cfe6ff7e0d649e28177a8 2026-12-31T22:33:31.133780725Z
wizard-ux_wizardapps-wizard-ux-1 sha256:fa31d6227c59bd0ed5b09f6e1b4b904d084b28425307ae7fc2c143e15346fb81 2026-12-31T22:50:36.837324807Z
wizard-voice-service_wizardapps-wizard-voice-service-1 sha256:a279274949c03bd8fe244f083f727e41f51d7040e58a48288089621f5ab27e89 2026-12-31T22:32:10.474015874Z
```
</details>
