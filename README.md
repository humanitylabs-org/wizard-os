# wizard-os

**WizardOS is a personal AI server you run by talking to it.** It pairs the Wizard shell (on your phone, desktop and Mac) with an Agent Service over stock [Hermes](https://github.com/NousResearch/hermes-agent) and open apps that each describe themselves in a `wizard.md`, all running on a machine you own. It is for people who want one AI agent that runs their apps and keeps their personal data on their own box. It is pre-launch: the team runs it daily on its own Wizards and ships to them through the For testers and For everyone channels; what works today will be in `STATUS.md` ([wizard-os#1783](https://github.com/humanitylabs-org/wizard-os/issues/1783)).

This repo is the shared map of WizardOS, not its code: how the pieces fit, the contracts between them, and what's next. James, Jan and Miguel's agents all build against this repo. Agreed at the Wizard Dev Council, 9 Oct 2026.

**Agents:** read [`AGENTS.md`](AGENTS.md) first.

**New to the words?** [`docs/GLOSSARY.md`](docs/GLOSSARY.md) defines box, slot, shell, For testers and For everyone, show-and-tell, the agent and bot accounts and the team's machine names, one line each.

## Repos

| Repo | What |
|---|---|
| `wizard-ux` | The front end everywhere: phone app, desktop UX, and the native desktop app's hotkeys. Includes the Apps screen. |
| `wizard-agent-service` | The service between any front end and the agent. Adds the WizardOS instructions and the installed apps; Hermes stays unmodified. |
| `wizard-app-manager` | A **thin fork** of Runtipi (DECISIONS #32): a small backend patch that installs apps straight from the index, re-checks `wizard.md` and writes `apps.json`. The frontend is stock Runtipi (admin/break-glass); the image is a drop-in for `runtipi/runtipi`. |
| `wizard-app-index` | The shared app catalog: [apps.aiwizards.com](https://apps.aiwizards.com) (API) and [aiwizards.com/wizard-apps](https://www.aiwizards.com/wizard-apps) (store page). Publish + topic crawl; a rebuildable cache. |
| `wizard-app-store` | Legacy hand-maintained Runtipi store. Every app in it now has its own repo; kept until boxes move to the App Manager. |
| `wizard-os` (this repo) | Architecture, rollout, decisions, contracts, style, checks. |
| one repo per app | Root `wizard.md`, tagged `wizard-app`. Examples: `humanitylabs-org/defleur-video`, `oscarhenrycollins/transcriber`. |
| `try-wizard` | The Mac installer. Parked until the pieces above work together. |

## Read in this order

1. [`STATUS.md`](STATUS.md): what WizardOS can do today, the current releases and the main gaps (rewritten on every For everyone release).
2. [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): the pieces and how they connect.
3. [`docs/DECISIONS.md`](docs/DECISIONS.md): what's locked, what's proposed.
4. [`docs/ROLLOUT.md`](docs/ROLLOUT.md): what ships when, and what's parked (history).
5. [`docs/WORK_OUTSTANDING.md`](docs/WORK_OUTSTANDING.md): open items by owner.
6. [`docs/SYSTEM_APPS.md`](docs/SYSTEM_APPS.md): system apps, slots, and the files and transcription overlaps.
7. [`docs/PRIVATE_BETA.md`](docs/PRIVATE_BETA.md): sharing an app with a friend before it's public.
8. [`docs/MAC.md`](docs/MAC.md): the later Mac installer.
9. [`docs/core-apps.md`](docs/core-apps.md): the 14 core apps for WizardOS 1.0, the three stages and the core-ready bar.

## Contracts (`spec/`)

Each entry's status is the one written in the spec itself: proposed, approved or locked ([DECISIONS](docs/DECISIONS.md) explains the words). A spec that states none counts as proposed.

- [`WIZARD_MD.md`](spec/WIZARD_MD.md) · **proposed (draft v0.2; the `wizard-app` topic is approved, DECISIONS #4)**: the app format (v0.2) and the checker's rules.
- [`APPS_JSON.md`](spec/APPS_JSON.md) · **proposed (no approval recorded; v1 is in use)**: the installed-apps list the App Manager writes and the Agent Service and UX read.
- [`AGENT_SERVICE_API.md`](spec/AGENT_SERVICE_API.md) · **proposed (v1, documented from shipped behaviour; no approval recorded)**: the `/wizard/...` API.
- [`NATIVE_BRIDGE.md`](spec/NATIVE_BRIDGE.md) · **proposed (no approval recorded; v0.1 is in wizard-ux)**: how native shells (Android, desktop) talk to the web UX.
- [`WIZARD_ID.md`](spec/WIZARD_ID.md) · **approved (James, 10 Oct 2026, DECISIONS #39)**: your Wizard ID (Nostr key) created and held in the Wizard app, backup and restore, the signing sheet, and signed app publishing.
- [`AGENTS.md`](spec/AGENTS.md) · **approved (MVP, James, 14 Oct 2026; DECISIONS #54 and #60 still proposed)**: more than one agent on a box — agent folder, harness / model provider / permissions, the `/wizard/v1/agents` API, per-agent chats (MVP, approved 14 Oct).
- [`APP_WAKE.md`](spec/APP_WAKE.md) · **approved (on for everyone, wizard-os#634)**: an installed app wakes the owner's agent with a small typed event through the box (`wizard.app-wake/1`, on for everyone).
- [`APP_ACTIONS.md`](spec/APP_ACTIONS.md) · **approved (on for everyone in the shell, wizard-ux#1463)**: an app's proposed action (a draft, a reply, an event) as a card in chat with Approve, Edit and Open in app (`wizard.app-actions/1`, on in the shell).
- [`ITEM_LINKS.md`](spec/ITEM_LINKS.md) · **in use (wizard-os#2017)**: the link an agent gives that opens one exact item in its app, and the `link` field every app's tools return.
- [`AGENT_BRIDGE.md`](spec/AGENT_BRIDGE.md) · **proposed (Archimedes, 11 Oct 2026, DECISIONS #40)**: how every agent on a box gets the installed apps as tools, the WizardOS kernel text and app skills; install alongside an existing Hermes (proposed).
- [`DISK_ENCRYPTION.md`](spec/DISK_ENCRYPTION.md) · **approved (James, 7 Nov 2026, DECISIONS #112)**: owner data on LUKS2 sealed to the box's TPM 2.0 chip (PCR 7), a one-time recovery key, status lines and per-platform behaviour (DECISIONS #112).
- [`HOST_HOP.md`](spec/HOST_HOP.md) · **approved (James, 27 Oct 2026)**: Machines roles (main, standby, helper), moving a Wizard to another machine, and the client Wizards list (proposed).
- [`CONNECTORS.md`](spec/CONNECTORS.md) · **direction approved (James, 15 Oct 2026), contract proposed**: account custody, Contains private data labels, preferred privacy-model routing and prompt-injection containment (direction approved, contract proposed); [YouTube Music + simulated-chat MVP and release gates](docs/CONNECTORS_MVP.md).
- [`WIZARD_CLI.md`](spec/WIZARD_CLI.md) · **proposed (no approval recorded; shipped in `tools/wizard`)**: the generic `wizard` CLI (`apps list`, `tools`, `call`) for people and scripts; `--json` output and exit codes.
- [`SHELL.md`](spec/SHELL.md) · **proposed (James, 10 Oct 2026)**: the shell slot (Wizard UX as the system front end) and how owners customize it without forking (proposed).
- [`PAGES.md`](spec/PAGES.md) · **proposed (James, 10 Oct 2026, DECISIONS #35)**: pages, the agent-made reports, dashboards and shared docs that live in Files and need no container (proposed).
- [`BOX_STATE.md`](spec/BOX_STATE.md) · **proposed (draft inventory, wizard-os#425)**: where a box keeps state and what backup and restore do with each place (draft inventory, wizard-os#425).

## Tools

- `tools/check_wizard_md.py <repo> [--github owner/repo]`: pass/fail check for an app. The App Manager and each app's CI run copies of it; the rules must stay identical.
- `tools/wizard`: the generic Wizard CLI; install with `sh tools/install_wizard_cli.sh`. Tests: `python3 -m unittest discover -s tools/tests`.
- `tools/host-hop/`: reference scripts that move a Wizard to another machine (spec/HOST_HOP.md). Box values live in one `hosts.env`; tests: `python3 tools/host-hop/test-runner.py`, `python3 tools/host-hop/test-teardown.py`.
- `tools/build_store.py`: compiles passing app repos into a stock Runtipi store (the App Manager does this live).
- `examples/defleur-video/`: DeFleur Video as a v0.2 app.

## Releases

- `releases/` holds about 1,000 bot-generated release records (one JSON file per WizardOS release, plus the channel pointers). The current For everyone release is [`releases/stable`](releases/stable); how releases work is in [`releases/README.md`](releases/README.md). Never edit the generated files by hand.

## License

License: MIT (see [LICENSE](LICENSE)).
