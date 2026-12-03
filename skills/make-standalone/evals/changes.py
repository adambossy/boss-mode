#!/usr/bin/env python3
"""Write a before-and-after view of what a make-standalone run did to dest/.

Usage: changes.py <run dir> <output .md>

Each file the run added or changed in dest/ is shown as a diff against its
origin: the same path in dest's first commit, or the closest file of the same
name in source/ or home/.
"""
import difflib
import subprocess
import sys
from pathlib import Path

run, out = Path(sys.argv[1]), Path(sys.argv[2])
dest = run / "dest"


def git(*args):
    return subprocess.run(["git", "-C", str(dest), *args], capture_output=True, text=True, check=True).stdout


def read(p):
    try:
        return p.read_text()
    except (OSError, UnicodeDecodeError):
        return ""


def origin(path, after):
    """The candidate in source/ or home/ whose text is closest to the copy."""
    # rglob("*") yields real on-disk names; rglob(name) echoes the pattern's case on macOS.
    candidates = [p for root in (run / "source", run / "home") for p in root.rglob("*")
                  if p.name == path.name and p.is_file() and ".git" not in p.parts]
    if not candidates:
        return None
    return max(candidates, key=lambda p: (difflib.SequenceMatcher(None, read(p), after).ratio(),
                                          str(p)))


rows, sections = [], []
for line in git("status", "--porcelain", "--untracked-files=all").splitlines():
    status, rel = line[:2].strip(), line[3:]
    path = dest / rel
    after = read(path)
    if status == "M":
        before, label, kind = git("show", f"HEAD:{rel}"), f"dest/{rel} (before)", "changed"
    elif status == "D":
        before, after, label, kind = git("show", f"HEAD:{rel}"), "", f"dest/{rel} (before)", "deleted"
    else:
        src = origin(path, after)
        before = read(src) if src else ""
        label = str(src.relative_to(run)) if src else "(no origin found)"
        kind = "new"
    diff = "".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                        fromfile=label, tofile=f"dest/{rel}"))
    same = before == after
    copy = "written by the run" if label == "(no origin found)" else "identical" if same else "edited"
    rows.append(f"| `dest/{rel}` | {kind} | `{label}` | {copy} |")
    if not same:
        sections.append(f"### `dest/{rel}`\n\n```diff\n{diff or '(no text)'}\n```\n")

src_changes = subprocess.run(["git", "-C", str(run / "source"), "status", "--porcelain"],
                             capture_output=True, text=True).stdout.strip()
out.write_text(
    "# What changed in dest\n\n"
    f"**Source repo changed:** {'yes' if src_changes else 'no'}\n\n"
    "| File | Kind | Origin | Copy |\n| --- | --- | --- | --- |\n"
    + "\n".join(rows) + "\n\n## Edits against the origin\n\n"
    + ("\n".join(sections) or "No file differs from its origin.\n")
)
