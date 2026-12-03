#!/usr/bin/env python3
"""Point each file a make-standalone run created at the file it was copied from.

Usage: origins.py <outputs dir>

Run after write-skill's scripts/changes.py. Rewrites <outputs dir>/files/.changes.json:
each new file under dest/ gets `from` and `before` from the closest starting file under
source/ or home/ at the same commit, and the skill the user asked for moves first.
"""
import difflib
import json
import subprocess
import sys
from pathlib import Path

folder = Path(sys.argv[1]) / "files"
data = json.loads((folder / ".changes.json").read_text())
base = data["base"]


def git(*args):
    return subprocess.run(["git", "-C", str(Path(__file__).parent), *args], capture_output=True, check=True).stdout


def text(spec):
    try:
        return git("cat-file", "blob", spec).decode()
    except UnicodeDecodeError:
        return ""


paths = git("ls-tree", "-r", "-z", "--name-only", "--full-tree", base["commit"], "--", base["files"] + "/").decode()
start = {p[len(base["files"]) + 1:]: p for p in paths.split("\0")
         if p and p[len(base["files"]) + 1:].startswith(("source/", "home/"))}
contents = {rel: text(f"{base['commit']}:{full}") for rel, full in start.items()}


def origin(path, after):
    ratio = lambda p: difflib.SequenceMatcher(None, contents[p], after).ratio()
    named = [p for p in contents if Path(p).name == Path(path).name]
    if named:
        return max(named, key=lambda p: (ratio(p), p))
    # A renamed copy, such as LICENSE saved as LICENSE-<source>, matches on content alone.
    best = max(contents, key=ratio, default=None)
    return best if best and ratio(best) > 0.9 else None


files = data["files"]
for f in files:
    if f["kind"] == "new" and f["path"].startswith("dest/"):
        after = (folder / f["path"]).read_text(errors="replace")
        if src := origin(f["path"], after):
            f["from"], f["before"] = src, contents[src]


def skill(f):
    parts = Path(f["path"]).parts
    return parts[parts.index("skills") + 1] if "skills" in parts[:-1] else f["path"]


# The skill the user asked for comes from the source repo, and no other copied file links to it.
texts = {f["path"]: (folder / f["path"]).read_text(errors="replace") for f in files if f["kind"] != "deleted"}
linked = lambda f: any(f"../{skill(f)}/" in t for p, t in texts.items() if skill(f) not in Path(p).parts)
from_source = {skill(f) for f in files if (f["from"] or "").startswith("source/")}
files.sort(key=lambda f: (skill(f) not in from_source, linked(f), skill(f), Path(f["path"]).name != "SKILL.md", f["path"]))
(folder / ".changes.json").write_text(json.dumps(data, indent=1))
