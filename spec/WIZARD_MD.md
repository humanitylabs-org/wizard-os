# wizard.md — Wizard app format, v0.2 (draft)

Status: draft for James, Jan and Miguel. Source: Wizard Dev Council, 9 Oct 2026, full transcript.

- "We make any open source GitHub repo compatible if … it has a WizardMD" (James)
- "the app has to ship with an MCP and with a skill" (Miguel)
- "any wizard can verify a WizardMD. Does it qualify? … Pass, pass, pass" (James)
- "it's just checks rather … what I would not want is any sort of human review" (Miguel)
- "each app its own repository tagged with wizard AI" (the call's working name; the approved tag is `wizard-app`) + "monitor all GitHub repositories with this tag and include them in a wizard apps interface that is installable using RunTP" (James/Jan)

A repository is a Wizard app when its root contains a `wizard.md` that passes the checker. The GitHub topic `wizard-app` (approved by James 9 Oct 2026, [DECISIONS](../docs/DECISIONS.md) #4; `wizard-ai` still searched during the transition) makes it discoverable; it is not proof of compatibility (the topic is public and already used by unrelated repos). No human review.

Every app is its own repo, including the ones Humanity Labs makes: there are no "core apps" by definition, only apps that fill slots. Which app fills a slot by default is a separate defaults list, not a property of the app.

## Changes from v0.1

1. `provides:` — capability slots the app fills (`video-editing`, `files`, `transcription` …). This is how the agent picks between several apps for the same job (James: "for shorts I want the DeFleur pipeline, for long-form podcasts this pipeline") and how system core apps become swappable ("these are alternatives to fit into those slots").
2. `recommends:` — the agent/model the app is tuned for. For an AI process, its declared model is binding: load the app's shipped workflow, select that model explicitly, and stop on a mismatch unless the owner explicitly approves the named override. The chat or host default never silently substitutes. Every installation receives the same versioned prompt/model contract. See [APP_WORKFLOWS.md](APP_WORKFLOWS.md) (James, 16 Oct). Proposed: `requires:` declares each AI feature's tier, tested model and whether it may swap, plus outside services, so the Connection Router can match them to the owner's providers ([CONNECTION_ROUTER.md](CONNECTION_ROUTER.md), DECISIONS #65).
3. `system: true` is a role, not a separate format: system core apps are ordinary Wizard apps that the OS installs by default, hides from the launcher and tells the agent about. Any of them can be replaced by another app that `provides` the same slot.
4. Pointer-skill rule (below): the Agent Service, not the app, owns the generic "when asked to do X, use app Y" skill.
5. The topic alone never makes an app compatible.
6. `category:` (optional) — the store shelf: `agent`, `interface`, `app` or `system`. Missing means `agent` for `type: agent`, `app` otherwise. `type` says how the app runs; `category` says where people find it.
7. `icon:` (optional) — a square PNG or JPEG in the repo for the store and launcher. Missing falls back to Runtipi's `metadata/logo.jpg` next to `runtime.config`. The icon is a sigil made to [`style/ICONS.md`](../style/ICONS.md); `style/sigils/make_icon.py` writes `icon.png` (DECISIONS #33).
8. Container safety: the checker refuses host-level access in the compose file (rule 12).

## Shape

`wizard.md` = YAML front matter (machine contract) + Markdown body (what the app does, for people and agents).

```yaml
---
wizard: 0.2                 # spec version (0.1 still accepted)
id: defleur-video           # lowercase a-z0-9-, unique in a catalog
name: DeFleur Video
short_name: DeFleur              # optional; the name where space is tight (bottom bar tabs), at most 20 characters
type: service               # agent | service | view | external (how it runs)
category: app               # agent | interface | app | system (store shelf; optional)
version: 0.6.5
summary: Edit a talking-head video into a finished vertical short.
whats_new: Captions follow the speaker.   # optional; one line on what changed in this version
icon: icon.png              # optional; square PNG/JPEG, 512x512 recommended
listing: listing/listing.json   # optional; what the Store page and the first-open screen show (see "Listing")
license: MIT
source: https://github.com/humanitylabs-org/defleur-video
publisher: npub1…            # optional; the Wizard ID (Nostr key) credited with this app (#38)

runtime:                    # how the App Manager installs it (Runtipi today)
  kind: runtipi
  config: runtipi/config.json
  compose: runtipi/docker-compose.yml
  package: source           # source | build | image (see "Packaging"); recommended

mcp:                        # required for agent, service, external; optional for view
  path: /mcp
  port: 8787
  transport: streamable-http

skill: skill/SKILL.md       # required for every type except view; ships with the app

view:                       # required for view; optional for others
  path: /                   # opened by Wizard UX at /apps/<id>/
  port: 8080

receives_voice_input: true  # optional boolean: app owns voice requests and feedback
personal_data: reads your email   # optional: the app holds the owner's personal data;
                            # the line says what it reads (see "Personal data")
privacy: private            # optional: keep the app off standard agents until the
                            # owner ticks one (spec/AGENTS.md section 5)
permissions: [geolocation]  # optional: browser permissions the app may ask the
                            # owner for (only geolocation today; absent = none)
opens_links:                # optional: other sites' links this app opens itself
  - match: "https://x.com/*/status/*"   # (see "Links the app opens")
    open: "/?post={url}"

provides: [video-editing, short-form-video]   # capability slots (optional, recommended)
recommends:                 # optional for non-AI apps; declared AI model is binding
  agent: hermes
  model: claude-opus-5-5

system: false               # true = installed with WizardOS, hidden from the
                            # launcher, known to the agent, replaceable by any
                            # app that provides the same slot

agent_binding:              # optional; the app sends work (recaps, reports) to an
  required: true            # agent the owner picks; default = the main agent
  purpose: Where your recaps go   # (spec/AGENTS.md section 7)
uses: [transcriber, browser, files]   # other app ids or slots it calls
shares:                     # optional: folders in this app's app-data that other
  - id: claude-login        # apps may mount once the owner grants it
    path: claude            # relative to ${APP_DATA_DIR}/data
mounts:                     # optional: another app's share this app needs
  - app: wizard-claude
    share: claude-login
    path: /claude           # where it appears inside this app's main service
needs: []                   # device capabilities: mic, system-audio, camera,
                            # notifications, files, credentials:<provider>,
                            # home-network (only works on a home internet
                            # connection; the Store says so on the app page)
health: /healthz
owner_proof: hmac-v1        # optional, proposed (#106): the platform signs the owner's
                            # page requests so the app needs no second password
                            # (OWNER_PROOF.md)
---
```

## App names and renames

The internal `id` is the display `name` in kebab-case: **Movies → `movies`**, **Food → `food`**,
**Outline → `outline`**, **Connected accounts → `connected-accounts`**, **Meditate → `meditate`**.
Do not give an app an unrelated codename or retain one merely because it used to be its name.
An existing `wizard-` prefix is allowed when the rest matches the name (`wizard-calendar` for Calendar).
Staging labels are not new products: `movies-next` / Movies (test) and `search-preview` / Search (preview)
are allowed. The checker carries a frozen transition list for already-published exceptions; never add new codenames.
The repository slug, a native class name, an MCP method prefix, or a registered OAuth callback is not the app ID:
keep those compatibility contracts when changing them would lose data or break installed callers.

Publish a rename in the app's own source, changing both `wizard.md` and the Runtipi configuration:

```yaml
id: connected-accounts
name: Connected accounts
renamed_from: [wizard-connectors]
```

`renamed_from` is a nonempty list of earlier valid app IDs, never the current ID. Existing owners move through
`wam app-rename <old-id> <new-id>` (or the normal app updater); they do not install an unrelated fresh copy.
App Manager stops the old app, copies its data and settings, carries grants and Connection Router references,
starts and verifies the new app, and only then removes the old installation. Retained old data and the
`~/.wizard-os/renames/` receipt support rollback. A failed verification restores the old app.

Host-managed gateways must also publish the canonical view URL and retain old bookmark/deep-link redirects.
Keep a registered OAuth callback reachable at its exact old URL until the provider registration is intentionally
changed; blindly redirecting its callback can break token exchange. Read-only health/MCP checks, record counts,
and content-free credential counts must match before and after. Do not reauthorize, re-import, delete data, or
replace the running app with an older default-branch runtime just to rename it. Regenerate `apps.json` after
changing host view overrides. Third-party app migrations belong to their publishers, not an unrelated repository.

### Short name

`short_name` (optional) is the name shown where space is tight, such as the phone's bottom bar tabs: one line of plain
text, at most 20 characters, aim for 12 or fewer (the same idea as the web manifest's `short_name`). `name` stays the
app's name everywhere else (window titles, Settings, app lists, the Store). A missing or malformed `short_name` means
`name` is used; it is never a reason to refuse the app.

```yaml
name: WizardOS Tracker
short_name: Tracker
```

## Listing

`listing` (optional) names a JSON file in the repo that describes the app to an owner who has not used it yet. It is
written once, in the app's own repo, and shown in two places: the app's Store page before install, and the app's own
first-open screen ([`style/APP-DESIGN-RULES.md`](../style/APP-DESIGN-RULES.md) rule 9).

```yaml
listing: listing/listing.json
```

```json
{
  "listing": 1,
  "headline": "Every chat app you use, in one inbox on your Wizard.",
  "about": [
    "Messages brings your WhatsApp, Telegram, Signal and other chats into one inbox that lives on your Wizard.",
    "Read and reply in one place, filter by network or by your own labels, and send photos and voice notes."
  ],
  "screenshots": [
    { "file": "inbox.png", "caption": "One inbox for every account" },
    { "file": "thread.png", "caption": "Reply in place, with drafts from your agent" }
  ],
  "connect": [
    { "name": "WhatsApp", "how": "Scan a QR code with your phone" },
    { "name": "Instagram", "how": "Sign in on instagram.com" }
  ],
  "facts": [
    { "q": "Where your chats are kept", "a": "On your Wizard, the computer you own." },
    { "q": "What your agent can see", "a": "Nothing until you choose. Every agent starts at No access." }
  ]
}
```

| Field | Rule |
|---|---|
| `listing` | the number 1 (the shape's version) |
| `headline` | one line, 1 to 80 characters |
| `about` | 1 to 3 paragraphs, each 1 to 400 characters, plain text |
| `screenshots` | 2 to 6 items. `file` is the name of a PNG, JPEG or WebP in the same folder as the listing file, at most 400 KB (400,000 bytes). `caption` is one line, 1 to 80 characters. |
| `connect` | optional, 1 to 16 items, for apps that connect accounts or devices. `name` is one line, 1 to 40 characters; `how` is one line, 1 to 80. |
| `facts` | 2 to 6 items. `q` is one line, 1 to 60 characters; `a` is 1 to 320 characters. |

Text is plain text: no Markdown or HTML is rendered, and control characters are refused. Only an `about` paragraph and
a fact's answer (`a`) may hold a line break. Lengths count Unicode characters. Keys not in the table are ignored. The
listing file and its screenshots are real files inside the repo, never symlinks.

What the manifest already says is reused, never repeated in the file: `name`, `summary`, `version`, `whats_new`,
`license`, `source` and `personal_data`.

How a listing is written:

- **For the owner, in plain words.** No component names (bridge, container, Matrix).
- **Screenshots are made from sample data**, never from a real account or a real Wizard. The repo is public, and
  DECISIONS #118 covers the people in an owner's chats too.
- **Facts are true of the version they ship with.** An app that declares `personal_data` answers at least where the
  data is kept and what the agent can see.

An app without a listing still passes: the checker prints a note and the Store page shows only the summary.

## State storage

Everything an app must keep lives under `${APP_DATA_DIR}`, so the App Manager's backup and a box move carry it. Docker named volumes are not backed up. The App Manager therefore rewrites each top-level named volume in an app's compose to a bind mount at `${APP_DATA_DIR}/volumes/<name>`; on the first start after the rewrite it copies the old volume's contents there once (ownership and modes kept) and leaves the old volume in place for the owner to delete. A volume with a fixed `name:` is refused by the checker (rule 15); apps that need to give another app a folder use `shares`.

## Shared folders

A share is the one way two apps see the same files. The provider lists it under `shares` (a folder relative to its `${APP_DATA_DIR}/data`); the consumer lists it under `mounts`. Installing the consumer proposes a `share` grant on the install sheet ([PERMISSIONS.md](PERMISSIONS.md#share-grants)). While the grant exists the App Manager bind-mounts the folder into the consumer's main service at `path`; revoking it removes the mount on the next restart. The files stay in the provider's app-data, so the provider's backup holds them and uninstalling the consumer never deletes them. Use a share only when an official client must run on both sides (Claude's login); everything else goes through the provider's API.

## Spoken names

Optional `voice_names: ["example name", "another name"]` declares **spoken names that open this app**.
It is a list of at most 8 nonblank strings, each at most 40 Unicode characters, without control characters.
Omitting it (or using an empty list) adds no alternative names; the app's display name still works.
Names are case-insensitive and spacing-insensitive in the shell. They are launch names, not voice-input
commands or an agent/model selection. Keep them short and app-specific, not an owner's topics or agents.
The App Manager validates and copies the list unchanged to `apps.json`; the Agent Service carries it
through to the shell. Shell-owned navigation words take precedence, then exact display names, then
these declared alternatives (first app in registry order for duplicate alternatives). No installable
app names belong in the shell's alias table.

## Receives voice input

Optional `receives_voice_input: true` opts a declared app view into shell-delivered speech. Missing/false keeps normal shell routing; the value is a strict boolean. The app owns interpretation and feedback, including whether its existing agent workflow needs a Chat. Shells own capture and interaction design; this declares no orb or app-local recorder. See [VOICE_INPUT.md](VOICE_INPUT.md) for the shared receiver, durable acknowledgement and recovery contract.

## Personal data

An app that holds the owner's personal data (mail, messages, notes, recordings, photos, money, contacts, calendar) says so itself, so the Privacy check, the private mode switch-over and the install sheet's private AI card find it without a list of apps in the shell (wizard-os#929).

- `personal_data: <line>` declares it. The line is a short plain phrase of what the app reads, written to follow the app's name: `personal_data: reads your email` shows as "Mail reads your email." on the install sheet. One line, at most 80 characters; `personal_data: true` declares it without a line (the sheet then says "<App> holds personal data."). The App Manager copies the declaration into `apps.json` as `personal_data` (the trimmed line, or `true`) and drops anything else (`false`, empty, a list or a map), so a malformed value never stops the app installing.
- `privacy: private` (spec/AGENTS.md section 5) also counts as personal data, and so does providing a private-data slot (`meeting-recording`, `meeting-transcripts`, `transcript-redaction`). An app with `privacy: private` may add `personal_data: <line>` for the sheet's sentence.
- **An app with no declaration is not personal.** Nothing else (its name, its slots, its category) makes it one.
- `personal_data` is only a label. Unlike `privacy: private`, it changes nothing about which agents can use the app: a new app still starts on the main agent, and the owner moves it to a private agent through the Privacy check. Only the features that read it change anything, each decided on its own issue (`wizard/private-mode`, `wizard/private-ai-nudge`, and orb agent choice, wizard-agent-service#629, now on for everyone).
- The Agent Service reports it in `GET /wizard/v1/apps/<id>/agents` (`personal_data: true`, plus `personal_data_reads` when there is a line) and in the Privacy check (`personal_data`, `personal_data_reads`).

## Browser permissions

Optional `permissions: [geolocation]` lists the browser permissions an app's view may **ask the owner for**. It is a list of distinct values; the only allowed value today is `geolocation` (the device's location, for example Maps' follow-me and "near me"). Any other value fails the check. Absent or `[]` means none, which is what every app gets today: the shell denies the permission to its frame with no prompt.

Declaring it never grants anything by itself. The shell lets a declaring app's frame ask only while its own switch allows it (wizard-ux `wizard/app-location`, off by default), and only from the box's own app list, never a cached or app-supplied copy. Even then the grant goes through the owner's own prompt on that device (the browser's, Android's or the Mac's location prompt), never silently, and the owner can withdraw it in that device's settings. Apps that did not declare it keep `geolocation 'none'`.

The App Manager validates the list and copies it to `apps.json`; the Agent Service passes it on in `/wizard/v1/apps`. Older shells ignore it.


## Links the app opens

Optional `opens_links:` lists the links to other sites that the app shows better inside Wizard itself, for example Wizard Social opening an X post (humanitylabs-org/wizard-ux#3037). When the owner taps a matching link anywhere in Wizard (a chat reply, Messenger, Mail, Notes, an app's page), the shell opens the app's own page for it beside the chat, with a way to open the original site, instead of sending the owner to that site.

```yaml
opens_links:
  - match: "https://x.com/*/status/*"
    open: "/?post={url}"
  - match: "https://twitter.com/*/status/*"
    open: "/?post={url}"
```

- `match` is a link pattern: `https://` or `http://`, one exact host name (no `*` in the host; `x.com` does not cover `www.x.com`, declare each), then a path where each `*` stands for exactly one path segment (never a `/`). The link's query and `#hash` are ignored, and a trailing `/` on the link is too. An `https://` pattern also matches the same link written with `http://`. At most 200 characters.
- `open` is an address inside the app's own view, starting with `/` (resolved against the app's view, never another app or site; no `..`, no `//`). `{url}` in it is replaced by the tapped link, URL-encoded. At most 200 characters.
- At most 16 entries. Malformed entries (a missing or wrong-shaped `match` or `open`) are dropped and the rest kept; the app itself is never refused for them.

The shell only uses a declaration from the box's own app list, only for an installed app that is running and whose page answers, and only while the owner's switch allows it (wizard-ux `wizard/app-links`, off by default). With no matching app, a stopped app or a page that fails, the link opens exactly as it would without the declaration. When two apps match, the longer (more specific) pattern wins, then the first app in the list. The App Manager copies the cleaned list to `apps.json`; the Agent Service passes it on in `/wizard/v1/apps`. Older shells ignore it.

## Home-screen pins

Optional `home_screen:` lets an app declare what the shell must do for it when the owner pins it to the phone home screen. The app opts in; the shell holds no per-app list and never infers a capability from an app's id, path or storage keys.

```yaml
home_screen:
  offline: true                    # a pin of this app may open with no connection
  position_keys: ["myapp:*:pos:*"] # localStorage keys that hold SCREEN position
  route_state: myapp               # history.state key the app restores its own route from
```

- `offline` (strict boolean). The pin opens from the shell's small offline host without a connection. The app promises to keep what it shows in a `WizOffline` replica named `<id>-` (`offline-kit.js`), so the shell can keep the pin's route and reading position in that replica with strict durability. Missing/false: a pin needs a connection.
- `position_keys` (at most 8 strings of at most 120 characters, no control characters, each with at least 3 literal characters before the first `*`; `*` is the only wildcard). Those keys hold screen position only. The shell keeps them per pin so a pin never overwrites the position of the same app opened inside the workspace. Content and preferences are not listed and stay shared.
- `route_state` (a name matching `[A-Za-z_][A-Za-z0-9_]{0,39}`). The app rebuilds its own route from that `history.state` key at boot, so the shell does not replay `popstate` for it.

If the durable journal cannot save (quota, blocked, no strict durability) the shell dispatches `wizard:presentation-save-failed` on the app's window; the app shows its own quiet inline notice, and the shell never pops anything up.

The App Manager validates the block (any non-empty declaration needs a declared `view`) and copies the normalized values to `apps.json`; the Agent Service carries them through to the shell. A malformed block drops the declaration, never the app. Unknown capabilities are ignored by older shells.

## App-to-app endpoints

`uses:` and `requires.models`/`requires.services` are connection proposals, never addresses. Grants, keys, connection modes and owner decisions are in [PERMISSIONS.md](PERMISSIONS.md). A consumer reads where a granted provider answers from `provider_endpoints[<app-id or slot:name>]` in its own `WIZARD_GRANTS_FILE`; it never guesses service names or scrapes owner-facing `apps.json` URLs. Slot grants keep the `slot:` key, not the selected provider's app ID. With no advertised endpoint the consumer reports the provider unavailable rather than inventing a fallback.

The App Manager derives the endpoint from the provider's sole `x-runtipi.is_main` compose service and its `x-runtipi.internal_port`: the first network alias if present, otherwise the service name. Give shared ingress services a unique alias (`wizard-connectors-calendar`), not a generic `ingress`. If the main service is also attached to Runtipi's main network under another logical name, Compose keeps only the injected `tipi_main_network` attachment and can drop the recipe's aliases; the App Manager then advertises the unique container name (`<app>_<store>-<service>-1`, or an explicit `container_name`). With no single main service, a `network_mode` main service, or an invalid port, nothing is derived. A provider that needs another address declares it:

```yaml
api:
  port: 8799
  path: /api
  endpoint: http://wizard-connectors-calendar:8799
```

`api.endpoint` is the advertised app-to-app base URL, not an owner-facing URL: absolute `http`/`https`, no user info, query, fragment, whitespace or `$` interpolation; a fixed path prefix is allowed and a trailing `/` is dropped. An invalid value fails the grants reconcile. An endpoint the owner wrote by hand into a consumer's grants file (for example a host-network Router) is kept.

## Packaging: source, build or image

An app says how its containers come to exist with `runtime.package`. Nobody should have to build images for two kinds of CPU to publish a small app, and an owner should be able to read what their box runs. Source is the canonical artifact; a prebuilt image is a cache.

1. **`source` (the default for new apps).** No custom image. Every service uses an official, digest-pinned, multi-arch image (`python:3.12-alpine@sha256:…`) and runs the app's own code, which the App Manager mounts read-only from the pinned commit at `${APP_SOURCE_DIR}` (the whole repo, without `.git`). Mount a subfolder with `${APP_SOURCE_DIR}/app:/app:ro`. Dependencies are vendored in the repo or there are none. Works on Intel and Apple Silicon with nothing to build.
2. **`build`.** The repo has a Dockerfile and the box builds it from the pinned commit. `build.context` is a path relative to the repo root and `dockerfile` is relative to the context, as in Compose; the App Manager points them at its pinned copy and names the result `wizard-local/<app>-<service>:<commit12>`. Every `FROM` is digest-pinned, every `pip install` uses `--require-hashes` (or `-r` a file whose lines carry `--hash=`), and nothing compiles or bundles: no `npm run build`, `cargo`, `go build`, `make` or `gcc`. Distro packages (`apk add`, `apt-get install`) from the pinned base are allowed.
3. **`image`.** A prebuilt multi-arch image (linux/amd64 + linux/arm64), required for anything heavy or compiled (ffmpeg builds, speech models, Rust, JS bundles). Publish it with the shared workflow (`humanitylabs-org/wizard-app-index/.github/workflows/app-image.yml`), which builds both architectures from the commit and tags `sha-<commit>`. The compose names it by digest.

For every package type, every `image:` in the compose (after `${VAR:-default}` resolves to its default) is pinned by digest, and no image uses `latest` or a bare version tag. On install the App Manager uses the published image when the type is `image`, builds locally when it is `build`, and mounts the source when it is `source` or `build`.

Apps without `runtime.package` still install as before. New apps declare it; the checker applies the packaging rules whenever it is present.

## Rules the checker enforces

1. Front matter parses and `wizard` is a known spec version (0.1, 0.2).
2. `id` matches `^[a-z0-9][a-z0-9-]{1,40}$`; `type` is one of the four types.
3. `version` is semver-ish; `summary` ≤ 140 characters; `license` and `source` present.
4. `runtime.config` and `runtime.compose` exist in the repo.
5. `mcp` present for agent, service and external; `skill` present for every non-view; the skill file exists and has `name` + `description` front matter.
6. `view` present for type view.
7. Every `needs` entry is a known device permission (including `home-network`), `credentials:<provider>`, a non-null default app ID, or an explicit `provides` capability from the source defaults. The spec/index checkers carry an offline snapshot of `wizard-app-manager/wam/defaults.json` (app IDs and explicit `provides` only). Slot aliases, null placeholders and a candidate's own `provides` do not extend that vocabulary. This is manifest validation, not proof a provider is installed or permission to install it.
8b. `voice_names`, if present, is a list of at most 8 nonblank strings of at most 40 Unicode characters, without control characters.
8c. `home_screen`, if present, is a mapping with only `offline` (boolean), `position_keys` (list as above) and `route_state` (name as above); a non-empty declaration requires a declared `view` with path and port.
8d. `whats_new`, if present, is one line of 1–140 characters without line breaks or control characters. It says what changed in this version, in words the owner understands. Settings > About & updates shows it next to an app's pending update and right after the update installed (wizard-ux#1191). The App Manager reads it from the App Store's copy of the app, so it always describes the version that copy installs. Apps without it show "no notes".
8e. `permissions`, if present, is a list of distinct values from `geolocation` (the only one today); anything else fails.
8f. `listing`, if present, names a file in the repo that follows [Listing](#listing). Each of these is its own named rule: the file exists; it parses as a JSON object; `listing` is 1; `headline`; `about`; the number of screenshots; their captions; every screenshot file exists next to the listing file; is a PNG, JPEG or WebP by its bytes, whatever its name; is at most 400 KB; `connect` (when present); `facts`; and at least two facts when the app declares `personal_data`. Without the key the check passes and prints `NOTE  no listing: the Store page shows only the summary`; a note never fails an app.
8a. `receives_voice_input`, if present, is a boolean; true requires a declared view with path and port.
8. `provides` entries, if present, are slot ids (`^[a-z0-9][a-z0-9-]{1,40}$`).
9. Optional online check (`--github owner/repo`): the repo has the `wizard-app` or `wizard-ai` topic.
10. `publisher`, if present, is a valid `npub1…`.
11. `category`, if present, is one of `agent`, `interface`, `app`, `system`.
12. The Runtipi compose file asks for no host-level access: no `privileged`, no `network_mode`/`pid`/`ipc`/`uts`/`userns_mode: host`, no host devices, no container-runtime socket, no host system paths (`/`, `/etc`, `/root`, `/home`, `/proc`, `/sys`, `/dev`, `/run`, `/var/run`, `/usr`, `/boot` …), no `unconfined` security options, and none of `SYS_ADMIN`, `SYS_MODULE`, `SYS_PTRACE`, `SYS_RAWIO`, `NET_ADMIN`, `DAC_READ_SEARCH`, `BPF`, `PERFMON`, `ALL` in `cap_add`. Runtipi's own `${APP_DATA_DIR}` and `${ROOT_FOLDER_HOST}/media` mounts are fine. No single `command` / `entrypoint` argument or `environment` entry is over 120,000 bytes: Linux refuses one exec string over 128 KiB (MAX_ARG_STRLEN), so the container would never start; pack inline programs (zlib+base64) or ship a file. `wam check` warns above 100,000 bytes.
13. Publisher credit (index and App Manager): an app is credited to an npub only when `publisher` names it **and** that npub signed a NIP-34 announcement whose `clone` is this repo and whose `euc` is the repo's first commit (or lists the signer in `maintainers`). Every Nostr event's id and signature are verified. With either side missing, the app is listed as unclaimed under its GitHub owner ([WIZARD_ID.md](WIZARD_ID.md#app-publishing-decisions-33)).
14. Packaging (when `runtime.package` is present): it is `source`, `build` or `image`; every compose image is digest-pinned; `source` has no `build:` and mounts `${APP_SOURCE_DIR}` read-only; `build` has a `build:` whose context stays inside the repo and a Dockerfile with digest-pinned `FROM`s, hash-locked `pip install`s and no compile or bundle steps; `image` has no `build:`.
15. Storage: no top-level volume sets `name:`; every `shares[].path` is relative and stays inside the app-data folder; every `mounts[]` names an app id, a share id and an absolute container path.
16. Installable (index only, online): every image a box pulls (each compose service with `image:` and no `build:`, after `${VAR:-default}` resolves) answers an anonymous registry pull, with a build for every architecture in `supported_architectures`. A bare `${VAR}` or `pull_policy: never` fails, since a stranger's box has no way to get that image. While a new commit's image is still being published, the index keeps the last installable commit listed; a registry outage never delists; a listed commit whose own image disappears is delisted. How and where publishers build and host images, and how often the index re-checks, are implementation choices, not part of this rule.
17. Cloud switches (DECISIONS #118, [APP_SWITCHES.md](../docs/APP_SWITCHES.md#cloud-switches-off-until-the-owner-turns-them-on-decisions-118)): each `switches.cloud` entry is a switch id with a one-line `sends` and `to`; no source file outside tests (`tests/`, `test_*.py`, `*.test.*`, `*.spec.*`) defaults a cloud switch on or writes it on (`"<id>": true`, `[<id>] = true`, `set(<id>, true)`, also through a constant holding the id); every `requires.models` feature has `switch: <a cloud switch id>` or `owner_asks: true`.
18. Direct cloud calls (DECISIONS #118, [APP_SWITCHES.md](../docs/APP_SWITCHES.md#cloud-switches-off-until-the-owner-turns-them-on-decisions-118)): every model provider host (`CLOUD_AI_HOSTS` in `tools/check_wizard_md.py`: api.anthropic.com, api.openai.com, inference.tinfoil.sh and the like) named in a source file outside tests is declared in `cloud_hosts: {<host>: {sends, <gate>}}`, with a one-line `sends` and exactly one gate: `switch: <a cloud switch id>`, `owner_asks: true` or `owner_route: true`.
19. Tinfoil only through an attesting client ([wizard-os#1623](https://github.com/humanitylabs-org/wizard-os/issues/1623); DECISIONS #118 counts Tinfoil as private only through a client that verifies its enclave): no source file outside tests names a Tinfoil host (`<host>.tinfoil.sh`, as a URL or a bare host in a constant, env default, template or comment; the help pages `tinfoil.sh`, `www.`, `docs.` and `dash.tinfoil.sh`, a tinfoil-proxy `--host` argument and an egress allowlist line excepted). A plain HTTPS call checks no enclave; reach Tinfoil through the Tinfoil app (its `/v1` box gateway or `/api/infer`), Tinfoil's SDK, or the pinned `ghcr.io/tinfoilsh/tinfoil-proxy` sidecar. An app that itself provides `private-inference` (the Tinfoil app) is the attesting client and is exempt.

## Skills: shipped skill + pointer skill

- AI-generating apps ship the versioned model/prompt/process and verification contract described in [APP_WORKFLOWS.md](APP_WORKFLOWS.md). The skill loads it before generation or delegation; a mismatch requires explicit owner approval before execution. Owner-local skills and earlier conversations cannot be the only copy.
- The app ships its own full skill (`skill:`). The agent never writes that skill from scratch. Miguel's demo showed the failure mode: without a shipped skill, Hermes wrote its own "video editing" skill from the MCP.
- The Agent Service keeps one small **pointer skill per slot** (e.g. `video-editing`): "for shorts use `defleur-video`; for long-form use `<other>`; ask if unsure". It holds routing and the owner's preferences, never the app's instructions. It is regenerated from `apps.json` on every install/update/remove, and the owner's stated preferences are kept.

## Discovery: index → local store → apps.json

- **Index (shared, `wizard-app-index`):** one public catalog at [apps.aiwizards.com](https://apps.aiwizards.com), with the store page at [aiwizards.com/wizard-apps](https://www.aiwizards.com/wizard-apps). It's a Cloudflare Worker + D1 database. It's a cache, not the source of truth: every listing is re-read from the app's own repo at a pinned commit, so the database can be dropped and rebuilt. Apps get in two ways:
  - **Publish (push):** `POST https://apps.aiwizards.com/v1/publish {"repo":"owner/name"}`, a GitHub webhook to the same URL, or the one-line GitHub Action every app repo carries. The index re-reads the repo and runs the checker; nothing in the request is trusted.
  - **Crawl (fallback):** every 10 minutes it searches the `wizard-app` topic (and `wizard-ai` during the transition) in created-date slices, so no single query hits GitHub search's 1,000-result cap. Listings are re-verified weekly; a failing or vanished repo is delisted.
  - Search: `GET /v1/search?q=&category=&slot=&type=&publisher=&arch=`. Why a repo isn't listed: `GET /v1/apps/{owner}/{repo}`.
- **Why an index, not per-box search:** a box that searches GitHub itself stops at 100 apps (one result page) and 1,000 at best (GitHub's cap), and every box re-clones every app. The index does the search once; a box only fetches the apps its owner installs. Work grows with publishes, not with apps × boxes.
- **Local store (App Manager):** on install, the App Manager fetches that one app at the commit the index lists, re-runs the checker, and writes it into Runtipi's normal per-app layout, fetching on demand inside the App Manager's thin Runtipi fork (DECISIONS #32), so there is no separate sync job.
- **Installed registry (App Manager):** on install/update/remove, write `~/.wizard-os/apps.json` (id, type, version, MCP URL, skill path, view route, provides, system, health).
- **Agent Service (Jan):** reads `apps.json`, registers each MCP with the agent, links each shipped skill, regenerates pointer skills, and injects the installed-app list into the WizardOS meta-instructions. Hermes stays unmodified.
- **Wizard UX (James):** the Apps screen searches the index and installs through the App Manager; the launcher reads `apps.json` (non-system apps) and opens views at `/apps/<id>/`.
- **`wizard` CLI:** `wizard apps list --json` reads the same file; one generic CLI, no per-app CLIs.

## MCP for apps that don't ship one

Upstream images (Speaches, Chromium, File Browser, Hermes) don't speak MCP. The pattern used by Transcriber, Browser, Secret Drop, Hermes Agent and AI Accounts:
- The main Runtipi service is a small stdlib MCP front (`mcp/front.py` + `mcp/tools.py`) on a digest-pinned `python:3.12-alpine`, inlined into the compose `command` by `mcp/inline.py` so there's no image to build.
- It serves `/mcp` and passes every other request, byte for byte, to the unchanged upstream container (`<id>-engine`), WebSockets included. Other apps keep calling the same address (`http://transcriber:8000`).
- Tools stay narrow and never handle secrets (Secret Drop's MCP creates requests with the agent's public key; AI Accounts' MCP only reports status).

## GitHub now, Nostr later

Index sources today = publish + GitHub topic crawl, with `wizard.md` at the repo root. Nostr is **added** as a third source in stages ([ROLLOUT.md](../docs/ROLLOUT.md#nostr-path-github-to-nostr-without-a-migration-day)); `wizard.md`, the local store and `apps.json` do not change, only the index gains a source. A signed NIP-34 announcement becomes another way to call publish.

How an app is found on Nostr: a NIP-34 repository announcement (kind 30617) with hashtag `["t", "wizard-app"]`. Its `clone` tag can point at GitHub, so dual-publishing needs no new hosting. The index (and the App Manager, re-checking at install) verifies every event's id and signature, keeps the newest announcement per publisher + repo id, lists a repo found on both GitHub and Nostr once, and applies rule 11. The announcement's `euc` (earliest unique commit) links copies of the same project across hosts.

Every catalog row records `commit`, `found_via` (`github` | `nostr`), `publisher` and, for Nostr, the announcement event id. Installs pin to that commit.
