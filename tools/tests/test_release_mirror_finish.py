"""wizard-os#1110: a For testers box said "Up to date" on 0.3.495 while wizard-os had cut 0.3.499, because the App
Manager mirror PRs (wizard-app-manager#1153-#1156) stayed open, green and unmerged.

The run that opened #1156 waited out the 30-min cut window (which really took 73 min: the hotfix lookups between naps
were not counted), so its 55-min run budget was spent and the mirror's check wait ended on its first look. Later runs
found "nothing to cut" and never went back to the mirror. These tests drive the release train with local git repos and
a fake `gh`; nothing touches GitHub.
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import release_train as rt

HERE = Path(__file__).resolve().parent


def git(d, *args):
    return subprocess.run(["git", "-C", str(d), *args], check=True, capture_output=True, text=True).stdout


def make_repo(root: Path, name: str, files: dict) -> Path:
    """A clone whose origin/main holds `files`, like rt.clone() leaves it."""
    src = root / f"{name}-src"
    src.mkdir()
    git(src, "init", "-q", "-b", "main")
    for path, text in files.items():
        (src / path).parent.mkdir(parents=True, exist_ok=True)
        (src / path).write_text(text)
    git(src, "add", ".")
    git(src, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "init")
    d = root / "repos" / name
    subprocess.run(["git", "clone", "-q", "--no-checkout", str(src), str(d)], check=True)
    return d


def release(v: str) -> str:
    return json.dumps({"name": f"WizardOS {v}", "about": f"About {v}.", "components": {}}, indent=2) + "\n"


class FinishMirror(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        wos_files = {"releases/latest": "0.3.499\n", "releases/stable": "0.3.464\n"}
        for v in ("0.3.464", "0.3.495", "0.3.496", "0.3.497", "0.3.498", "0.3.499"):
            wos_files[f"releases/{v}.json"] = release(v)
        wam_files = {"releases/latest": "0.3.495\n", "releases/stable": "0.3.464\n", "releases/README.md": "# Mirror\n",
                     "releases/0.3.464.json": release("0.3.464"), "releases/0.3.495.json": release("0.3.495"),
                     "app/main.py": "print('hi')\n"}
        self.wos = make_repo(self.root, "wizard-os", wos_files)
        self.wam = make_repo(self.root, "wizard-app-manager", wam_files)
        self.merged = []
        self.closed = []

    def tearDown(self):
        self.tmp.cleanup()

    def fake_clone(self, repo, work):
        return self.wos if repo == rt.WOS else self.wam

    def fake_open_and_merge(self, repo, wt, branch, title, body, label, need_checks, timeout=3600, verify=None):
        self.merged.append({"repo": repo, "wt": wt, "branch": branch, "title": title, "body": body,
                            "need_checks": need_checks, "verify": verify is not None})
        return f"https://github.com/{repo}/pull/1157"

    def finish(self, cut_age=3600.0, min_age=0):
        steps = []
        with mock.patch.object(rt, "clone", side_effect=self.fake_clone), \
                mock.patch.object(rt, "last_cut_age", return_value=cut_age), \
                mock.patch.object(rt, "open_and_merge", side_effect=self.fake_open_and_merge), \
                mock.patch.object(rt, "wait_public") as wp, \
                mock.patch.object(rt, "close_replaced_mirrors", side_effect=lambda v, u, s: self.closed.append((v, u))):
            got = rt.finish_mirror(self.root, steps.append, min_age)
        return got, steps, wp

    def test_a_mirror_left_behind_is_rebuilt_byte_identical_and_merged(self):
        got, steps, wp = self.finish()
        self.assertEqual(got["version"], "0.3.499")
        self.assertEqual(got["was"], "0.3.495")
        self.assertEqual(got["gap"], ["0.3.496", "0.3.497", "0.3.498"])
        self.assertEqual(len(self.merged), 1)
        m = self.merged[0]
        self.assertEqual(m["repo"], rt.WAM)
        self.assertEqual(m["branch"], "release/0.3.499-mirror-train")    # the open PR from the stopped run is reused
        self.assertTrue(m["need_checks"] and m["verify"])                # same byte-identity check, same CI wait
        self.assertIn("Rollback: `releases/latest` back to 0.3.495", m["body"])
        mwt = m["wt"]
        self.assertEqual((mwt / "releases" / "latest").read_text(), "0.3.499\n")
        # the proof the mirror merge itself runs: every changed file identical to wizard-os, README append-only
        base = git(self.wam, "rev-parse", "origin/main").strip()
        head = git(mwt, "rev-parse", "HEAD").strip()
        raw = git(mwt, "diff", "--name-status", "--no-renames", base, head)
        changes = [tuple(x.split("\t", 1)) for x in raw.splitlines()]
        self.assertEqual(sorted(p for _, p in changes),
                         ["releases/0.3.496.json", "releases/0.3.497.json", "releases/0.3.498.json",
                          "releases/0.3.499.json", "releases/README.md", "releases/latest"])
        show = lambda d, ref, p: subprocess.run(["git", "-C", str(d), "show", f"{ref}:{p}"],   # noqa: E731
                                                capture_output=True).stdout or None
        problems, proofs = rt.mirror_problems(changes, lambda p: show(mwt, head, p),
                                              lambda p: show(self.wos, "origin/main", p),
                                              lambda p: show(self.wam, base, p))
        self.assertEqual(problems, [])
        self.assertEqual(len(proofs), 6)
        wp.assert_called_once()
        self.assertEqual(self.closed, [("0.3.499", "https://github.com/humanitylabs-org/wizard-app-manager/pull/1157")])
        self.assertTrue(any("mirror behind" in s for s in steps))

    def test_a_current_mirror_is_left_alone(self):
        with mock.patch.object(rt, "show", side_effect=lambda d, ref, p: "0.3.499\n"):
            got, steps, _ = self.finish()
        self.assertEqual(got, {})
        self.assertEqual(self.merged, [])

    def test_the_sweep_leaves_a_fresh_cut_to_its_own_run(self):
        got, steps, _ = self.finish(cut_age=120.0, min_age=rt.MIRROR_STALE_S)
        self.assertEqual(got, {})
        self.assertEqual(self.merged, [])
        self.assertIn("still mirroring", steps[0])
        got, _, _ = self.finish(cut_age=rt.MIRROR_STALE_S + 60, min_age=rt.MIRROR_STALE_S)
        self.assertEqual(got["version"], "0.3.499")


class MirrorBase(unittest.TestCase):
    def test_the_mirror_is_checked_against_the_main_it_was_made_on(self):
        # 0.3.500: the App Manager main moved (ride_alongs fetched it) between making the mirror and checking it; the
        # check diffed against the newer main and refused the mirror for that main's own files.
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            wam = make_repo(root, "wizard-app-manager", {"releases/latest": "0.3.499\n", "app.py": "a\n"})
            made_on = git(wam, "rev-parse", "origin/main").strip()
            mwt = rt.worktree(wam, root / "mwt")
            (mwt / "releases" / "latest").write_text("0.3.500\n")
            git(mwt, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qam", "mirror")
            src = root / "wizard-app-manager-src"            # main moves on with a code change
            (src / "app.py").write_text("b\n")
            git(src, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qam", "code")
            git(wam, "fetch", "-q", "origin", "+refs/heads/*:refs/remotes/origin/*")
            self.assertNotEqual(git(wam, "rev-parse", "origin/main").strip(), made_on)
            base = rt.mirror_base(mwt)
            self.assertEqual(base, made_on)
            changed = git(mwt, "diff", "--name-only", base, "HEAD").split()
            self.assertEqual(changed, ["releases/latest"])

    def test_no_mirror_check_uses_the_moving_main(self):
        src = (HERE.parent / "release_train.py").read_text()
        self.assertEqual(src.count("base = mirror_base(mwt)"), 3)     # cut, finish-mirror, promote
        self.assertNotIn('base = sh(["git", "-C", str(wam), "rev-parse", "origin/main"])', src)


class CloseReplaced(unittest.TestCase):
    def test_only_older_cut_mirrors_are_closed(self):
        prs = [{"number": 1153, "headRefName": "release/0.3.496-mirror-train", "url": "u1153"},
               {"number": 1156, "headRefName": "release/0.3.499-mirror-train", "url": "u1156"},
               {"number": 1160, "headRefName": "release/0.3.500-mirror-train", "url": "u1160"},
               {"number": 1161, "headRefName": "promote/0.3.480-mirror-train", "url": "u1161"},
               {"number": 1162, "headRefName": "builder/42-fix", "url": "u1162"}]
        calls = []
        with mock.patch.object(rt, "gh_json", return_value=prs), \
                mock.patch.object(rt, "sh", side_effect=lambda c, **k: calls.append(c) or ""):
            closed = rt.close_replaced_mirrors("0.3.499", "u1156", lambda s: None)
        self.assertEqual(closed, ["#1153"])
        self.assertEqual(calls[0][:4], ["gh", "pr", "close", "1153"])

    def test_a_lookup_failure_never_stops_the_train(self):
        with mock.patch.object(rt, "gh_json", side_effect=rt.Stop("502")):
            self.assertEqual(rt.close_replaced_mirrors("0.3.499", "u", lambda s: None), [])


class CutWindowWait(unittest.TestCase):
    def test_the_wait_ends_on_the_clock(self):
        # Each hotfix lookup takes 10 minutes of wall time (the slow GraphQL calls of the #1156 run).
        clock = [1_000_000.0]
        sleep = lambda s: clock.__setitem__(0, clock[0] + s)                       # noqa: E731

        def slow_lookup(_):
            clock[0] += 600
            return []
        with mock.patch.object(rt.time, "time", side_effect=lambda: clock[0]), \
                mock.patch.object(rt.time, "sleep", side_effect=sleep), \
                mock.patch.object(rt, "clone", return_value=Path("/synthetic")), \
                mock.patch.object(rt, "pending_hotfixes", side_effect=slow_lookup):
            began = clock[0]
            rt.wait_out_cut_window(Path("/synthetic"), 600.0, lambda s: None)
            waited = clock[0] - began
        window = rt.MIN_CUT_INTERVAL - 600.0 + rt.CUT_WAIT_MARGIN
        self.assertLess(waited, window + 601)        # at most one lookup past the window, not 2-3x the window

    def test_a_spent_budget_says_so(self):
        with mock.patch.object(rt, "sh", side_effect=lambda c, **k: "abc\n" if "rev-parse" in c else
                               "https://github.com/o/r/pull/9\n"), \
                mock.patch.object(rt, "existing_pr", return_value=None), \
                mock.patch.object(rt, "run_deadline", return_value=0.0), \
                mock.patch.object(rt.time, "sleep"), \
                mock.patch.object(rt, "gh_json", return_value={"headRefOid": "abc", "statusCheckRollup": [
                    {"name": "test", "status": "IN_PROGRESS", "conclusion": None}]}):
            with self.assertRaises(rt.Stop) as e:
                rt.open_and_merge("o/r", Path("/synthetic"), "b", "t", "body", "l", need_checks=True)
        self.assertIn("run budget ends", str(e.exception))


class CutRunsFinishTheMirrorFirst(unittest.TestCase):
    def test_every_cut_run_first_finishes_a_stalled_mirror(self):
        order = []
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(rt, "finish_mirror", side_effect=lambda w, s: order.append("mirror") or {"version": "x"}), \
                mock.patch.object(rt, "clone", return_value=Path(d)), \
                mock.patch.object(rt, "last_cut_age", side_effect=lambda w: order.append("age") or 3600.0), \
                mock.patch.object(rt, "plan", side_effect=rt.Stop("planned")):
            with self.assertRaises(rt.Stop):
                rt.run(Path(d), False, False, [], False, "cut")
        self.assertEqual(order[:2], ["mirror", "age"])

    def test_a_mirror_that_cannot_be_finished_does_not_block_the_cut(self):
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(rt, "finish_mirror", side_effect=rt.Stop("checks failed")), \
                mock.patch.object(rt, "clone", return_value=Path(d)), \
                mock.patch.object(rt, "last_cut_age", return_value=600.0):
            rep = rt.run(Path(d), False, False, [], False, "cut")
        self.assertTrue(rep["deferred"])
        self.assertTrue(any("not finished this time: checks failed" in s for s in rep["steps"]))

    def test_dry_runs_never_touch_the_mirror(self):
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(rt, "finish_mirror", side_effect=AssertionError("dry run")), \
                mock.patch.object(rt, "plan", side_effect=rt.Stop("planned")):
            with self.assertRaises(rt.Stop):
                rt.run(Path(d), True, False, [], False, "cut")


class SweepWorkflow(unittest.TestCase):
    def test_the_sweep_runs_every_15_minutes_in_its_own_group(self):
        wf = (HERE.parent.parent / ".github" / "workflows" / "release-mirror.yml").read_text()
        self.assertIn('cron: "7,22,37,52 * * * *"', wf)
        self.assertIn("group: release-mirror", wf)        # never cancels a pending cut or promotion
        self.assertNotIn("group: release-train", wf)
        self.assertIn("release_train.py finish-mirror", wf)
        self.assertIn("tools/builder_app_login.sh", wf)

    def test_finish_mirror_command_exists(self):
        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(rt, "STATE", Path(d)), \
                mock.patch.object(rt, "finish_mirror", return_value={}) as fm:
            self.assertEqual(rt.main(["--work", str(Path(d) / "w"), "finish-mirror"]), 0)
        self.assertEqual(fm.call_args[0][2], rt.MIRROR_STALE_S)


if __name__ == "__main__":
    unittest.main()
