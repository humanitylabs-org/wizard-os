# apps.json v1

The one list of installed Wizard apps.
- **Written by:** `wizard-app-manager`, after every install, uninstall or refresh.
- **Read by:** the Agent Service, the Wizard UX Apps screen, and `wizard apps list --json`.
- **Location:** `$WIZARD_OS_HOME/apps.json` (default `~/.wizard-os/apps.json`). Also served at `GET :8790/api/apps`.

```json
{
  "schema": 1,
  "updated_at": 1791543706,
  "store": "wizard",
  "apps": [
    {
      "id": "defleur-video",
      "name": "DeFleur Video",
      "type": "service",
      "version": "0.6.5-testing",
      "status": "running",
      "system": false,
      "summary": "Edit a talking-head video into a finished vertical short.",
      "provides": ["video-editing", "short-form-video"],
      "uses": ["transcriber", "browser", "files"],
      "needs": ["files"],
      "recommends": {"agent": "hermes", "model": "claude-opus-5-5"},
      "agent_binding": {"required": true, "purpose": "Where your recaps go"},
      "urn": "defleur-video:wizard",
      "mcp": {"url": "http://192.168.5.3:8787/mcp", "internal": "http://defleur-video:8787/mcp", "transport": "streamable-http"},
      "skill": "/home/me/.wizard-os/skills/defleur-video/SKILL.md",
      "view": null
    }
  ],
  "slots": {
    "video-editing": {"default": "defleur-video", "candidates": ["defleur-video"]}
  }
}
```

**Rules:**
- Optional `voice_names` is copied unchanged from `wizard.md`: at most 8 nonblank strings, each at most 40 Unicode characters without control characters. These are spoken names that open the app, matched case- and spacing-insensitively. Absence/`[]` means display-name matching only; readers of older registries continue to work.
- Optional `short_name` is copied from `wizard.md` when it is one line of 1-20 characters without control characters ([WIZARD_MD.md](WIZARD_MD.md#short-name)); otherwise it is left out. The Agent Service passes it on in `GET /wizard/v1/apps`, and shells show it where space is tight, falling back to `name`.
- Optional `opens_links` is the cleaned form of the `wizard.md` list of the same name ([WIZARD_MD.md](WIZARD_MD.md#links-the-app-opens)): at most 16 `{"match", "open"}` entries, each kept only when well formed, left out when none is. The Agent Service passes it on in `GET /wizard/v1/apps`; the shell opens a matching link in that app (behind wizard-ux `wizard/app-links`).
- Optional `home_screen` is the validated, normalized form of the `wizard.md` block of the same name ([WIZARD_MD.md](WIZARD_MD.md#home-screen-pins)): `offline: true`, `position_keys` and `route_state`, each present only when declared. Absence means no capability; readers of older registries continue to work.
- `view` is `null` for apps without a screen (MCP-only services such as DeFleur and hello-wizard live in the agent, not the launcher). For apps with a screen it is `{"url": "/apps/<id>/", "route": "/apps/<id>/", "upstream": "http://<host>:<port><path>"}`. `url` is what the Agent Service's `GET /wizard/v1/apps` hands the Wizard UX launcher; `upstream` is where the host proxies that route.
- Readers ignore unknown fields. Adding a field is not a version bump; removing or renaming one is.
- `status` is Runtipi's status (`running`, `stopped`, `installing`, …). Apps that are installed but missing from the compiled store still appear, with only their id, urn and status.
- `mcp.url` is reachable from the host; `mcp.internal` is reachable from containers on Runtipi's network. The Agent Service uses whichever matches where the agent runs.
- `agent_binding` is copied unchanged from `wizard.md` when the app declares one; absent otherwise. The Agent Service reads it to offer the app's "Sends its work to" picker ([AGENTS.md](AGENTS.md) section 7). The chosen agent is not stored here; it lives in the Agent Service's `app-bindings.json`.
- `skill` is a local path to the app's full skill. The Agent Service builds its own short pointer skills from `provides`.
- `grants` (top level, optional) mirrors the App Manager's app-to-app grants from `wizard-grants.json`, same objects, never keys ([PERMISSIONS.md](PERMISSIONS.md)). Display only; enforcement uses each app's own grants file.
- Writes are atomic (temp file + rename). Readers may watch the file.
