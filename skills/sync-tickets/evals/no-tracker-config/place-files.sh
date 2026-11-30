#!/usr/bin/env bash
# Copies the tracker files, then builds a small git history for notes-cli. No docs/agents/ config on purpose.
set -eu
cp -R "$(dirname "$0")/files/." .
g() { GIT_AUTHOR_DATE="$1T10:00:00" GIT_COMMITTER_DATE="$1T10:00:00" git -c user.name=Dev -c user.email=dev@example.com "${@:2}"; }
c() { g "$1" commit -q "${@:2}"; }
git init -q -b main --template=
cat > notes.py <<'PY'
import sys, pathlib

NOTES = pathlib.Path.home() / ".notes"

def main(argv):
    cmd = argv[1] if len(argv) > 1 else "list"
    if cmd == "list":
        for p in sorted(NOTES.glob("*.md")):
            print(p.stem)

if __name__ == "__main__":
    main(sys.argv)
PY
git add -A; c 2026-11-01 -m "Initial notes CLI with list command"
git checkout -q -b dev/delete-note
cat >> notes.py.new <<'PY'
import sys, pathlib

NOTES = pathlib.Path.home() / ".notes"

def main(argv):
    cmd = argv[1] if len(argv) > 1 else "list"
    if cmd == "list":
        for p in sorted(NOTES.glob("*.md")):
            print(p.stem)
    elif cmd == "delete":
        (NOTES / f"{argv[2]}.md").unlink()
        print(f"deleted {argv[2]}")

if __name__ == "__main__":
    main(sys.argv)
PY
mv notes.py.new notes.py
c 2026-11-21 -am "Add notes delete command"
git checkout -q main
g 2026-11-22 merge -q --no-ff dev/delete-note -m "Merge pull request #3 from dev/delete-note" -m "Add notes delete command"
git branch -q -D dev/delete-note
