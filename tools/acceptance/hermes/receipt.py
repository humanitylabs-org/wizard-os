#!/usr/bin/env python3
"""Write RECEIPT.md for one Hermes candidate run. It opens with the pros and cons note for WizardOS
(wizard-os#1817): the text of --pros-cons when given, otherwise a stub that tools/tests/test_hermes_acceptance_records.py
refuses in docs/acceptance/ until someone writes it.

    receipt.py <run dir> <candidate ref> <from ref> <vm> <host> [--pros-cons <file.md>]
"""
import argparse
import json
from pathlib import Path

PROS_CONS_HEADING = "## For WizardOS: pros and cons"
STUB = "TO WRITE"
LABEL = {"pass": "PASS", "fail": "FAIL", "not-run": "NOT RUN"}


def pros_cons(note, checks):
    if note:
        body = note.strip()
    else:
        body = (f"- Pros: {STUB}: what this release brings WizardOS owners, in plain words.\n"
                f"- Cons: {STUB}: what it risks or costs them (open upstream reports, changed behaviour).")
    cost = next((c for c in checks if c["check"].startswith("Cost per turn")), None)
    extra = f"\n- Measured: {cost['detail']}" if cost and "Measured:" not in body else ""
    return f"{PROS_CONS_HEADING}\n\n{body}{extra}\n"


def receipt(r, cand, frm, vm, host, note=""):
    expected = r.get("expected_checks") or []
    checks = r["checks"]
    ok = all(c["pass"] for c in checks) and [c["check"] for c in checks] == expected
    routes = next((c for c in checks if c["check"].startswith("A real chat")), None)
    model = "deterministic fake (fake_model.py)" + (
        "; real Claude and ChatGPT routes for the route check" if routes and routes.get("status") != "not-run"
        else "; no real routes given")
    lines = [f"# Hermes stable-candidate test — {'PASS' if ok else 'FAIL'}", "", pros_cons(note, checks),
             "## Run", "",
             f"- Candidate: `{cand}` ({r.get('version')})", f"- Updated from and rolled back to: `{frm}` ({r.get('from_version')})",
             f"- Agent Service: `{r['was_image']}`", f"- Shell (Markdown renderer): `{r['ux_image']}`",
             f"- Fresh VM `{vm}` on `{host}`, {r['started']} → {r.get('finished')}", f"- Model: {model}", ""]
    for c in checks:
        lines.append(f"- {LABEL.get(c.get('status'), 'PASS' if c['pass'] else 'FAIL')} — {c['check']}: {c['detail']}")
    for name in expected[len(checks):]:
        lines.append(f"- FAIL — {name}: did not run")
    for o in r.get("observations", []):
        lines.append(f"- Observation — {o['topic']}: {o['detail']}")
    return "\n".join(lines) + "\n", ok


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("run", "candidate", "from_ref", "vm", "host"):
        ap.add_argument(k)
    ap.add_argument("--pros-cons", default="")
    a = ap.parse_args()
    results = json.loads(Path(a.run, "results.json").read_text())
    text, _ = receipt(results, a.candidate, a.from_ref, a.vm, a.host,
                      Path(a.pros_cons).read_text() if a.pros_cons else "")
    Path(a.run, "RECEIPT.md").write_text(text)
    print(text)
