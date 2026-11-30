#!/usr/bin/env bash
# Copies the tracker files, then builds a small git history for notes-cli.
set -eu
cp -R "$(dirname "$0")/files/." .
g() { GIT_AUTHOR_DATE="$1T10:00:00" GIT_COMMITTER_DATE="$1T10:00:00" git -c user.name=Dev -c user.email=dev@example.com "${@:2}"; }
c() { g "$1" commit -q "${@:2}"; }
git init -q -b main --template=
cat > notes.py <<'PY'
import sys, pathlib

NOTES = pathlib.Path.home() / ".notes"

def load():
    return [(p.stem, p.read_text()) for p in sorted(NOTES.glob("*.md"))]

def main(argv):
    cmd = argv[1] if len(argv) > 1 else "list"
    if cmd == "list":
        for title, _ in load():
            print(title)

if __name__ == "__main__":
    main(sys.argv)
PY
git add -A; c 2026-10-25 -m "Initial notes CLI with list command"
git checkout -q -b adam/01-search-command
cat > notes.py <<'PY'
import sys, pathlib

NOTES = pathlib.Path.home() / ".notes"

def load():
    return [(p.stem, p.read_text()) for p in sorted(NOTES.glob("*.md"))]

def main(argv):
    cmd = argv[1] if len(argv) > 1 else "list"
    if cmd == "list":
        for title, _ in load():
            print(title)
    elif cmd == "search":
        term = argv[2].lower()
        for title, body in load():
            if term in body.lower():
                print(title)

if __name__ == "__main__":
    main(sys.argv)
PY
c 2026-11-19 -am "Add notes search command (01)"
git checkout -q main
g 2026-11-20 merge -q --no-ff adam/01-search-command -m "Merge pull request #7 from adam/01-search-command" -m "Add notes search command"
git branch -q -D adam/01-search-command
git checkout -q -b adam/02-json-export
echo "import json  # WIP: export --json, not wired up yet" | cat - notes.py > notes.tmp && mv notes.tmp notes.py
c 2026-11-26 -am "WIP: start JSON export (02)"
git checkout -q main
