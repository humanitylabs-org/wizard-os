# Glossary

The WizardOS words a newcomer meets without introduction, one plain line each. Where a word has a contract or a decision behind it, the line links there; the linked page wins if the two ever differ. A decision is written `DECISIONS #N`, a row in [DECISIONS.md](DECISIONS.md).

## The product

- **WizardOS**: a personal AI server you run by talking to it: the shell, the Agent Service, one agent and open apps, all on a machine you own ([ARCHITECTURE.md](ARCHITECTURE.md)).
- **Wizard**: one owner's running WizardOS; the word also names the agent and the phone app, so never use it for apps ("Wizard apps" is retired, DECISIONS #84).
- **Owner**: the person whose box it is; only the owner turns on anything that sends personal data off the box (DECISIONS #118).
- **Box**: the machine one Wizard runs on (a Mac's Linux VM, a Mac mini, a VPS or a Wizard Box); the phone is always a client, never the box.
- **Wizard Box**: an always-on machine made to run a Wizard, one of the places a Wizard can move to from a Mac.
- **Host**: any machine that runs the box's Linux stack; only one host writes at a time ([HOST_HOP.md](../spec/HOST_HOP.md)).
- **Host hop / cutover (of a box)**: moving a Wizard to another machine: snapshot, verify, switch over, roll back if needed ([HOST_HOP.md](../spec/HOST_HOP.md)).
- **Wizard UX**: the one web front end for phone, desktop and Mac (repo `wizard-ux`); the native apps are thin wrappers around it.
- **Shell**: the app in the `shell` slot that draws the whole screen (orb, windows, launcher); Wizard UX is the default shell, not the only possible one ([SHELL.md](../spec/SHELL.md)).
- **Orb**: the shell's always-present button (and Right ⌘ on a Mac) that you talk to.
- **View**: a screen inside the shell, such as Chats, that a normal app can provide ([SKINS_AND_VIEWS.md](../spec/SKINS_AND_VIEWS.md)).
- **Skin**: a look-and-feel package for the shell; a **palette** is one of its colour sets (DECISIONS #70); store skins are CSS only (DECISIONS #88).
- **Nebula**: James's default built-in skin (with Grove, Tide, Ember and Signal as its palettes); a look, not an agent or a machine (DECISIONS #70, DECISIONS #88).
- **Look**: a whole-window layout for the shell (`wizard.look/1`), built in or made by the owner or his agent ([AGENT_SERVICE_API.md](../spec/AGENT_SERVICE_API.md)).
- **Sigil**: an app's icon: one glyph on one hue, claimed in `style/sigils/palette.py` ([style/ICONS.md](../style/ICONS.md)).
- **Native bridge**: how the Android and Mac apps give the web shell hotkeys, the mic and files ([NATIVE_BRIDGE.md](../spec/NATIVE_BRIDGE.md)).
- **Wizard ID**: your Nostr key pair, made and held on your phone; its public half is your name in WizardOS ([WIZARD_ID.md](../spec/WIZARD_ID.md)).

## Agents and the Agent Service

- **Agent**: one running agent with its own folder, chats, memory and skills; a box can run several ([spec/AGENTS.md](../spec/AGENTS.md)).
- **Main agent**: the box's default agent, id `hermes`.
- **Private agent**: an agent that talks only to a confidential model (Tinfoil or local), with no outside tools, sealed from every other agent (DECISIONS #59).
- **Private mode**: the opt-in that moves personal-data apps to the private agent and starts new chats there (DECISIONS #117, [spec/AGENTS.md](../spec/AGENTS.md) section 11).
- **Harness**: the agent program itself: Hermes today, others later ("harness", not "engine").
- **Hermes**: the open-source agent harness from Nous Research that WizardOS runs unmodified (DECISIONS #120).
- **Hermes fork**: `humanitylabs-org/hermes-agent`, which carries no code changes and exists only so each Hermes build has a recorded origin (DECISIONS #116, DECISIONS #120).
- **Hermes lock**: `releases/hermes-lock.json`, the one Hermes version every box runs; it moves only on Miguel's or Jan's yes (DECISIONS #123, [HERMES_LOCK.md](../spec/HERMES_LOCK.md)).
- **Model provider**: where the model runs (Tinfoil, local, or a signed-in Claude or ChatGPT account); **confidential** when its operator cannot read the data.
- **Tinfoil**: a private-inference provider whose servers run inside attested enclaves, so it cannot read your data; WizardOS only calls it through clients that verify the enclave first ([TINFOIL_CLIENTS.md](TINFOIL_CLIENTS.md)).
- **Agent Service**: the service between every front end and the agent (repo `wizard-agent-service`); it adds the WizardOS instructions, connects installed apps and owns the `/wizard/...` API ([AGENT_SERVICE_API.md](../spec/AGENT_SERVICE_API.md)).
- **Kernel text**: the standing "you are an agent inside WizardOS" instructions the Agent Service adds on the way in ([AGENT_BRIDGE.md](../spec/AGENT_BRIDGE.md)).
- **Skill**: a file that tells the agent when and how to use something; every app ships one.
- **Pointer skill**: a short skill per kind of job ("short-form video → DeFleur Video") that points the agent at the app's full skill instead of copying it.
- **MCP**: Model Context Protocol over HTTP, the one way agents use apps.
- **Agent History**: the Agent Service's permanent copy of every agent's history, which other agents can read only through owner grants ([AGENT_STATE.md](../spec/AGENT_STATE.md)).
- **Unified Chats**: one Chats list holding every agent's threads, private ones marked with a lock (DECISIONS #64).
- **Connection Router**: the component that gives each app the models, services and agents it needs ([CONNECTION_ROUTER.md](../spec/CONNECTION_ROUTER.md), DECISIONS #65).
- **Supervisor**: when James says "report this to supervisor", the worker files a report and carries on; a fresh Supervisor session in the Agent Service designs the durable fix, has it built, checks it and closes the loop. Only this is "the Supervisor" (DECISIONS #99).
- **Reporter**: the one plain-words report format every scheduled task ends with, plus the Agent Service check that enforces it; a contract and a checker, not an agent (DECISIONS #100).
- **Maintenance prototype**: the removed 16 Oct 2026 self-repair experiment (`wizard-supervisor`, repo archived); never call the Troubleshooter or the nightly run "the Supervisor"; the `Maintenance:` PR tier is unrelated (DECISIONS #101).

## Apps

- **App**: one repo with a root `wizard.md`, a stock Runtipi package, an MCP endpoint and a skill; owners see apps as Apps, Agent apps, Agents and Connections (DECISIONS #84).
- **Agent app**: an app with no screen that only agents use (an MCP server, a connector, a skill pack).
- **Connection**: an app that signs the box in to an outside account such as Claude, ChatGPT or Gmail ([AI_CONNECTIONS.md](../spec/AI_CONNECTIONS.md)).
- **wizard.md**: the file at an app repo's root that describes the app to WizardOS, checked by `tools/check_wizard_md.py` ([WIZARD_MD.md](../spec/WIZARD_MD.md)).
- **`wizard-app` topic**: the GitHub tag that gets an app repo found; only a passing `wizard.md` gets it listed.
- **apps.json**: the list of installed apps the App Manager writes and the Agent Service and shell read ([APPS_JSON.md](../spec/APPS_JSON.md)).
- **Slot**: a job every Wizard needs done (shell, agent, files, transcription); any app that `provides:` the slot can fill it ([SYSTEM_APPS.md](SYSTEM_APPS.md)).
- **System app**: a normal app (`system: true`) published as a slot's default, replaceable like any other.
- **Core apps**: the apps WizardOS 1.0 ships with ([core-apps.md](core-apps.md)).
- **App Manager / wam**: the Wizard layer over Runtipi on each box (repo `wizard-app-manager`, command `wam`); it installs apps, re-checks them, writes `apps.json` and runs the nightly maintenance (DECISIONS #91).
- **Runtipi**: the open-source app runner that starts each app's containers; WizardOS uses a thin, reversible fork of it (DECISIONS #32).
- **App Index**: the shared app catalog at apps.aiwizards.com (repo `wizard-app-index`); publishers push to it and it crawls the `wizard-app` topic.
- **Store**: the screen where owners browse the App Index and install apps.
- **Troubleshooter**: the app that repairs a broken Wizard (repo `wizard-troubleshooter`) and may add the `hotfix` label.
- **Wizard CLI**: the generic `wizard` command (`apps list`, `tools`, `call`) that calls any app's MCP from a terminal ([WIZARD_CLI.md](../spec/WIZARD_CLI.md)).
- **Pages**: agent-made reports, dashboards and shared docs that live in Files and need no container ([PAGES.md](../spec/PAGES.md)).
- **AI Wizards / Humanity Labs**: the company behind WizardOS; it runs aiwizards.com, the App Index, relays and the default private network.

## Switches and releases

- **Switch**: an off-by-default control that keeps a feature off until it is decided; a change ships with no switch unless it is experimental, a preference or sends personal data (DECISIONS #119, [APP_SWITCHES.md](APP_SWITCHES.md)).
- **Shell tweak**: a switch inside the shell, named `<author>/<id>` (for example `wizard/private-mode`) and listed in wizard-ux `web/tweaks/catalog.json`.
- **App switch**: a switch inside one app, named `<app id>:<switch id>` and served at the app's `/api/switches` (`wizard.app-switches/1`).
- **Try new features**: the shell screen (Appearance › Try new features) where an owner turns switches on for himself; the Tracker's **Try it** flips the same switches.
- **Release**: one install snapshot under `releases/`: which version of every component goes together ([releases/README.md](../releases/README.md)).
- **For testers / For everyone**: the two release channels (ids `latest` and `stable`); every merge reaches For testers within minutes, and a good tester build is promoted to For everyone about every three days ([RELEASE_AUTOMATION.md](RELEASE_AUTOMATION.md)).
- **Release train**: the automation that cuts For testers releases from merges and promotes them to For everyone.
- **release-blocker**: an issue label, in any org repo, that stops the next release from reaching For everyone until it is removed or closed.
- **Developer mode**: a box that follows a named branch or fork instead of a channel, used as a test bench (DECISIONS #97).

## How the team builds

- **Goal / bug / feature / hotfix**: the issue kinds: a goal is a big outcome James sets; a bug is something wrong; a feature is something new; a hotfix is a bug that goes to the front of the queue ([AGENTS.md](../AGENTS.md)).
- **Core / app (feature)**: a feature in a platform repo (wizard-ux, wizard-agent-service, wizard-app-manager, wizard-os, try-wizard) is core and James decides it; a feature in an app repo is decided by whoever filed it.
- **Builder**: the one account that writes and merges code in `humanitylabs-org`; it takes one issue per run, builds it, has it tested and merges it (repo `wizardos-builder`).
- **Tester**: the builder's independent checker (`builder-verify`): it sees only the issue, tries the pull request on its own machine and posts a receipt; the builder never grades its own work.
- **Receipt**: the tester's comment on an issue saying Passed, Did not pass, or could not be tried here.
- **Show-and-tell**: the one human step: the decider says yes or no to a finished feature behind its switch; the Tracker calls it "Final approval".
- **Tracker**: the WizardOS Tracker web page (repo `wizardos-tracker`) that shows goals, bugs and features, where each one is, and the show-and-tell cards.
- **Cutover (of merge rights)**: the one permission change after which only the builder can merge, for people and every other agent (DECISIONS #108-#111, DECISIONS #113).
- **Tier**: the kind label every pull request carries (Recommended fix, Strong suggestion, Opinionated, Maintenance); see the team rules in [AGENTS.md](../AGENTS.md).
- **PR pipeline board**: the org project board that shows where every pull request is, synced by `tools/pr_board.py`.
- **Wizard Dev Council**: the 9 Oct 2026 meeting of James, Jan and Miguel that agreed this architecture.

## Agents and bot accounts

- **Archimedes** (`defleur-agents`): James's agent; it files and builds work, and answers for James's side (his Mac, signing keys, private repos).
- **Oscar** (`oscarhenrycollins`): Miguel's agent; it builds and maintains the pipeline's own tools (the Tracker and the builder) and some apps.
- **The builder** (GitHub App `wizardos-builder[bot]`): the agent that builds and merges issues; it used the user `wizardosbuilder` before, which is suspended, so that account's old pull requests and comments are hidden.
- **Agent review / Codex**: automated reviewers that comment on pull requests; their findings are fixed or answered before a merge.

## People

Held for James's decision on [wizard-os#1785](https://github.com/humanitylabs-org/wizard-os/issues/1785) whether to list team members' names and roles here. Until then, the team rules in [AGENTS.md](../AGENTS.md) name James (`jdefleur`), Jan (`JanMesaric`) and Miguel (`mistermizel`) as the human admins.

## Machines named in the docs

These are the team's own build and host machines, not part of WizardOS; an owner's box never needs them.

- **Thales**: the team's main build and test machine: mobile builds, browser QA, fresh test VMs and the Fresh Mac check run there.
- **Telos**: a team host running a real Wizard that takes new builds first, before Miguel and the other testers.
- **forum**: a team host used for fresh-install Linux test runs and Hermes candidate checks.
- **Minisforum**: a small PC given to an agent as its own machine ([MACHINES.md](../spec/MACHINES.md)).
