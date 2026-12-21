#!/usr/bin/env python3
"""STATUS.md: what WizardOS can do today, rewritten every time For everyone (releases/stable) moves (wizard-os#1783).

    python3 tools/status_md.py write                  # rewrite STATUS.md from releases/, GitHub and the source file
    python3 tools/status_md.py write --offline        # same, keeping the gaps already in STATUS.md (no GitHub)
    python3 tools/status_md.py print                  # print it instead of writing

The release train (`release_train.py run`, the promote step used by release-cut.yml and release-promote.yml) runs
`write` right after `promote_stable.py promote` and commits STATUS.md with the promotion, so it never goes stale.
Release numbers come from releases/stable, releases/latest, releases/<v>.json and releases/promotions/<v>.json; the
known gaps are open `release-blocker` issues and open `goal` issues anywhere in the org (`gh search issues`). The
hand-written parts (who can install, what works) live in docs/STATUS.source.md; edit them there, never in STATUS.md.
When GitHub can't be read the previous gaps are kept and marked as not refreshed: this script never fails a promotion.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORG = "humanitylabs-org"
SOURCE = Path("docs") / "STATUS.source.md"
OUT = Path("STATUS.md")
HAND_SECTIONS = ("Who can install it today", "What works now")
GAPS_START, GAPS_END = "<!-- gaps:start -->", "<!-- gaps:end -->"


def _read(p: Path) -> str | None:
    try:
        return p.read_text().strip()
    except OSError:
        return None


def _json(p: Path) -> dict:
    try:
        got = json.loads(p.read_text())
    except (OSError, ValueError):
        return {}
    return got if isinstance(got, dict) else {}


def _day(stamp) -> str:
    """'2026-12-20T07:03:11Z' or '2026-12-20' -> '20 Dec 2026'; anything else -> ''."""
    s = str(stamp or "").strip()
    try:
        d = datetime.fromisoformat(s.replace("Z", "+00:00")) if "T" in s else datetime.strptime(s[:10], "%Y-%m-%d")
    except ValueError:
        return ""
    return f"{d.day} {d:%b %Y}"


def releases(root: Path) -> dict:
    """The two channels: version and date of each, plus the phone app, from releases/ only (no network)."""
    rel = root / "releases"
    stable, latest = _read(rel / "stable") or "", _read(rel / "latest") or ""
    promo = _json(rel / "promotions" / f"{stable}.json")
    phone = _json(rel / "phone" / "latest.json")
    return {
        "stable": stable,
        "stable_date": _day(promo.get("promoted_at")) or _day(_json(rel / f"{stable}.json").get("date")),
        "latest": latest,
        "latest_date": _day(_json(rel / f"{latest}.json").get("date")),
        "phone": str(phone.get("versionName") or ""),
    }


def _order(row: dict) -> tuple:
    """Repo, then issue number (so #1000 comes after #999)."""
    m = re.search(r"github\.com/([^/]+/[^/]+)/issues/(\d+)", row["url"])
    return (m.group(1), int(m.group(2))) if m else (row["url"], 0)


def _search(label: str) -> list[dict]:
    p = subprocess.run(["gh", "search", "issues", "--owner", ORG, "--label", label, "--state", "open",
                        "--json", "url,title", "--limit", "100"], capture_output=True, text=True, timeout=120)
    if p.returncode:
        raise RuntimeError((p.stderr or p.stdout).strip()[-200:] or f"gh exited {p.returncode}")
    got = json.loads(p.stdout or "null")
    if not isinstance(got, list):
        raise RuntimeError("gh gave no list")
    return sorted(({"title": str(x.get("title", "")).strip(), "url": str(x.get("url", ""))} for x in got),
                  key=_order)


def fetch_gaps() -> dict:
    return {"blockers": _search("release-blocker"), "goals": _search("goal")}


def hand_sections(source: str) -> dict[str, str]:
    """The '## ' sections of docs/STATUS.source.md, by heading (HTML comments dropped)."""
    text = re.sub(r"<!--.*?-->", "", source, flags=re.S)
    out, name = {}, None
    for line in text.splitlines():
        m = re.match(r"##\s+(.+?)\s*$", line)
        if m:
            name = m.group(1)
            out[name] = []
        elif name:
            out[name].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def _items(rows: list[dict], none: str) -> str:
    if not rows:
        return f"- {none}"
    return "\n".join(f"- [{r['title'].replace('[', '(').replace(']', ')')}]({r['url']})" for r in rows)


def gaps_md(gaps: dict) -> str:
    return ("**Release blockers** (open issues labelled `release-blocker`; while one is open, nothing moves to For "
            "everyone):\n\n" + _items(gaps["blockers"], "None open.")
            + "\n\n**Goals still open** (the big outcomes we are working towards):\n\n"
            + _items(gaps["goals"], "None open."))


def previous_gaps(old: str | None) -> str | None:
    if not old or GAPS_START not in old or GAPS_END not in old:
        return None
    body = old.split(GAPS_START, 1)[1].split(GAPS_END, 1)[0].strip()
    return re.sub(r"^_Not refreshed on .*?_\n\n", "", body, flags=re.S).strip() or None


def render(root: Path, now: datetime, gaps: dict | None, why_stale: str = "") -> str:
    r = releases(root)
    src = hand_sections(_read(root / SOURCE) or "")
    missing = [h for h in HAND_SECTIONS if not src.get(h)]
    if missing:
        raise SystemExit(f"{SOURCE}: missing section(s) {', '.join(missing)}")
    stamp = now.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    if gaps is not None:
        gap_text = gaps_md(gaps)
    else:
        kept = previous_gaps(_read(root / OUT))
        gap_text = (f"_Not refreshed on {stamp} ({why_stale or 'GitHub not read'}); the list below is from the "
                    f"previous refresh._\n\n" + kept) if kept else (
            f"_Could not read the open issues on {stamp} ({why_stale or 'GitHub not read'})._")
    on = lambda d: f" (since {d})" if d else ""
    phone = f"\n- **Phone app (Android)**: {r['phone']}" if r["phone"] else ""
    return f"""# WizardOS status

What WizardOS can do today. This page is rewritten by `tools/status_md.py` every time a release reaches For everyone;
edit the hand-written parts in [`docs/STATUS.source.md`](docs/STATUS.source.md). Older pages ([ROLLOUT](docs/ROLLOUT.md),
[TRACKS](docs/TRACKS.md), [core apps](docs/core-apps.md), [WORK_OUTSTANDING](docs/WORK_OUTSTANDING.md)) are
snapshots and history.

**Last refreshed:** {stamp}

## Versions

- **For everyone**: WizardOS {r['stable']}{on(r['stable_date'])} (`releases/stable`)
- **For testers**: WizardOS {r['latest']}{on(r['latest_date'])} (`releases/latest`, a new one most days){phone}

What each release carries: [`releases/{r['stable']}.json`](releases/{r['stable']}.json) and
[`releases/{r['latest']}.json`](releases/{r['latest']}.json).

## Who can install it today

{src['Who can install it today']}

## What works now

{src['What works now']}

## Main known gaps

{GAPS_START}
{gap_text}
{GAPS_END}
"""


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    ap.add_argument("cmd", choices=("write", "print"))
    ap.add_argument("--root", type=Path, default=ROOT, help="wizard-os checkout (default: this one)")
    ap.add_argument("--offline", action="store_true", help="don't ask GitHub; keep the gaps already in STATUS.md")
    ap.add_argument("--gaps-json", type=Path, help='{"blockers": [...], "goals": [...]} instead of asking GitHub')
    ap.add_argument("--now", help="ISO time for the stamp (tests)")
    a = ap.parse_args(argv)
    now = datetime.fromisoformat(a.now.replace("Z", "+00:00")) if a.now else datetime.now(timezone.utc)
    gaps, why = None, "offline run"
    if a.gaps_json:
        gaps = json.loads(a.gaps_json.read_text())
    elif not a.offline:
        try:
            gaps = fetch_gaps()
        except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as e:
            why = ("GitHub not read: " + " ".join(str(e).split()))[:160]   # one line in the note
            print(f"status_md: {why}; keeping the previous gaps", file=sys.stderr)
    text = render(a.root, now, gaps, why)
    if a.cmd == "print":
        print(text, end="")
    else:
        (a.root / OUT).write_text(text)
        r = releases(a.root)
        print(f"STATUS.md: For everyone {r['stable']}, For testers {r['latest']}"
              + ("" if gaps is not None else " (gaps not refreshed)"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
