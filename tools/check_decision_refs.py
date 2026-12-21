#!/usr/bin/env python3
"""Flag ambiguous `#N` references in the shared WizardOS docs.

A bare "#32" can mean DECISIONS #32 or issue/PR wizard-os#32, so every
reference in README.md, AGENTS.md, CLAUDE.md, docs/ and spec/ says which:

- a decision is `DECISIONS #N` (a range is `DECISIONS #N-#M`);
- an issue or PR is `<repo>#N` (`wizard-os#32`, `humanitylabs-org/wizard-ux#12`)
  or a link whose target is the issue or PR (`[#418](https://github.com/...)`).

Inside docs/DECISIONS.md decision rows refer to each other the same way; the
table's own `#` column (`| 121 |`) is not a reference. Code spans and fenced
code blocks are skipped. Historical receipts (docs/acceptance/, docs/evidence/)
are records and stay as written.

Usage: python3 tools/check_decision_refs.py [files...]   (exit 1 on a finding)
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCOPE_FILES = ("README.md", "AGENTS.md", "CLAUDE.md")
SCOPE_DIRS = ("docs/", "spec/")
HISTORICAL = ("docs/acceptance/", "docs/evidence/")

HASH_NUM = re.compile(r"#(\d+)(?![\w])")
FENCE = re.compile(r"^\s*(```|~~~)")
CODE_SPAN = re.compile(r"(`+)(?:(?!\1).)+?\1")
# A link whose text holds the reference and whose target names it fully.
LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
DECISION_BEFORE = re.compile(r"DECISIONS\s+$")
LIST_GAP = re.compile(r"\s*(?:,|/|-|\u2013|\u2014|and|or|to|,\s*and|,\s*or)\s*")
REPO_BEFORE = re.compile(r"[\w.-]+$")


def in_scope(name):
    if name.startswith(HISTORICAL) or not name.endswith(".md"):
        return False
    return name in SCOPE_FILES or name.startswith(SCOPE_DIRS)


def scope_files(root=ROOT):
    names = subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")
    return [n for n in names if n and in_scope(n)]


def _blank(match):
    return " " * len(match.group(0))


def _mask_links(line):
    """Blank link texts that point at a GitHub issue or PR (the link names it fully)."""
    def repl(m):
        text, url = m.group(1), m.group(2)
        if re.match(r"https://github\.com/[\w.-]+/[\w.-]+/(?:issues|pull)/\d+", url):
            return " " * len(m.group(0))
        # keep the text (it may hold a bare ref, or be "DECISIONS"), blank the rest
        return " " + text + " " * (len(m.group(0)) - len(text) - 1)
    return LINK.sub(repl, line)


def scan(line):
    """Classify every `#N` in one markdown line as 'decision', 'issue' or 'bare'.

    A list keeps the kind of its first item: `DECISIONS #43, #48 and #58`,
    `DECISIONS #108-#111`, `wizard-ux#426/#428` are all unambiguous.
    """
    masked = _mask_links(CODE_SPAN.sub(_blank, line))
    out, last_end, last_kind = [], None, None
    for m in HASH_NUM.finditer(masked):
        before = masked[:m.start()]
        if DECISION_BEFORE.search(before):
            kind = "decision"
        elif REPO_BEFORE.search(before) or before.endswith("&"):  # wizard-os#32, org/repo#3, &#39;
            kind = "issue"
        elif last_kind and LIST_GAP.fullmatch(masked[last_end:m.start()]):
            kind = last_kind
        else:
            kind = "bare"
        out.append((m.start(), m.group(1), kind))
        last_end, last_kind = m.end(), (kind if kind != "bare" else None)
    return out


def bare_refs(line):
    return [(pos, num) for pos, num, kind in scan(line) if kind == "bare"]


def line_findings(line):
    return [num for _, num in bare_refs(line)]


def decision_numbers(root=ROOT):
    text = (root / "docs" / "DECISIONS.md").read_text(encoding="utf-8")
    return {int(n) for n in re.findall(r"^\|\s*(\d+)\s*\|", text, re.M)}


def text_findings(text, decisions=None):
    """(line, number, problem, text) for each bare ref, and each `DECISIONS #N` with no row."""
    out, fenced = [], False
    for no, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            fenced = not fenced
            continue
        if fenced:
            continue
        for _, num, kind in scan(line):
            if kind == "bare":
                out.append((no, num, f"bare #{num}: write `DECISIONS #{num}` for a decision or "
                                     f"`<repo>#{num}` for an issue/PR", line.strip()))
            elif kind == "decision" and decisions is not None and int(num) not in decisions:
                out.append((no, num, f"DECISIONS #{num} has no row in docs/DECISIONS.md", line.strip()))
    return out


def main(argv):
    names = argv or scope_files()
    decisions = decision_numbers()
    bad = 0
    for name in names:
        path = ROOT / name if not pathlib.Path(name).is_absolute() else pathlib.Path(name)
        for no, _num, problem, line in text_findings(path.read_text(encoding="utf-8"), decisions):
            bad += 1
            print(f"{name}:{no}: {problem}: {line[:120]}")
    if bad:
        print(f"{bad} ambiguous reference(s). See tools/check_decision_refs.py.")
        return 1
    print(f"decision references: {len(names)} files, no bare #N")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
