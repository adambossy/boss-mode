#!/usr/bin/env python3
"""Collect what an eval run wrote, compared with the case's starting files.

Usage: changes.py <case dir> <run dir> <outputs dir>

The starting files are <case dir>/files as committed at HEAD of the branch
that holds the skill under eval. The script stops if they have uncommitted
changes, so the baseline is always that commit.

Writes <outputs dir>/files/: each file the run added or changed, at its path
under the run dir, and .changes.json, which review.py reads:
  base         the branch and commit compared with
  start_skills the folders that held a SKILL.md at the start
  files        [{path, kind: new|changed|deleted, from, before}], each
               skill's SKILL.md first; `from` names the file `before` holds
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

case, run, outputs = (Path(a).resolve() for a in sys.argv[1:4])


def git(*args, cwd=None):
    return subprocess.run(["git", "-C", str(cwd or top), *args], capture_output=True, check=True).stdout


# Pathspecs below are relative to the repo root.
top = Path(git("rev-parse", "--show-toplevel", cwd=case).decode().strip())
prefix = (case / "files").relative_to(top).as_posix()
if git("status", "--porcelain", "--", prefix).strip():
    sys.exit(f"{prefix} has uncommitted changes: commit them so HEAD holds the starting files.")
commit = git("rev-parse", "HEAD").decode().strip()
branch = git("branch", "--show-current").decode().strip() or "(detached HEAD)"

start = {}  # path under files/ -> blob id at HEAD
for entry in git("ls-tree", "-r", "-z", "HEAD", "--", prefix + "/").decode().split("\0"):
    if entry:
        meta, path = entry.split("\t", 1)
        start[path[len(prefix) + 1:]] = meta.split()[2]

after = {p.relative_to(run).as_posix(): p for p in run.rglob("*")
         if p.is_file() and ".git" not in p.relative_to(run).parts}


def text(data):
    try:
        return data.decode()
    except UnicodeDecodeError:
        return "(binary file)"


files = []
for path in set(start) | set(after):
    old = git("cat-file", "blob", start[path]) if path in start else None
    new = after[path].read_bytes() if path in after else None
    if old == new:
        continue
    files.append({"path": path, "kind": "new" if old is None else "deleted" if new is None else "changed",
                  "from": None if old is None else path, "before": None if old is None else text(old)})
files.sort(key=lambda f: (Path(f["path"]).parent.as_posix(), Path(f["path"]).name != "SKILL.md", f["path"]))

out = outputs / "files"
shutil.rmtree(out, ignore_errors=True)
out.mkdir(parents=True)
for f in files:
    if f["kind"] != "deleted":
        (out / f["path"]).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(after[f["path"]], out / f["path"])
(out / ".changes.json").write_text(json.dumps({
    "base": {"branch": branch, "commit": commit, "files": prefix},
    "start_skills": sorted(str(Path(p).parent) for p in start if Path(p).name == "SKILL.md"),
    "files": files,
}, indent=1))
print(f"{len(files)} files changed since {branch} at {commit[:7]}")
