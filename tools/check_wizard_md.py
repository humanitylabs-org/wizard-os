#!/usr/bin/env python3
"""Check a repo against the wizard.md app format (v0.1/v0.2). Usage: check_wizard_md.py <repo-dir> [--github owner/repo]"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

TYPES = {"agent", "service", "view", "external"}
CATEGORIES = {"agent", "interface", "app", "system"}
BAD_CAPS = {"ALL", "SYS_ADMIN", "SYS_MODULE", "SYS_PTRACE", "SYS_RAWIO", "NET_ADMIN", "DAC_READ_SEARCH", "BPF", "PERFMON"}
HOST_PATH = re.compile(r"^/(etc|root|boot|proc|sys|dev|var/run|run|home|usr|lib|bin|sbin)(/|$)")
NEEDS = {"mic", "system-audio", "camera", "notifications", "files", "home-network"}
# Browser permissions an app frame may ask the owner for (spec/WIZARD_MD.md "Browser permissions").
PERMISSIONS = {"geolocation"}
# Connectors (owner rule, 27 Oct 2026): an app that signs in to or holds the key for an outside service is a
# Connector and must say `type: external`, or shells and the App Store shelve it under Apps/Agent apps.
CONNECTOR_SLOTS = {"ai-connection", "bank-connection", "cloudflare-connection", "web-data", "x-search"}
CONNECTOR_SLOT = re.compile(r"[a-z0-9-]+-(connection|connector)")
CONNECTOR_SUMMARY = re.compile(r"^\s*(connect|sign in to)\b", re.I)
# Linux refuses any single exec argument or environment string over MAX_ARG_STRLEN (128 KiB = 131,072 bytes), so a
# container whose `command` carries a bigger inline program never starts (humanitylabs-org/photos#9). Fail well
# before the limit and warn earlier still.
ARG_ERROR_BYTES = 120_000
ARG_WARN_BYTES = 100_000


def connector_signals(d: dict) -> list[str]:
    """Why this manifest looks like a connector (empty when it does not)."""
    why = []
    if str(d.get("id", "")).endswith("-connector"):
        why.append("id ends in -connector")
    pv = d.get("provides") if isinstance(d.get("provides"), list) else []
    slots = [str(p) for p in pv if str(p) in CONNECTOR_SLOTS or CONNECTOR_SLOT.fullmatch(str(p))]
    if slots:
        why.append("provides " + ", ".join(slots))
    if CONNECTOR_SUMMARY.match(str(d.get("summary", ""))):
        why.append("summary starts with Connect/Sign in to")
    return why


def known_dependencies() -> set[str]:
    """Match WAM: source app IDs and explicit provides, never slot aliases."""
    known = set(NEEDS)
    for app in json.loads(Path(__file__).with_name("known_dependencies.json").read_text())["apps"]:
        if app.get("app"):
            known.add(app["app"])
            known.update(app.get("provides") or [])
    return known

SPECS = {0.1, 0.2}
SLOT = re.compile(r"[a-z0-9][a-z0-9-]{1,40}")
NPUB = re.compile(r"npub1[qpzry9x8gf2tvdw0s3jn54khce6mua7l]{58}")
PACKAGES = {"source", "build", "image"}
DIGEST = re.compile(r"@sha256:[0-9a-f]{64}$")
VAR = re.compile(r"\$\{[A-Za-z_][A-Za-z0-9_]*(?::?-([^}]*))?\}")
COMPILE = re.compile(r"\b(npm|yarn|pnpm|bun) run build\b|\bcargo\b|\bgo build\b|\bmake\b|\bgcc\b|\bg\+\+|\brustc\b")


def front_matter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise ValueError("no YAML front matter")
    data = yaml.safe_load(m.group(1))
    if not isinstance(data, dict):
        raise ValueError("front matter is not a mapping")
    return data


def _exec_strings(name: str, s: dict):
    """(label, bytes) for every single string the kernel sees as one exec argument or environment entry."""
    import shlex
    for key in ("command", "entrypoint"):
        v = s.get(key)
        if isinstance(v, str):
            try:
                parts = shlex.split(v)
            except ValueError:
                parts = [v]
        elif isinstance(v, list):
            parts = [str(x) for x in v if x is not None]
        else:
            continue
        for part in parts:
            yield f"{name} {key} argument", len(part.encode())
    env = s.get("environment")
    if isinstance(env, dict):
        items = list(env.items())
    elif isinstance(env, list):
        items = [str(e).partition("=")[::2] for e in env if e is not None]
    else:
        items = []
    for k, v in items:
        yield f"{name} environment {k}", len(f"{k}={'' if v is None else v}".encode())


def _arg_message(label: str, n: int) -> str:
    return (f"{label} is {round(n / 1000)} KB; Linux refuses one argument over 128 KiB. "
            "Pack it (zlib+base64 in mcp/inline.py) or ship a file.")


def compose_arg_warnings(text: str) -> list[str]:
    """Single exec strings between ARG_WARN_BYTES and ARG_ERROR_BYTES: still start, but close to the kernel limit."""
    try:
        doc = yaml.safe_load(text) or {}
    except Exception:  # noqa: BLE001
        return []
    out = []
    for name, s in ((doc.get("services") or {}) if isinstance(doc, dict) else {}).items():
        if isinstance(s, dict):
            out += [_arg_message(label, n) for label, n in _exec_strings(name, s) if ARG_WARN_BYTES < n <= ARG_ERROR_BYTES]
    return out


def compose_risks(text: str) -> list[str]:
    """Host-level access a public, unreviewed app must never ask for (rule 12)."""
    try:
        doc = yaml.safe_load(text) or {}
    except Exception as e:  # noqa: BLE001
        return [f"compose does not parse: {e}"]
    risks = []
    for name, s in ((doc.get("services") or {}) if isinstance(doc, dict) else {}).items():
        if not isinstance(s, dict):
            continue
        if s.get("privileged"):
            risks.append(f"{name}: privileged")
        for k in ("network_mode", "pid", "ipc", "userns_mode", "uts"):
            if str(s.get(k, "")).lower() == "host":
                risks.append(f"{name}: {k}: host")
        for c in s.get("cap_add") or []:
            if str(c).upper().removeprefix("CAP_") in BAD_CAPS:
                risks.append(f"{name}: cap_add {c}")
        if s.get("devices"):
            risks.append(f"{name}: host devices")
        for o in s.get("security_opt") or []:
            if "unconfined" in str(o).lower():
                risks.append(f"{name}: security_opt {o}")
        for v in s.get("volumes") or []:
            src = v.split(":")[0] if isinstance(v, str) else str((v or {}).get("source", ""))
            if any(x in src for x in ("docker.sock", "containerd.sock", "podman.sock")):
                risks.append(f"{name}: mounts the container runtime socket")
            elif src == "/" or HOST_PATH.match(src):
                risks.append(f"{name}: mounts host path {src}")
        risks += [_arg_message(label, n) for label, n in _exec_strings(name, s) if n > ARG_ERROR_BYTES]
    return risks


def _resolved(image: str) -> str:
    """`${VAR:-default}` resolves to its default, as on a box that sets nothing."""
    return VAR.sub(lambda m: m.group(1) or "", str(image or ""))


def _inside(repo: Path, rel: str) -> bool:
    try:
        return (repo / rel).resolve().is_relative_to(repo.resolve())
    except (OSError, ValueError):
        return False


def _hash_locked(path: Path) -> bool:
    if not path.is_file():
        return False
    reqs = [ln for ln in path.read_text(errors="replace").replace("\\\n", " ").splitlines() if ln.strip() and not ln.strip().startswith("#")]
    return bool(reqs) and all("--hash=" in ln for ln in reqs)


def dockerfile_problems(repo: Path, dockerfile: Path, context: Path | None = None) -> list[str]:
    """Rule 14 for `package: build`: pinned bases, hash-locked pip, no compile or bundle steps."""
    if not dockerfile.is_file():
        return [f"no Dockerfile at {dockerfile.relative_to(repo) if _inside(repo, str(dockerfile)) else dockerfile}"]
    text = dockerfile.read_text(errors="replace").replace("\\\n", " ")
    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    args = {}
    for ln in lines:
        m = re.match(r"(?i)ARG\s+([A-Za-z_][A-Za-z0-9_]*)=(\S+)", ln)
        if m:
            args[m.group(1)] = m.group(2)
    context = context or dockerfile.parent
    copies: dict[str, str] = {}  # in-image path -> path in the build context
    for ln in lines:
        m = re.match(r"(?i)(?:COPY|ADD)\s+(?:--\S+\s+)*(\S+)\s+(\S+)$", ln)
        if m:
            src, dst = m.group(1), m.group(2)
            copies[dst.rstrip("/") + "/" + Path(src).name if dst.endswith("/") else dst] = src
    stages, bad = set(), []
    for ln in lines:
        m = re.match(r"(?i)FROM\s+(?:--\S+\s+)*(\S+)(?:\s+AS\s+(\S+))?", ln)
        if m:
            img = re.sub(r"\$\{?([A-Za-z_][A-Za-z0-9_]*)\}?", lambda v: args.get(v.group(1), ""), m.group(1))
            if img.lower() not in stages and img != "scratch" and not DIGEST.search(img):
                bad.append(f"FROM {m.group(1)} is not pinned by digest")
            if m.group(2):
                stages.add(m.group(2).lower())
            continue
        if re.match(r"(?i)RUN\b", ln):
            if COMPILE.search(ln):
                bad.append(f"compiles or bundles on the box: {ln[:80]}")
            for part in re.split(r"&&|;", ln):
                if "pip install" in part and "--require-hashes" not in part:
                    reqs = re.findall(r"(?:-r|--requirement)\s+(\S+)", part)
                    if not reqs or not all(_hash_locked(context / copies.get(r, r).lstrip("/")) for r in reqs):
                        bad.append(f"pip install is not hash-locked: {part.strip()[:80]}")
    return bad


def packaging_problems(repo: Path, package: str, compose_text: str) -> list[str]:
    """Rule 14: how the app's containers come to exist (source, build or image)."""
    if package not in PACKAGES:
        return [f"runtime.package must be source, build or image, not {package!r}"]
    try:
        doc = yaml.safe_load(compose_text) or {}
    except Exception as e:  # noqa: BLE001
        return [f"compose does not parse: {e}"]
    services = {n: s for n, s in ((doc.get("services") or {}) if isinstance(doc, dict) else {}).items() if isinstance(s, dict)}
    bad, mounted, builds = [], False, {n: s["build"] for n, s in services.items() if s.get("build")}
    for n, s in services.items():
        if n not in builds and not DIGEST.search(_resolved(s.get("image", ""))):
            bad.append(f"{n}: image {s.get('image')!r} is not pinned by digest (name@sha256:...)")
        for v in s.get("volumes") or []:
            src, opts = (v.split(":")[0], v.split(":")[2:]) if isinstance(v, str) else (str((v or {}).get("source", "")), ["ro"] if (v or {}).get("read_only") else [])
            if src.startswith("${APP_SOURCE_DIR}"):
                mounted = True
                if "ro" not in ",".join(opts).split(","):
                    bad.append(f"{n}: ${{APP_SOURCE_DIR}} must be mounted read-only (:ro)")
    if package == "source":
        if builds:
            bad.append(f"source apps build nothing; remove build: from {', '.join(builds)}")
        if not mounted:
            bad.append("source apps mount their code: add ${APP_SOURCE_DIR}[/subdir]:/app:ro to a service")
    elif package == "image":
        if builds:
            bad.append(f"image apps use their published image; remove build: from {', '.join(builds)}")
    else:
        if not builds:
            bad.append("build apps need a build: section (context relative to the repo root)")
        for n, b in builds.items():
            b = {"context": b} if isinstance(b, str) else (b or {})
            ctx = str(b.get("context") or ".")
            if VAR.search(ctx) or ctx.startswith("/") or not _inside(repo, ctx):
                bad.append(f"{n}: build.context {ctx!r} must be a path inside the repo")
                continue
            df = str(b.get("dockerfile") or "Dockerfile")
            if not _inside(repo / ctx, df):
                bad.append(f"{n}: build.dockerfile {df!r} must stay inside the context")
                continue
            bad += [f"{n}: {p}" for p in dockerfile_problems(repo, repo / ctx / df, repo / ctx)]
    return bad


