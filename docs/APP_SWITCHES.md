# Feature switches: one catalog for core and apps (`wizard.app-switches/1`)

Miguel, 10 Nov 2026: the WizardOS Tracker's **Try it** toggle controls the feature switches of WizardOS core **and** of
every installed app, current or future. A change ships on for everyone with no switch unless it needs one
(DECISIONS #119, below). A switch that is kept is off by default (onboarding-only changes are the exception: see
below) and is flipped with one click from the Human review card. Internal tool for now; security hardening comes later.

## When a switch is allowed (DECISIONS #119)
UX improvements, fixes and anything a team member asked for ship on, with no switch. A switch is allowed only for one
of three reasons, and every switch states its reason in a `reason` field:

| `reason` | DECISIONS #119 | When |
|---|---|---|
| `experimental` | (a) | it is experimental and could break things for other owners |
| `preference` | (b) | some owners would reasonably not want it, including anything that changes where chats or asks show up |
| `personal-data` | (c) | it sends personal data off the box (a cloud switch, DECISIONS #118, below) |

A switch with no reason is a bug. Shell tweaks carry it in their `manifest.json` (wizard-ux CI fails a manifest without
one); app switches carry it in each listing entry (the `wam new` template refuses a switch without one, `wam check
--installed` names installed ones that lack it). A switch that is kept is decided within 14 days: on for everyone
(`switch-default`), kept as a setting, or removed. The builder hands back a core feature with `Switch: none` unless it
names reason a, b or c.

## One catalog
The box's App Manager serves one catalog: `GET /wizard-os-home/store-install/_feature-switches` (owner's browser, same
origin, Tailscale owner login), `GET /api/feature-switches` (owner token) and `wam feature-switches`.

- **Core** rows: the shell's tweaks (`<author>/<id>`, `kind: "core"`, `issues` from the tweak manifest). Locked off on
  For everyone.
- **App** rows: every installed app that declares `switches:` in its `wizard.md` (`<app id>:<switch id>`,
  `kind: "app"`). Never locked by the channel; they follow the app's own state. `apps` lists each declaring app and
  whether it answered.

