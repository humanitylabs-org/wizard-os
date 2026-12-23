#!/usr/bin/env python3
"""Print the installed apps the Hermes candidate test plays: the default apps of the For everyone release
(releases/stable), minus the shell, the Agent Service and the agent itself, comma separated."""
import json
import sys
from pathlib import Path

NOT_APPS = {"shell", "agent-service", "agent"}  # slots that are WizardOS itself, not apps with tools


def default_apps(releases):
    version = (releases / "stable").read_text().strip()
    snap = json.loads((releases / f"{version}.json").read_text())
    return [v["app"] for k, v in (snap.get("default_apps") or {}).items()
            if k not in NOT_APPS and isinstance(v, dict) and v.get("app")]


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3] / "releases"
    print(",".join(default_apps(root)))
