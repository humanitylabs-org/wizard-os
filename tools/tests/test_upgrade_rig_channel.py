"""The upgrade rig tests a For everyone box and names the real reason an install failed (wizard-os#1965)."""
import importlib.util
import unittest
from pathlib import Path
from unittest import mock

RIG = Path(__file__).resolve().parents[1] / "acceptance" / "upgrade-rig" / "kvm_upgrade.py"
SERVE_501 = "Troubleshooter degraded: 8796: error enabling https feature: error 501 Not Implemented"


def load():
    spec = importlib.util.spec_from_file_location("kvm_upgrade_channel", RIG)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class UpgradeRigChannel(unittest.TestCase):
    def installs(self, base):
        """The command `install` runs on the guest."""
        rig, ran = load(), []

        def guest(cmd, **_):
            ran.append(cmd)
            return "1\nactive\n200" if "MainPID" in cmd else ""
        clock = iter(range(0, 10**6, 60))
        with mock.patch.object(rig, "guest", guest), mock.patch.object(rig, "say"), \
                mock.patch.object(rig, "wait_install", lambda label: {"state": "done"}), \
                mock.patch.object(rig.time, "sleep"), mock.patch.object(rig.time, "time", lambda: next(clock)):
            rig.install("0.3.887", "install", base)
        return next(c for c in ran if "bash -s start" in c)

    def test_old_install_and_upgrade_run_as_a_for_everyone_box(self):
        for base in (None, "http://10.0.2.2:1"):
            cmd = self.installs(base)
            assert " WIZARD_CHANNEL=stable " in cmd, cmd
            assert "WIZARD_RELEASE=0.3.887 " in cmd and "WIZARD_STRICT=1 " in cmd, cmd

    def test_drift_is_named_instead_of_the_last_error_line(self):
        st = {"state": "failed", "failure_reason": SERVE_501}
        rel = {"release": "0.3.887", "status": "drift", "checks": [
            {"name": "default app shell", "ok": True, "expected": "a", "observed": "a"},
            {"name": "default app source shell", "ok": False, "expected": "5928a11b", "observed": "4b69bf78"}]}
        got = load().install_problem("0.3.887", st, rel)
        assert got.startswith("installing 0.3.887 ended failed: release.json drift: default app source shell: 4b69bf78 "
                              "(release: 5928a11b)"), got
        assert "default app shell:" not in got

    def test_without_a_read_back_the_installers_reason_stays(self):
        st = {"state": "failed", "failure_reason": "no disk space"}
        want = "installing 0.3.887 ended failed: no disk space"
        assert load().install_problem("0.3.887", st, {}) == want
        assert load().install_problem("0.3.887", {"state": "failed", "message": "no disk space"}, {"checks": None}) == want


if __name__ == "__main__":
    unittest.main()