`POST` the same route with `{"id": "<id>", "on": true|false}` (browser: `X-Wizard-Store: 1`, the box Origin) flips one.
For an app row with the app's platform owner-proof key (`owner_proof` in wizard.md, spec/OWNER_PROOF.md) the App
Manager calls the app **server-side, as the owner**, so it works the same in every browser and device and never depends
on an app cookie in the viewer's browser: the app's loopback port, signed `X-Wizard-App-Owner-Proof` (hmac-v1, bound
to app id, method and target), with the box `Origin` and `X-Wizard-Switch: 1`. It never calls an app through the box's
own Tailscale Serve URL: Serve names the owner for every request that starts on the box, whoever sent it
(spec/OWNER_PROOF.md section 3, wizard-os#133). A keyless app is listed with `ok: false`, and the Tracker flips it from
the owner's browser at the app's same-origin path.

The Tracker gives every Human review item whose issue (`owner/repo#N`) a catalog switch names a real Try it toggle with
the switch's real state (core or app).

## The app contract
1. **Declare** it in `wizard.md`:
   ```yaml
   switches:
     contract: wizard.app-switches/1
     path: /api/switches          # or /api/view/switches when owner pages live under api/view (Messenger)
   ```
   (`switches: /api/switches` is the short form.) `wam check` validates it.
2. **Keep state on the box** (e.g. `DATA/switches.json`), not per device; off by default. The app's own Settings, the
   Tracker and the agent see one state.
3. **Serve** at that path:
   - `GET` → `{"contract": "wizard.app-switches/1", "switches": [{"id": "drafts-first", "name": "Drafts at top",
     "description": "…", "on": false, "default": false, "reason": "preference",
     "issues": ["humanitylabs-org/wizard-messenger#133"]}]}`
   - `POST` with `Content-Type: application/json`, `X-Wizard-Switch: 1`, the box's own `Origin`, body
     `{"id": "…", "on": true|false}` → the same listing (200). Unknown id 404, not the owner 403, bad body 400.
     Errors are JSON `{"error": "…"}`.
   - **Owner only**, always with `X-Wizard-Switch: 1` and never a bearer or agent grant. An app that has the platform
     owner-proof key (`WIZARD_OWNER_PROOF_KEY_FILE`) accepts **only** a valid owner proof (+-30 s, each nonce once,
     constant-time compare; no app session needed for switches). `Host`, `Origin` and `Tailscale-User-Login` are
     client-set, so any process on the box could send them; such an app never falls back to them, also when its key
     can't be read. An app without a key accepts the Tailscale Serve owner login, never a box-local host; it must
     declare `owner_proof` before it ships a switch that gates anything trust-related.
4. **Link** each switch to the issue(s) it delivers (`issues`), so the card finds it, and give its `reason`
   (`experimental`, `preference` or `personal-data`, DECISIONS #119).
5. Re-read switches when the page becomes visible: the owner may flip them from the Tracker.

## Onboarding-only changes: never behind a default-off switch (wizard-os#1656)
A fresh install starts with every switch off, and onboarding (Mac setup, the Welcome, the first chat's setup, first-run
tips) is over before the owner can open Try new features. A change that only shows during onboarding therefore can't be
seen behind a default-off switch: James hit this on 15 Dec 2026 during a fresh Mac setup, when the Importer's one-pass
export flow (wizard-importer#28, built and tested on 10 Dec) never showed up. Such a change ships one of two ways:

1. **Default-on.** It is on for every new setup with no switch, the tester tries it on a fresh install (try-wizard's
   Fresh Mac check, a fresh Welcome), and the hand-back says `Switch: none (onboarding-only: on for every new setup,
   wizard-os#1656)`. The builder tick closes a feature handed back with `Switch: none` instead of labelling it
   show-and-tell, so it never waits on a fresh install; a revert is the way back.
2. **A tester path that reaches a fresh install**, for example the Mac tester build carrying the owner's switch choices
   into setup. Only then does it ship off by default and go to show-and-tell, and the pitch says how the decider sees it.

Never a default-off switch with show-and-tell waiting on a fresh install. A change that also shows after setup (the
Importer app itself, a Settings page) keeps its switch for that part; only its onboarding part follows this rule. The
cloud rule below still wins: an onboarding step that sends personal data off the box is never on by default; it asks
the owner inside the step (his yes to a prompt naming what is sent and to whom counts).

### Listed for graduation (open onboarding-only switches, 15 Dec 2026)
Each is off by default today, so no fresh install shows it. Graduate it (`switch-default`: remove the switch, keep the
on path) or drop it at its show-and-tell item.

| Switch | Shows in | Item(s) |
|---|---|---|
| `wizard/onboarding-feedback` | first chat's setup: a fourth step, Help shape Wizard | wizard-ux#2920 |
| `wizard/first-time-tips` | right after the chat onboarding: three one-time tips | wizard-ux#2893 |
| `wizard/private-first-setup` | Welcome's Connect your AI leads with Tinfoil | wizard-ux#1549, wizard-os#676, wizard-agent-service#545 |
| `importer:export-pass` (setup part) | Mac setup's "Bring what your old AI knows" step, via the Importer | wizard-importer#28 |
| `importer:short-preview` (setup part) | the same step, via the Importer | wizard-importer#23 |

No longer a switch, nothing left to graduate: `wizard/bring-old-ai-onboarding`. Mac setup's step ships without one, and
the shell's Welcome step was replaced by the Importer as the first step of the first chat's setup (wizard-ux#2656);
its items try-wizard#316, try-wizard#373 and wizard-ux#2510 still wait at show-and-tell.

## Cloud switches: off until the owner turns them on (DECISIONS #118)
A switch whose feature sends personal data off the box (to any model or host, including the owner's own Claude or
ChatGPT subscription and Tinfoil) is a **cloud switch**. James, 14 Dec 2026: no personal data goes to any cloud unless
the owner turned that feature on himself; never on by default, never waived (wizard-os#1617).

1. **Declare** it in `wizard.md`, under `switches:`, with what it sends and where, one line each:
   ```yaml
   switches:
     contract: wizard.app-switches/1
     path: /api/switches
     cloud:
       readable-inbox:
         sends: the text of every notification
         to: the AI provider the Connection Router picks
   ```
2. **Off by default, on only by the owner's flip.** Its listing entry has `"default": false`, and no code but the
   owner-only `POST` handler ever stores it on: not a default, an update, a migration, a state adoption, a shipped
   `switches.json` or an agent.
3. **Record the flip.** The listing carries `"cloud": {"sends": "…", "to": "…"}` and, while it is on,
   `"owner_flip": {"by": "<owner login or owner-proof>", "at": <unix seconds>}`, written by that `POST` handler when the
   owner turns it on.
4. **Every model feature is gated.** Each `requires.models` feature ([CONNECTION_ROUTER.md](../spec/CONNECTION_ROUTER.md))
   names its cloud switch (`switch: readable-inbox`) or says `owner_asks: true` when it runs only on the owner's own
   tap each time (Ask AI on a passage), never in the background. `private_data: true` alone is not a gate: Tinfoil is
   a cloud too.

5. **Direct calls are declared too.** An app that calls a model provider's API itself (not through a `requires.models`
   feature) lists each host in `cloud_hosts`, with what it sends and one gate: `switch: <id in switches.cloud>`,
   `owner_asks: true` (only on the owner's own tap each time), or `owner_route: true` (the app *is* the provider
   connection, such as Claude or Tinfoil: data reaches it only through a Connection Router route the owner picked):
   ```yaml
   cloud_hosts:
     inference.tinfoil.sh:
       sends: the unread messages of the chat you ask about
       owner_asks: true
   ```
   The checker knows the hosts of the model providers (`CLOUD_AI_HOSTS` in `tools/check_wizard_md.py`) and fails an
   app whose source outside tests names one that `cloud_hosts` does not declare.

**Core tweaks too.** A shell tweak (wizard-ux `web/tweaks/<author>/<id>/manifest.json`) or built-in feature
(`web/core/core-features.json`) that sends personal data off the box carries the same `cloud: {sends, to}`; it is never
in the catalog's `defaults` or `promotedDefaults` and never `default: true` (wizard-ux `tests/cloud-switches-off.test.mjs`).

**Tinfoil only through an attesting client** (wizard-os#1623). Tinfoil counts as private (DECISIONS #118 as amended 14
Dec 2026) only through a client that verifies its enclave before sending: the Tinfoil app (its box gateway or
`/api/infer`), Tinfoil's own SDK, or the pinned `ghcr.io/tinfoilsh/tinfoil-proxy` sidecar. A plain HTTPS call to
`inference.tinfoil.sh` checks nothing, so the checker fails any app source that names a Tinfoil host, as a URL or
bare (spec/WIZARD_MD.md rule 19), and the Agent Service counts only those clients as a private router. Every call and its
client: [TINFOIL_CLIENTS.md](TINFOIL_CLIENTS.md).

**Model routes too.** The Connection Router never routes a feature to a cloud model by itself: only the owner's pick or
approval sets such a route, and a route it set silently before is dropped so the owner is asked.

**Checked everywhere, no override.** The shared checker (wizard-os `tools/check_wizard_md.py`, App Manager `wam
check`, App Index) fails an app whose cloud switch defaults on, whose code (outside tests) writes it on, whose
model feature has no gate, or whose code calls a model provider's host it does not declare in `cloud_hosts`
(spec/WIZARD_MD.md rules 17 and 18), so such a release is never listed or installed. `wam doctor` and
the nightly maintenance report any installed app whose cloud switch is on with no `owner_flip`, and switch it off.

## Try new features: the one place in an app's Settings
Miguel, 14 Nov 2026 (wizard-os#627): a feature under test is shown **only** in one standard section at the very bottom
of the app's Settings, with the same look and wording in every app, and **never** as ordinary Settings rows.

- **Title** `Try new features`, then one short note: "Features still being tested. Approved ones become part of the
  app; the rest go away. Thumbs up the ones you like."
- **One row per switch** from the app's own listing: name, one-line description, On/Off and, when the app keeps votes,
  thumbs up / thumbs down. The section hides when the app has no switches.
- **Shared component**, so apps don't each build it: `style/try-features.js` (kit name `wizard-try-features.js`,
  hash-locked in `style/style-policy.json`). Put an empty `<section id="try-features"></section>` last in Settings and
  call `WzTryFeatures.mount(el, { path: 'api/switches' })` (the path declared in `wizard.md`). It needs `tokens.css` +
  `ui.css`, posts flips and votes with `X-Wizard-Switch: 1`, and re-reads when the page becomes visible.
- **Lifecycle unchanged:** approved removes the switch (the feature is just part of the app); dropped removes it with
  its code. Either way it leaves the listing, so it leaves the section.

### Optional feedback fields (additive to `wizard.app-switches/1`)
An app that records feedback adds two fields to each switch in its `GET` listing; clients that don't know them ignore
them, and an app without them simply shows no thumbs:

- `tried`: `true` once the owner has turned the switch on at least once on this box (never reset by turning it off).
- `vote`: `"up"`, `"down"` or `null` (no vote). Present (even `null`) means the app keeps votes.

`POST` with `{"id": "…", "vote": "up"|"down"|null}` sets the vote, with the same owner-only checks as a flip; any
other vote value is 400. Tapping the active thumb again sends `null`. Votes and `tried` are box state like `on`
(`DATA/switches.json`).

**Counts leave the box only after the owner opts in, and anonymously** (James, show-and-tell yes on wizard-os#627):
sharing is off by default on every box, and nothing is sent until the owner says yes to a clear prompt that says what is
sent. Tapping a thumb or a switch is not that yes; the section and thumbs work fully on the box without it. Once the
owner says yes: only `{switch id, issues, tried, vote}` plus a per-box random id for de-duplication, never content or
identity, through the existing Feedback route. The App Manager collects them
from the catalog above and the Tracker shows `Tried by N · 👍 N · 👎 N` on the item. Those two parts are tracked in
their own repos (linked from wizard-os#627).

Shared code (empty list, copy as is): Python stdlib `wizard-app-manager templates/hello-wizard/app/server.py` (the `wizard.app-switches/1` block + `wizard_switches_install(Handler)`); FastAPI `wizard-recorder app/wizard_switches.py` (`install_switches(app, data_dir)`); Node `wizard-music server/switches.mjs` (`handleSwitches(req, res)`). Every org app shipped one on 11 Nov 2026.

Reference implementations: wizard-messenger `switches.py` + `web.py` `_switches`; wizard-calendar `app/server.py`
(`SWITCHES`, `post_switch`); wizard-app-manager `wam/app_switches.py`.
