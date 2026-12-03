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
    files = [p for root in (run / "source", run / "home") for p in root.rglob("*")
             if p.is_file() and ".git" not in p.parts]
    ratio = lambda p: difflib.SequenceMatcher(None, read(p), after).ratio()
    named = [p for p in files if p.name == path.name]
    if named:
        return max(named, key=lambda p: (ratio(p), str(p)))
    # A renamed copy, such as LICENSE saved as LICENSE-<source>, matches on content alone.
    best = max(files, key=ratio, default=None)
    return best if best and ratio(best) > 0.9 else None


# Files copied from the source repo come first: they are the skills the user asked for.
groups = {"source": ([], []), "deps": ([], [])}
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
    b, a = before.splitlines(True), after.splitlines(True)
    # Whole file as context, so each copy reads in full with its edits marked.
    diff = "".join(difflib.unified_diff(b, a, fromfile=label, tofile=f"dest/{rel}", n=len(a) + len(b)))
    same = before == after
    copy = "written by the run" if label == "(no origin found)" else "identical" if same else "edited"
    rows, sections = groups["source" if label.startswith("source/") else "deps"]
    rows.append(f"| `dest/{rel}` | {kind} | `{label}` | {copy} |")
    if label.startswith("source/") or not same:
        body = f"```diff\n{diff}\n```" if not same else f"Identical to `{label}`:\n\n````markdown\n{after}\n````"
        sections.append(f"### `dest/{rel}`\n\n{body}\n")


def linked(row):
    """True when another file in dest links to this row's skill folder: it is a dependency, not the ask."""
    parts = Path(row.split("`")[1]).parts
    name = parts[parts.index("skills") + 1] if "skills" in parts else None
    return bool(name) and any(f"../{name}/" in read(p) for p in dest.rglob("*.md")
                              if ".git" not in p.parts and name not in p.parts)


# Every source row has a section, so the two lists sort together.
src_rows, src_sections = groups["source"]
if src_rows:
    pairs = sorted(zip(src_rows, src_sections), key=lambda rs: linked(rs[0]))
    src_rows[:], src_sections[:] = map(list, zip(*pairs))


def part(title, key, empty):
    rows, sections = groups[key]
    if not rows:
        return f"## {title}\n\n{empty}\n\n"
    return (f"## {title}\n\n| File | Kind | Origin | Copy |\n| --- | --- | --- | --- |\n"
            + "\n".join(rows) + "\n\n" + "\n".join(sections) + "\n")


src_changes = subprocess.run(["git", "-C", str(run / "source"), "status", "--porcelain"],
                             capture_output=True, text=True).stdout.strip()
out.write_text(
    "# What changed in dest\n\n"
    f"**Source repo changed:** {'yes' if src_changes else 'no'}\n\n"
    + part("Skills copied from the source repo", "source", "Nothing was copied from the source repo.")
    + part("Dependencies copied from elsewhere", "deps", "No dependencies were copied.")
)