"""Rule 15, shared verbatim by the spec checker and WAM."""
def storage_problems(manifest: dict, compose: dict) -> list[str]:
    import re
    ident = re.compile(r'[a-z0-9][a-z0-9-]{1,40}')
    def relative(p):
        return (isinstance(p, str) and bool(p) and not p.startswith('/')
                and not any(x in ('', '.', '..') for x in p.split('/'))
                and not any(x in p for x in ('\\', '$', ':', ','))
                and not any(ord(c) < 32 or ord(c) == 127 for c in p))
    def absolute(p):
        return isinstance(p, str) and p.startswith('/') and p != '/' and relative(p[1:])
    bad = []
    volumes = compose.get('volumes', {})
    if not isinstance(volumes, dict):
        bad.append('volumes must be a mapping')
    else:
        for name, opts in volumes.items():
            if not isinstance(name, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', name) or name in ('.', '..'):
                bad.append('invalid volume id')
            if opts is not None and not isinstance(opts, dict):
                bad.append(f'{name}: volume options must be a mapping')
            elif opts and ('name' in opts or opts.get('external') or opts.get('driver') or opts.get('driver_opts')):
                bad.append(f'{name}: fixed name, external and custom-driver volumes are not portable; use shares')
    for field, keys in (('shares', {'id', 'path'}), ('mounts', {'app', 'share', 'path'})):
        rows = manifest.get(field, [])
        if not isinstance(rows, list):
            bad.append(f'{field} must be a list'); continue
        seen = set()
        for row in rows:
            if not isinstance(row, dict) or set(row) != keys:
                bad.append(f'{field}: expected {sorted(keys)}'); continue
            ids = ['id'] if field == 'shares' else ['app', 'share']
            if not all(isinstance(row[k], str) and ident.fullmatch(row[k]) for k in ids):
                bad.append(f'{field}: invalid id')
            if not (relative(row['path']) if field == 'shares' else absolute(row['path'])):
                bad.append(f'{field}: unsafe path')
            key = row['id'] if field == 'shares' else row['path']
            if not isinstance(key, str) or key in seen:
                bad.append(f'{field}: duplicate or invalid id/path')
            else:
                seen.add(key)
    return bad


def whats_new_ok(value: object) -> bool:
    """`whats_new`: one line (1-140 characters, no line breaks or control characters) saying what changed in this
    version, shown to the owner next to the update in Settings > About & updates."""
    return isinstance(value, str) and bool(value.strip()) and len(value) <= 140 and not re.search(r"[\x00-\x1f\x7f]", value)


def voice_names(manifest: dict) -> list[str]:
    """Spoken names that open this app; absence is backward compatible."""
    names = manifest.get("voice_names", [])
    if (not isinstance(names, list) or len(names) > 8 or
            any(not isinstance(n, str) or not n.strip() or len(n) > 40 or
                any(ord(c) < 32 or ord(c) == 127 for c in n) for n in names)):
        raise ValueError("voice_names must be a list of at most 8 nonblank strings, each at most 40 characters, without controls")
    return list(names)


def permissions_ok(value: object) -> bool:
    """`permissions`: a list of distinct browser permissions from PERMISSIONS; absent or [] means none."""
    return (isinstance(value, list) and all(isinstance(v, str) and v in PERMISSIONS for v in value)
            and len(set(value)) == len(value))


# The app's listing (spec/WIZARD_MD.md "Listing", rule 8f): what the Store page and the app's first-open screen show.
LISTING_IMAGE_BYTES = 400_000
NO_LISTING_NOTE = "no listing: the Store page shows only the summary"


def _listing_text(value: object, limit: int, lines: bool = False) -> bool:
    """1 to `limit` characters of plain text, not blank, no control characters; line breaks only when `lines`."""
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        return False
    return not re.search(r"[\x00-\x1f\x7f-\x9f\u2028\u2029]", value.replace("\n", "") if lines else value)


def _repo_file(repo: Path, rel: object) -> Path | None:
    """The file at a relative path inside the repo; None when missing, outside the repo or reached through a symlink."""
    if not isinstance(rel, str) or not rel or "\0" in rel or Path(rel).is_absolute():
        return None
    p = repo / rel
    try:
        return p if p.is_file() and p.resolve() == repo.resolve() / rel else None
    except (OSError, RuntimeError):
        return None


def _is_listing_image(path: Path) -> bool:
    """PNG, JPEG or WebP by its first bytes, whatever the file is called."""
    with path.open("rb") as f:
        head = f.read(12)
    return head.startswith((b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff")) or (head[:4] == b"RIFF" and head[8:12] == b"WEBP")


def listing_results(repo: Path, d: dict) -> list[tuple[str, bool, str]]:
    """Rule 8f: one named result per rule for the file `listing:` names; empty when the app has no listing."""
    if "listing" not in d:
        return []
    out: list[tuple[str, bool, str]] = []
    path = _repo_file(repo, d["listing"])
    out.append(("listing file exists", path is not None,
                f"{repr(d['listing'])[:80]}: must be the relative path of a real file in this repo"))
    if path is None:
        return out
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
        problem = "" if isinstance(doc, dict) else "not a JSON object"
    except (ValueError, RecursionError) as e:
        doc, problem = None, str(e)[:120]
    out.append(("listing parses as a JSON object", not problem, problem))
    if problem:
        return out

    def items(key: str) -> list:
        return doc[key] if isinstance(doc.get(key), list) else []

    def listed(name: str, key: str, low: int, high: int, item_ok=None) -> None:
        """One rule for a list field: its length, and each item when `item_ok` is given."""
        bad = [str(n) for n, i in enumerate(items(key), 1) if item_ok and not item_ok(i)]
        found = f"{len(doc[key])} items" if isinstance(doc.get(key), list) else f"{key} is not a list"
        ok = isinstance(doc.get(key), list) and low <= len(doc[key]) <= high and not bad
        out.append((name, ok, found + (f"; item {', '.join(bad)} breaks a rule" if bad else "")))

    def pair(first: str, first_max: int, second: str, second_max: int, lines: bool = False):
        return lambda i: (isinstance(i, dict) and _listing_text(i.get(first), first_max)
                          and _listing_text(i.get(second), second_max, lines))

    version, headline = doc.get("listing"), doc.get("headline")
    out.append(("listing version is 1", type(version) is int and version == 1, repr(version)[:60]))
    out.append(("listing headline is one line of 1-80 chars", _listing_text(headline, 80),
                f"{len(headline)} chars" if isinstance(headline, str) else repr(headline)[:60]))
    listed("listing about is 1-3 paragraphs of 1-400 chars", "about", 1, 3, lambda p: _listing_text(p, 400, lines=True))

    shots = items("screenshots")
    listed("listing has 2-6 screenshots", "screenshots", 2, 6)
    captions = [str(n) for n, s in enumerate(shots, 1) if not (isinstance(s, dict) and _listing_text(s.get("caption"), 80))]
    out.append(("listing screenshot captions are one line of 1-80 chars", not captions, "item " + ", ".join(captions)))
    missing, wrong, big = [], [], []
    for shot in shots:
        name = shot.get("file") if isinstance(shot, dict) else None
        # A bare file name: the picture sits in the same folder as the listing file.
        bare = isinstance(name, str) and "/" not in name and "\\" not in name
        image = _repo_file(repo, str(Path(d["listing"]).parent / name)) if bare else None
        if image is None:
            missing.append(repr(name)[:60])
            continue
        if not _is_listing_image(image):
            wrong.append(name)
        if image.stat().st_size > LISTING_IMAGE_BYTES:
            big.append(f"{name} is {image.stat().st_size:,} bytes")
    out.append(("listing screenshots exist next to the listing file", not missing, ", ".join(missing)))
    out.append(("listing screenshots are PNG, JPEG or WebP", not wrong, ", ".join(wrong)))
    out.append(("listing screenshots are at most 400 KB", not big, ", ".join(big)))

    if "connect" in doc:
        listed("listing connect is 1-16 items with name (1-40 chars) and how (1-80)", "connect", 1, 16, pair("name", 40, "how", 80))
    listed("listing has 2-6 facts with q (1-60 chars) and a (1-320)", "facts", 2, 6, pair("q", 60, "a", 320, lines=True))
    personal = d.get("personal_data")
    if personal is True or (isinstance(personal, str) and personal.strip()):
        out.append(("listing of an app with personal_data has at least 2 facts", len(items("facts")) >= 2,
                    f"{len(items('facts'))} facts: say at least where the data is kept and what the agent can see"))
    return out


def notes(repo: Path) -> list[str]:
    """Things worth telling the app's author that never fail the check."""
    try:
        d = front_matter((repo / "wizard.md").read_text())
    except (OSError, ValueError, yaml.YAMLError):
        return []
    return [] if "listing" in d else [NO_LISTING_NOTE]


HOME_SCREEN_KEYS = {"offline", "position_keys", "route_state"}
HOME_SCREEN_ROUTE = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,39}")


def home_screen(manifest: dict) -> dict:
    """Home-screen pin capabilities the app declares for itself; absence is backward compatible.

    Returns only what was declared: offline (true), position_keys (patterns) and route_state (a name).
    """
    if "home_screen" not in manifest:
        return {}
    hs = manifest["home_screen"]  # a present null is malformed, not absent
    if not isinstance(hs, dict) or set(hs) - HOME_SCREEN_KEYS:
        raise ValueError("home_screen must be a mapping with only offline, position_keys and route_state")
    out: dict = {}
    if "offline" in hs:
        if type(hs["offline"]) is not bool:
            raise ValueError("home_screen.offline must be a boolean")
        if hs["offline"]:
            out["offline"] = True
    if "position_keys" in hs:
        keys = hs["position_keys"]
        if (not isinstance(keys, list) or len(keys) > 8 or
                any(not isinstance(k, str) or len(k) > 120 or any(ord(c) < 32 or ord(c) == 127 for c in k)
                    or len(k.split("*", 1)[0]) < 3 for k in keys)):
            raise ValueError("home_screen.position_keys must be at most 8 strings of at most 120 characters, "
                             "without controls, each with at least 3 literal characters before the first '*'")
        if keys:
            out["position_keys"] = list(keys)
    if "route_state" in hs:
        rs = hs["route_state"]
        if not isinstance(rs, str) or not HOME_SCREEN_ROUTE.fullmatch(rs):
            raise ValueError("home_screen.route_state must be a name matching [A-Za-z_][A-Za-z0-9_]{0,39}")
        out["route_state"] = rs
    return out


# Cloud switches (DECISIONS #118, wizard-os#1617): a switch whose feature sends personal data off the box is declared in
# `switches.cloud`; it is off by default and only the owner's own flip turns it on. Source that writes it on (a
# default, an adoption or a migration) fails, and so does a model feature no cloud switch or owner tap gates.
CLOUD_SKIP_DIRS = {".git", "node_modules", "vendor", "_vendor", "tests", "test", "__tests__", "e2e", "qa", "docs",
                   "fixtures", "examples", ".github"}
CLOUD_SUFFIXES = {".py", ".js", ".mjs", ".cjs", ".ts", ".json", ".sh", ".go", ".rb", ".yml", ".yaml", ".toml"}
CLOUD_TEST_FILE = re.compile(r"(^test_.*\.py$|_test\.py$|\.(test|spec)\.[a-z]+$)")
TRUE = r"(?:True|true)\b"


def cloud_switches(manifest: dict) -> object:
    s = manifest.get("switches")
    return s.get("cloud") if isinstance(s, dict) else None


def cloud_shape_problems(cloud: object) -> list[str]:
    if not isinstance(cloud, dict) or not cloud:
        return ["switches.cloud must map each switch id to {sends, to}"]
    out = []
    for sid, v in cloud.items():
        if not SLOT.fullmatch(str(sid)):
            out.append(f"{sid}: not a switch id")
        elif not (isinstance(v, dict) and set(v) <= {"sends", "to"} and all(isinstance(v.get(k), str) and str(v.get(k)).strip() for k in ("sends", "to"))):
            out.append(f"{sid}: needs sends and to (one line each)")
    return out


def _cloud_sources(repo: Path):
    found = []
    for top, dirs, names in os.walk(repo):  # skipped folders are pruned, never walked (node_modules, .git)
        dirs[:] = [x for x in dirs if x not in CLOUD_SKIP_DIRS]
        found += [Path(top) / n for n in names]
    for p in sorted(found):
        rel = p.relative_to(repo)
        if not p.is_file():
            continue
        if p.suffix not in CLOUD_SUFFIXES or CLOUD_TEST_FILE.search(p.name):
            continue
        try:
            if p.stat().st_size > 2_000_000:
                continue
            yield str(rel), p.read_text(errors="replace")
        except OSError:
            continue


def cloud_write_problems(repo: Path, ids: list[str]) -> list[str]:
    """Where source turns a cloud switch on by itself: a default of true, or a literal write of true (switches files,
    adoption, migration). The owner-flip handler writes the posted value, never a literal true, so it never matches."""
    files = list(_cloud_sources(repo))
    out = []
    for sid in ids:
        lit = rf"""['"]{re.escape(sid)}['"]"""
        names = set()
        for _, text in files:
            names.update(re.findall(rf"(?m)^\s*(?:export\s+)?(?:const\s+|let\s+|var\s+)?([A-Za-z_]\w*)\s*(?::\s*\w+\s*)?=\s*{lit}\s*;?\s*(?:#.*|//.*)?$", text))
        key = "(?:" + "|".join([lit] + [rf"\b{re.escape(n)}\b" for n in sorted(names)]) + ")"
        writes = [rf"{key}\s*:\s*{TRUE}", rf"\[\s*{key}\s*\]\s*=\s*{TRUE}", rf"\(\s*{key}\s*,\s*(?:on\s*=\s*)?{TRUE}"]
        idkey = re.compile(rf"""['"]?\bid['"]?\s*[:=]\s*{key}""")
        default_true = re.compile(rf"""['"]?\bdefault['"]?\s*[:=]\s*{TRUE}""")
        for rel, text in files:
            for pat in writes:
                for m in re.finditer(pat, text):
                    out.append(f"{rel}:{text.count(chr(10), 0, m.start()) + 1} writes {sid} on")
            for m in idkey.finditer(text):
                start = max(text.rfind("{", 0, m.start()), text.rfind("(", 0, m.start()), m.start() - 400)
                end = text.find("}", m.end())
                end = min(end if end >= 0 else len(text), m.end() + 600)
                nxt = re.search(r"""['"]?\bid['"]?\s*[:=]""", text[m.end():end])
                region = text[start:m.end() + nxt.start() if nxt else end]
                if default_true.search(region):
                    out.append(f"{rel}:{text.count(chr(10), 0, m.start()) + 1} {sid} defaults on")
    return sorted(set(out))


def model_gate_problems(manifest: dict) -> list[str]:
    req = manifest.get("requires")
    models = req.get("models") if isinstance(req, dict) else None
    if not isinstance(models, dict):
        return []
    cloud = cloud_switches(manifest)
    ids = set(cloud) if isinstance(cloud, dict) else set()
    out = []
    for name, f in models.items():
        f = f if isinstance(f, dict) else {}
        if f.get("owner_asks") is True:  # private_data narrows the providers; Tinfoil is still a cloud (#118)
            continue
        if f.get("switch") not in ids:
            out.append(f"{name}: name its cloud switch (switch: <id in switches.cloud>) or owner_asks: true")
    return out


# Tinfoil only through an attesting client (wizard-os#1623; DECISIONS #118: Tinfoil is private only through a client
# that verifies its enclave). That is the Tinfoil app, Tinfoil's SDK, or the pinned tinfoil-proxy, none of which needs
# a Tinfoil host name in app source. A plain HTTPS call to a Tinfoil host checks nothing, so source outside tests must
# not name one, as a URL or as a bare host (a constant, an env default, a template), comments included. Not calls: the
# help pages, a tinfoil-proxy `--host` argument (the proxy attests it) and an egress allowlist. An app that itself
# provides `private-inference` (the Tinfoil app) is the attesting client and is not scanned.
TINFOIL_HOST = re.compile(r"(?<![a-z0-9.@-])((?:[a-z0-9-]+\.)*tinfoil\.sh)(?![a-z0-9-]|\.[a-z0-9])", re.I)
TINFOIL_NOT_A_CALL = {"tinfoil.sh", "www.tinfoil.sh", "docs.tinfoil.sh", "dash.tinfoil.sh"}  # web pages, help links
TINFOIL_ATTESTED_LINE = re.compile(r"--host\b|allowlist", re.I)  # tinfoil-proxy's upstream, an egress allowlist


def tinfoil_direct_problems(repo: Path, manifest: dict) -> list[str]:
    provides = manifest.get("provides")
    if isinstance(provides, list) and "private-inference" in provides:
        return []
    out = []
    for rel, text in _cloud_sources(repo):
        for m in TINFOIL_HOST.finditer(text):
            host = m.group(1).lower()
            start = text.rfind("\n", 0, m.start()) + 1
            end = text.find("\n", m.end())
            if host in TINFOIL_NOT_A_CALL or TINFOIL_ATTESTED_LINE.search(text[start:end if end >= 0 else len(text)]):
                continue
            out.append(f"{rel}:{text.count(chr(10), 0, m.start()) + 1} names {host}")
    return sorted(set(out))


# Direct calls to a cloud AI host (DECISIONS #118, wizard-os#1617): an app that talks to a model provider's API itself,
# not through a `requires.models` feature, declares each host it calls in `cloud_hosts` with what it sends and its gate.
CLOUD_AI_HOSTS = ("api.anthropic.com", "api.openai.com", "inference.tinfoil.sh", "generativelanguage.googleapis.com",
                  "aiplatform.googleapis.com", "openrouter.ai", "api.mistral.ai", "api.groq.com", "api.together.xyz",
                  "api.deepseek.com", "api.x.ai", "api.cohere.com", "api.cohere.ai", "api.perplexity.ai",
                  "api.fireworks.ai", "api.replicate.com", "api.elevenlabs.io", "api.deepgram.com", "api.assemblyai.com")
CLOUD_HOST_RE = re.compile(r"(?<![\w.-])(" + "|".join(re.escape(h) for h in CLOUD_AI_HOSTS) + r")(?![\w-]|\.[\w-])")
CLOUD_GATES = ("switch", "owner_asks", "owner_route")


def cloud_host_shape_problems(manifest: dict) -> list[str]:
    hosts = manifest.get("cloud_hosts")
    if not isinstance(hosts, dict) or not hosts:
        return ["cloud_hosts must map each host to {sends, and one of switch, owner_asks, owner_route}"]
    cloud = cloud_switches(manifest)
    ids = set(cloud) if isinstance(cloud, dict) else set()
    out = []
    for host, v in hosts.items():
        if not isinstance(v, dict) or not set(v) <= {"sends", *CLOUD_GATES} \
                or not isinstance(v.get("sends"), str) or not v["sends"].strip() or "\n" in v["sends"]:
            out.append(f"{host}: needs sends (one line) and one gate")
            continue
        gates = [g for g in CLOUD_GATES if g in v]
        if len(gates) != 1:
            out.append(f"{host}: name exactly one gate (switch, owner_asks or owner_route)")
        elif gates[0] == "switch" and v["switch"] not in ids:
            out.append(f"{host}: switch {v['switch']} is not in switches.cloud")
        elif gates[0] != "switch" and v[gates[0]] is not True:
            out.append(f"{host}: {gates[0]} must be true")
    return out


def cloud_host_problems(repo: Path, manifest: dict) -> list[str]:
    """Each cloud AI host named in source outside tests that cloud_hosts does not declare, with its file:line."""
    declared = manifest.get("cloud_hosts") if isinstance(manifest.get("cloud_hosts"), dict) else {}
    out = []
    for rel, text in _cloud_sources(repo):
        for m in CLOUD_HOST_RE.finditer(text):
            if m.group(1) not in declared:
                out.append(f"{rel}:{text.count(chr(10), 0, m.start()) + 1} calls {m.group(1)}")
    return sorted(set(out))


def check(repo: Path, github: str | None = None) -> list[tuple[str, bool, str]]:
    out: list[tuple[str, bool, str]] = []

    def rule(name: str, ok: bool, detail: str = "") -> None:
        out.append((name, bool(ok), detail))

    f = repo / "wizard.md"
    if not f.is_file():
        rule("wizard.md present", False, str(f))
        return out
    rule("wizard.md present", True)
    try:
        d = front_matter(f.read_text())
    except Exception as e:  # noqa: BLE001 - report as a failed rule
        rule("front matter parses", False, str(e))
        return out
    rule("front matter parses", True)
    if "voice_names" in d:
        try:
            voice_names(d)
            rule("voice_names valid", True)
        except ValueError as e:
            rule("voice_names valid", False, str(e))
    if "home_screen" in d:
        try:
            declared = home_screen(d)
            rule("home_screen valid", True)
            if declared:
                hv = d.get("view")
                rule("home screen has a declared view", isinstance(hv, dict) and bool(hv.get("path")) and bool(hv.get("port")), str(hv))
        except ValueError as e:
            rule("home_screen valid", False, str(e))
    rule("spec version known", d.get("wizard") in SPECS, str(d.get("wizard")))
    rule("id valid", bool(re.fullmatch(r"[a-z0-9][a-z0-9-]{1,40}", str(d.get("id", "")))), str(d.get("id")))
    t = d.get("type")
    rule("type valid", t in TYPES, str(t))
    why = connector_signals(d)
    if why:
        rule("connector apps are type external", t == "external", f"type {t}; " + "; ".join(why))
    rule("version valid", bool(re.fullmatch(r"\d+\.\d+\.\d+([-+.][\w.]+)?", str(d.get("version", "")))), str(d.get("version")))
    s = str(d.get("summary", ""))
    rule("summary 1-140 chars", 0 < len(s) <= 140, f"{len(s)} chars")
    rule("license and source", bool(d.get("license")) and bool(d.get("source")))
    rt = d.get("runtime") or {}
    for key in ("config", "compose"):
        p = rt.get(key)
        rule(f"runtime.{key} exists", bool(p) and (repo / p).is_file(), str(p))
    cfg_path = repo / str(rt.get("config") or "")
    if rt.get("config") and cfg_path.is_file():
        import time as _t
        try:
            cfg = json.loads(cfg_path.read_text())
            now_ms = int(_t.time() * 1000)
            bad_ts = [k for k in ("created_at", "updated_at") if isinstance(cfg.get(k), (int, float)) and cfg[k] > now_ms]
            rule("runtipi config id matches", cfg.get("id") == d.get("id"), f"{cfg.get('id')} vs {d.get('id')}")
            rule("runtipi timestamps not in future", not bad_ts, ", ".join(bad_ts))
        except Exception as e:  # noqa: BLE001
            rule("runtipi config parses", False, str(e))
    if t in {"agent", "service", "external"}:
        m = d.get("mcp") or {}
        rule("mcp declared", bool(m.get("path")) and bool(m.get("port")), json.dumps(m))
    if t != "view":
        sk = d.get("skill")
        ok, detail = False, str(sk)
        if sk and (repo / sk).is_file():
            try:
                sfm = front_matter((repo / sk).read_text())
                ok = bool(sfm.get("name")) and bool(sfm.get("description"))
                detail = sfm.get("name", "")
            except Exception as e:  # noqa: BLE001
                detail = str(e)
        rule("skill ships with name+description", ok, detail)
    if t == "view":
        v = d.get("view") or {}
        rule("view declared", bool(v.get("path")) and bool(v.get("port")), json.dumps(v))
    bad = [n for n in d.get("needs") or [] if n not in known_dependencies() and not str(n).startswith("credentials:")]
    rule("needs known", not bad, ", ".join(map(str, bad)))
    if "whats_new" in d:
        wn = d["whats_new"]
        rule("whats_new is one line of 1-140 chars", whats_new_ok(wn), repr(wn)[:60])
    if "permissions" in d:
        pm = d["permissions"]
        rule("permissions are known (geolocation)", permissions_ok(pm), repr(pm)[:60])
    if "receives_voice_input" in d:
        rv = d["receives_voice_input"]
        rule("receives_voice_input is boolean", type(rv) is bool, repr(rv))
        if rv is True:
            voice_view = d.get("view")
            rule("voice input has a declared view", isinstance(voice_view, dict) and bool(voice_view.get("path")) and bool(voice_view.get("port")), str(voice_view))
    if d.get("provides") is not None:
        pv = d.get("provides")
        badp = [p for p in (pv if isinstance(pv, list) else [pv]) if not SLOT.fullmatch(str(p))]
        rule("provides are slot ids", isinstance(pv, list) and not badp, ", ".join(map(str, badp)))
    if d.get("category") is not None:
        rule("category is agent, interface, app or system", d.get("category") in CATEGORIES, str(d.get("category")))
    if d.get("icon") is not None:
        ic = repo / str(d.get("icon"))
        rule("icon exists (png/jpg)", ic.is_file() and ic.suffix.lower() in {".png", ".jpg", ".jpeg"}, str(d.get("icon")))
    out += listing_results(repo, d)
    comp = repo / str(rt.get("compose") or "")
    if rt.get("compose") and comp.is_file():
        risks = compose_risks(comp.read_text())
        rule("container asks for no host-level access", not risks, "; ".join(risks))
        if "package" in rt:
            probs = packaging_problems(repo, str(rt.get("package")), comp.read_text())
            rule(f"packaging ({rt.get('package')}) follows the rules", not probs, "; ".join(probs))
    if d.get("agent_binding") is not None:
        ab = d.get("agent_binding")
        ok = ab is True or (isinstance(ab, dict) and set(ab) <= {"required", "purpose"}
                            and isinstance(ab.get("required", False), bool) and len(str(ab.get("purpose", ""))) <= 120)
        rule("agent_binding is true or {required, purpose}", ok, json.dumps(ab))
    try:
        probs = storage_problems(d, yaml.safe_load(comp.read_text()) if comp.is_file() else {})
    except Exception as e:
        probs = [str(e)]
    rule("storage (rule 15)", not probs, "; ".join(probs))
    cloud = cloud_switches(d)
    if cloud is not None:
        probs = cloud_shape_problems(cloud)
        rule("cloud switches declare sends and to", not probs, "; ".join(probs))
        if not probs:
            probs = cloud_write_problems(repo, [str(k) for k in cloud] if isinstance(cloud, dict) else [])
            rule("cloud switches are off until the owner turns them on (DECISIONS #118)", not probs, "; ".join(probs)[:300])
    probs = tinfoil_direct_problems(repo, d)
    rule("Tinfoil only through the Tinfoil app or another attesting client (wizard-os#1623)", not probs,
         ("; ".join(probs)[:300] + ": use the Tinfoil app, Tinfoil's SDK or the pinned tinfoil-proxy") if probs else "")
    probs = model_gate_problems(d)
    if probs or (isinstance(d.get("requires"), dict) and d["requires"].get("models")):
        rule("model features are gated by a cloud switch or the owner's tap (DECISIONS #118)", not probs, "; ".join(probs))
    probs = cloud_host_shape_problems(d) if "cloud_hosts" in d else []
    probs += cloud_host_problems(repo, d) if not probs else []
    if probs or "cloud_hosts" in d:
        rule("calls to cloud AI hosts are declared and gated (DECISIONS #118)", not probs, "; ".join(probs)[:300])
    if d.get("publisher") is not None:
        rule("publisher is an npub", bool(NPUB.fullmatch(str(d.get("publisher")))), str(d.get("publisher")))
    if github:
        r = subprocess.run(["gh", "api", f"repos/{github}/topics", "--jq", ".names"], capture_output=True, text=True)
        topics = set(re.findall(r'"([^"]+)"', r.stdout))
        rule("GitHub topic wizard-app (or wizard-ai during the transition)", bool(topics & {"wizard-app", "wizard-ai"}), r.stdout.strip() or r.stderr.strip())
    return out


def main() -> int:
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2
    gh = args[args.index("--github") + 1] if "--github" in args else None
    results = check(Path(args[0]), gh)
    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  ({detail})" if detail and not ok else ""))
    for note in notes(Path(args[0])):
        print(f"NOTE  {note}")
    passed = all(ok for _, ok, _ in results)
    print("COMPATIBLE" if passed else "NOT COMPATIBLE")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
