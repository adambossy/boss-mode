#!/usr/bin/env python3
"""Show what a make-standalone run wrote into dest/.

Usage: changes.py <run dir> <outputs dir>

Writes into <outputs dir>:
- copied/: every file the run added or changed in dest, at its path under
  dest's skills folder, and copied/.order, the order to show them in: the
  skill the user asked for first, then the rest of the source repo's skills,
  then dependencies, each skill's SKILL.md before its other files.
  copied/.origins.json maps each of those paths to its origin and the
  origin's text, so the viewer can show it beside the copy.
- changes.md: each of those files' origin, the same path in dest's first
  commit or the closest file in source/ or home/, and a diff against it.
"""
import difflib
import json
import shutil
import subprocess
import sys
from pathlib import Path

run, outputs = Path(sys.argv[1]), Path(sys.argv[2])
dest = run / "dest"


def git(*args):
    return subprocess.run(["git", "-C", str(dest), *args], capture_output=True, text=True, check=True).stdout


def read(p):
    try:
        return p.read_text()
    except (OSError, UnicodeDecodeError):
        return ""


def origin(path, after):
    """The file in source/ or home/ that the copy came from, or None."""
    files = [p for root in (run / "source", run / "home") for p in root.rglob("*")
             if p.is_file() and ".git" not in p.parts]
    ratio = lambda p: difflib.SequenceMatcher(None, read(p), after).ratio()
    # rglob("*") yields real on-disk names; rglob(name) echoes the pattern's case on macOS.
    named = [p for p in files if p.name == path.name]
    if named:
        return max(named, key=lambda p: (ratio(p), str(p)))
    # A renamed copy, such as LICENSE saved as LICENSE-<source>, matches on content alone.
    best = max(files, key=ratio, default=None)
    return best if best and ratio(best) > 0.9 else None


def short(rel):
    """The path under dest's skills folder, such as release-notes/SKILL.md."""
    parts = Path(rel).parts
    return str(Path(*parts[parts.index("skills") + 1:])) if "skills" in parts else rel


files = []
for line in git("status", "--porcelain", "--untracked-files=all").splitlines():
    status, rel = line[:2].strip(), line[3:]
    if status == "D":
        continue
    after = read(dest / rel)
    if status == "M":
        before, label, kind = git("show", f"HEAD:{rel}"), f"dest/{rel} (before)", "changed"
    else:
        src = origin(dest / rel, after)
        before = read(src) if src else ""
        label = str(src.relative_to(run)) if src else "(no origin found)"
        kind = "new"
    b, a = before.splitlines(True), after.splitlines(True)
    files.append({
        "rel": rel, "short": short(rel), "skill": Path(short(rel)).parts[0], "kind": kind, "label": label,
        "source": label.startswith("source/"), "same": before == after, "before": before,
        # Whole file as context, so each copy reads in full with its edits marked.
        "diff": "".join(difflib.unified_diff(b, a, fromfile=label, tofile=f"dest/{rel}", n=len(a) + len(b))),
    })

# A skill another copied file links to is a dependency, not the one the user asked for.
texts = {f["rel"]: read(dest / f["rel"]) for f in files}
linked = lambda f: any(f"../{f['skill']}/" in t for r, t in texts.items() if f["skill"] not in Path(r).parts)
from_source = {f["skill"] for f in files if f["source"]}
files.sort(key=lambda f: (f["skill"] not in from_source, linked(f), f["skill"],
                          Path(f["rel"]).name != "SKILL.md", f["rel"]))

copied = outputs / "copied"
shutil.rmtree(copied, ignore_errors=True)
for f in files:
    (copied / f["short"]).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(dest / f["rel"], copied / f["short"])
if files:
    (copied / ".order").write_text("".join(f["short"] + "\n" for f in files))
    (copied / ".origins.json").write_text(json.dumps(
        {f["short"]: {"label": f["label"], "before": f["before"]} for f in files}))


def part(title, group, empty):
    if not group:
        return f"## {title}\n\n{empty}\n\n"
    rows, sections = [], []
    for f in group:
        copy = "written by the run" if f["label"] == "(no origin found)" else "identical" if f["same"] else "edited"
        rows.append(f"| `dest/{f['rel']}` | {f['kind']} | `{f['label']}` | {copy} |")
        if not f["same"]:
            sections.append(f"### `dest/{f['rel']}`\n\n```diff\n{f['diff']}\n```\n")
    return (f"## {title}\n\n| File | Kind | Origin | Copy |\n| --- | --- | --- | --- |\n"
            + "\n".join(rows) + "\n\n" + "\n".join(sections) + "\n")


src_changes = subprocess.run(["git", "-C", str(run / "source"), "status", "--porcelain"],
                             capture_output=True, text=True).stdout.strip()
(outputs / "changes.md").write_text(
    "# What changed in dest\n\n"
    f"**Source repo changed:** {'yes' if src_changes else 'no'}\n\n"
    + part("Skills copied from the source repo", [f for f in files if f["source"]],
           "Nothing was copied from the source repo.")
    + part("Dependencies copied from elsewhere", [f for f in files if not f["source"]],
           "No dependencies were copied.")
)
