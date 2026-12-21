#!/usr/bin/env python3
"""Decision references are unambiguous, and DECISIONS.md's In force now block matches its rows."""
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import check_decision_refs as refs  # noqa: E402
import decisions_in_force as inforce  # noqa: E402


class DecisionRefs(unittest.TestCase):
    def kinds(self, line):
        return [(num, kind) for _, num, kind in refs.scan(line)]

    def test_bare_number_is_flagged(self):
        self.assertEqual(refs.line_findings("amends #75 and see PR #6"), ["75", "6"])
        self.assertEqual(refs.line_findings("(wizard-os #190)"), ["190"])

    def test_explicit_forms_pass(self):
        for line in (
            "DECISIONS #119 allows one",
            "DECISIONS #108-#111 and #113",
            "DECISIONS #43, #48, #58 approved",
            "wizard-os#1672, humanitylabs-org/wizard-ux#12 and wizard-ux#426/#428",
            "[#418](https://github.com/humanitylabs-org/wizard-os/issues/418)",
            "[#87–#93](https://github.com/humanitylabs-org/wizard-os/issues/87)",
            "[DECISIONS](../docs/DECISIONS.md) #86–#90",
            "colour `#123` in code, and &#39; entities",
            "see https://github.com/o/r/issues/3#issuecomment-4",
        ):
            self.assertEqual(refs.line_findings(line), [], line)

    def test_list_keeps_kind_but_a_break_does_not(self):
        self.assertEqual(self.kinds("DECISIONS #58 ticks and #59"), [("58", "decision"), ("59", "bare")])
        self.assertEqual(self.kinds("DECISIONS #81, wizard-os#147"), [("81", "decision"), ("147", "issue")])
        self.assertEqual(self.kinds("DECISIONS #43, #48; #54"), [("43", "decision"), ("48", "decision"), ("54", "bare")])

    def test_code_fences_and_history_are_skipped(self):
        self.assertEqual(refs.text_findings("```\n#12\n```\nok\n"), [])
        self.assertFalse(refs.in_scope("docs/acceptance/promote-0.3.72.md"))
        self.assertFalse(refs.in_scope("docs/evidence/x.md"))
        self.assertTrue(refs.in_scope("spec/AGENTS.md"))
        self.assertTrue(refs.in_scope("AGENTS.md"))

    def test_unknown_decision_is_flagged(self):
        found = refs.text_findings("see DECISIONS #555 and DECISIONS #2", decisions={2})
        self.assertEqual([(f[1], f[2].split(":")[0]) for f in found], [("555", "DECISIONS #555 has no row in docs/DECISIONS.md")])

    def test_repo_docs_have_no_bare_references(self):
        decisions = refs.decision_numbers()
        bad = []
        for name in refs.scope_files():
            for no, _num, problem, _line in refs.text_findings((ROOT / name).read_text(encoding="utf-8"), decisions):
                bad.append(f"{name}:{no}: {problem}")
        self.assertEqual(bad, [], "run python3 tools/check_decision_refs.py")


DOC = """# Decisions

Intro.

## 2 Jan — James: newer ([spec](x.md))

| # | Decision | Status |
|---|---|---|
| 3 | **Third thing wins.** Amends DECISIONS #1. | Approved by James |
| 2 | **Second thing.** Replaces DECISIONS #9. | Proposed (James) |

## 1 Jan — James: older

| # | Decision | Status |
|---|---|---|
| 1 | **First thing.** Text. | Locked **Amended by DECISIONS #3** |
| 9 | **Old thing.** | Approved **Replaced by DECISIONS #2** |
"""


class InForce(unittest.TestCase):
    def setUp(self):
        self.areas = dict(inforce.AREAS)
        inforce.AREAS.clear()
        inforce.AREAS.update({1: "process", 2: "apps", 3: "process", 9: "apps"})

    def tearDown(self):
        inforce.AREAS.clear()
        inforce.AREAS.update(self.areas)

    def test_render_groups_marks_and_links(self):
        new, rows, unnumbered = inforce.updated(DOC)
        self.assertEqual(inforce.problems(rows, unnumbered), [])
        block = new[new.index(inforce.START):new.index(inforce.END)]
        self.assertIn("- [DECISIONS #3](#2-jan--james-newer-spec): Third thing wins.", block)
        self.assertIn("- [DECISIONS #1](#1-jan--james-older): First thing. Text. *Amended by DECISIONS #3.*", block)
        self.assertIn("[DECISIONS #9](#1-jan--james-older) by DECISIONS #2", block.split("### Replaced")[1])
        self.assertIn("[DECISIONS #2](#2-jan--james-newer-spec)", block.split("### Not binding yet")[1].split("###")[0])
        self.assertNotIn("DECISIONS #9](", block.split("### Replaced")[0])
        # idempotent: writing twice changes nothing, and the block sits before the first section
        again, _, _ = inforce.updated(new)
        self.assertEqual(again, new)
        self.assertLess(new.index(inforce.START), new.index("## 2 Jan"))

    def test_unrecorded_amendment_fails(self):
        doc = DOC.replace(" **Amended by DECISIONS #3**", "")
        _, rows, unnumbered = inforce.updated(doc)
        self.assertTrue(any("add **Amended by DECISIONS #3**" in p for p in inforce.problems(rows, unnumbered)))

    def test_row_without_area_fails(self):
        inforce.AREAS.pop(9)
        _, rows, unnumbered = inforce.updated(DOC)
        self.assertTrue(any("DECISIONS #9 has no area" in p for p in inforce.problems(rows, unnumbered)))

    def test_stale_block_fails_check(self):
        new, _, _ = inforce.updated(DOC)
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "DECISIONS.md"
            path.write_text(new.replace("): Third thing wins.", "): Something else."), encoding="utf-8")
            self.assertEqual(inforce.main(["--check", "--file", str(path)]), 1)
            self.assertEqual(inforce.main(["--write", "--file", str(path)]), 0)
            self.assertEqual(inforce.main(["--check", "--file", str(path)]), 0)

    def test_github_slugs(self):
        seen = {}
        self.assertEqual(inforce.github_slug("9 Oct 2026 — Wizard Dev Council and James's follow-up", seen),
                         "9-oct-2026--wizard-dev-council-and-jamess-follow-up")
        self.assertEqual(inforce.github_slug("23 Oct 2026 — James + Miguel: `x` ([a.md](b))", seen),
                         "23-oct-2026--james--miguel-x-amd")
        self.assertEqual(inforce.github_slug("9 Oct 2026 — Wizard Dev Council and James's follow-up", seen),
                         "9-oct-2026--wizard-dev-council-and-jamess-follow-up-1")
        self.assertEqual(inforce.github_slug("18 Oct 2026 — James: Router ([spec/CONNECTION_ROUTER.md](x))", seen),
                         "18-oct-2026--james-router-specconnection_routermd")


class RepoDecisions(unittest.TestCase):
    def test_in_force_block_is_current(self):
        self.assertEqual(inforce.main(["--check"]), 0, "run python3 tools/decisions_in_force.py --write")


if __name__ == "__main__":
    unittest.main()
