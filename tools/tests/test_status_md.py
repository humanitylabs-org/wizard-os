"""STATUS.md generator (tools/status_md.py) and its place in the release train's promotion (wizard-os#1783)."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
REPO = TOOLS.parent
sys.path.insert(0, str(TOOLS))

import release_train as rt  # noqa: E402
import status_md as sm  # noqa: E402

NOW = datetime(2026, 12, 21, 8, 0, tzinfo=timezone.utc)
GAPS = {"blockers": [{"title": "Updates [stuck] on 0.1.0", "url": "https://github.com/humanitylabs-org/wizard-ux/issues/7"}],
        "goals": [{"title": "Onboarding flow", "url": "https://github.com/humanitylabs-org/wizard-os/issues/420"}]}


def fake_repo(d: Path, stable="0.1.0", latest="0.1.1") -> Path:
    """A wizard-os-shaped tree: tools (the two scripts), the real source file, releases/ with two channels."""
    (d / "tools").mkdir(parents=True)
    for f in ("status_md.py", "promote_stable.py"):
        shutil.copy(TOOLS / f, d / "tools" / f)
    (d / "docs").mkdir()
    shutil.copy(REPO / sm.SOURCE, d / sm.SOURCE)
    rel = d / "releases"
    (rel / "promotions").mkdir(parents=True)
    (rel / "phone").mkdir()
    (rel / "stable").write_text(stable + "\n")
    (rel / "latest").write_text(latest + "\n")
    (rel / f"{stable}.json").write_text(json.dumps({"version": stable, "date": "2026-12-18"}))
    (rel / f"{latest}.json").write_text(json.dumps({"version": latest, "date": "2026-12-20"}))
    (rel / "promotions" / f"{stable}.json").write_text(json.dumps({"version": stable, "grandfathered": True}))
    (rel / "phone" / "latest.json").write_text(json.dumps({"versionName": "0.10.18"}))
    return d


class Render(unittest.TestCase):
    def test_every_section_the_issue_asks_for(self):
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(Path(d))
            text = sm.render(root, NOW, GAPS)
        self.assertIn("**For everyone**: WizardOS 0.1.0 (since 18 Dec 2026)", text)
        self.assertIn("**For testers**: WizardOS 0.1.1 (since 20 Dec 2026)", text)
        self.assertIn("**Phone app (Android)**: 0.10.18", text)
        self.assertIn("**Last refreshed:** 2026-12-21 08:00 UTC", text)
        for h in ("## Versions", "## Who can install it today", "## What works now", "## Main known gaps"):
            self.assertIn(h, text)
        self.assertIn("curl -fsSL aiwizards.com/os.sh | bash", text)       # the real install path, from the source
        self.assertIn("[Updates (stuck) on 0.1.0](https://github.com/humanitylabs-org/wizard-ux/issues/7)", text)
        self.assertIn("[Onboarding flow](https://github.com/humanitylabs-org/wizard-os/issues/420)", text)
        self.assertNotIn("<!--\nHand-written", text)                          # the source's own comment stays out

    def test_promotion_date_wins_over_the_cut_date(self):
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(Path(d))
            (root / "releases/promotions/0.1.0.json").write_text(
                json.dumps({"version": "0.1.0", "promoted_at": "2026-12-19T23:30:00Z"}))
            self.assertIn("WizardOS 0.1.0 (since 19 Dec 2026)", sm.render(root, NOW, GAPS))

    def test_nothing_open_says_none(self):
        with tempfile.TemporaryDirectory() as d:
            text = sm.render(fake_repo(Path(d)), NOW, {"blockers": [], "goals": []})
        self.assertEqual(text.count("- None open."), 2)

    def test_offline_keeps_the_previous_gaps_and_says_so(self):
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(Path(d))
            (root / "STATUS.md").write_text(sm.render(root, NOW, GAPS))
            later = datetime(2026, 12, 24, 8, 0, tzinfo=timezone.utc)
            text = sm.render(root, later, None, "GitHub not read: rate limited")
            self.assertIn("_Not refreshed on 2026-12-24 08:00 UTC (GitHub not read: rate limited)", text)
            self.assertIn("issues/420", text)
            (root / "STATUS.md").write_text(text)            # a second stale run does not stack the notice
            self.assertEqual(sm.render(root, later, None).count("_Not refreshed"), 1)

    def test_a_missing_hand_written_section_fails(self):
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(Path(d))
            (root / sm.SOURCE).write_text("## Who can install it today\n\nAnyone.\n")
            with self.assertRaises(SystemExit):
                sm.render(root, NOW, GAPS)

    def test_issues_sort_by_repo_then_number(self):
        rows = [{"url": f"https://github.com/o/r/issues/{n}"} for n in (1000, 99, 415)]
        self.assertEqual([r["url"].rsplit("/", 1)[1] for r in sorted(rows, key=sm._order)], ["99", "415", "1000"])

    def test_the_repo_source_file_has_both_sections(self):
        got = sm.hand_sections((REPO / sm.SOURCE).read_text())
        for h in sm.HAND_SECTIONS:
            self.assertTrue(got.get(h), h)


class Promotion(unittest.TestCase):
    def test_a_promotion_rewrites_status_with_the_new_version(self):
        """What the release train does in its promote step: promote_stable.py promote, then status_md(wt)."""
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(Path(d) / "wos")
            (root / "STATUS.md").write_text(sm.render(root, NOW, GAPS))
            fake_bin = Path(d) / "bin"
            fake_bin.mkdir()
            (fake_bin / "gh").write_text("#!/bin/sh\necho '[]'\n")
            (fake_bin / "gh").chmod(0o755)
            subprocess.run([sys.executable, "tools/promote_stable.py", "promote", "0.1.1", "--from", "0.1.0",
                            "--evidence", "docs/acceptance/x.md", "--latest-since", "2026-12-20T00:00:00Z",
                            "--fast-track", "--classification", "fix", "--reason", "test"],
                           cwd=root, check=True, capture_output=True)
            with mock.patch.dict(os.environ, {"PATH": f"{fake_bin}{os.pathsep}{os.environ['PATH']}"}):
                rt.status_md(root)
            text = (root / "STATUS.md").read_text()
        self.assertIn("**For everyone**: WizardOS 0.1.1", text)
        self.assertNotIn("WizardOS 0.1.0", text)
        self.assertEqual(text.count("- None open."), 2)            # gaps refreshed from (fake) GitHub

    def test_a_broken_generator_never_stops_a_promotion(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "tools").mkdir()
            (root / "tools" / "status_md.py").write_text("raise SystemExit(3)\n")
            rt.status_md(root)                                          # no exception
            self.assertFalse((root / "STATUS.md").exists())
            rt.status_md(Path(d) / "nowhere")                           # no generator: nothing happens

    def test_the_train_commits_status_md_with_the_promotion(self):
        src = (TOOLS / "release_train.py").read_text()
        i_promote = src.index('sh([sys.executable, "tools/promote_stable.py", "check"], cwd=wt)\n    status_md(wt)')
        i_add = src.index('"add", "releases", evidence_rel]\n       + (["STATUS.md"]')
        i_commit = src.index('f"Promote {V} to stable')
        self.assertLess(i_promote, i_add)
        self.assertLess(i_add, i_commit)
        self.assertLess(i_commit, src.index("if dry:", i_commit))      # dry runs write it too, before stopping


class Pointers(unittest.TestCase):
    def test_older_docs_point_to_status_and_readme_lists_it_first(self):
        for f in ("docs/ROLLOUT.md", "docs/TRACKS.md", "docs/core-apps.md", "docs/WORK_OUTSTANDING.md"):
            head = (REPO / f).read_text().splitlines()[:4]
            self.assertIn("> Snapshot/history; current state is in [STATUS.md](../STATUS.md).", head, f)
        readme = (REPO / "README.md").read_text()
        self.assertIn("1. [`STATUS.md`](STATUS.md)", readme)
        self.assertTrue((REPO / "STATUS.md").is_file())


if __name__ == "__main__":
    unittest.main()
