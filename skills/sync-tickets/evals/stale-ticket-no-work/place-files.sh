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

def title(text):
    return text.splitlines()[0].lstrip("# ")

def main(argv):
    for p in sorted(NOTES.glob("*.md")):
        print(title(p.read_text()))

if __name__ == "__main__":
    main(sys.argv)
PY
git add -A; c 2026-06-20 -m "Initial notes CLI with list command"
sed -i.bak 's/    return text.splitlines()\[0\].lstrip("# ")/    lines = text.splitlines()\n    return lines[0].lstrip("# ") if lines else "(untitled)"/' notes.py && rm notes.py.bak
c 2026-09-15 -am "Show (untitled) for empty note files instead of crashing"
echo "# notes-cli" > README.md; echo "Run \`python notes.py\` to list your notes." >> README.md
git add README.md; c 2026-10-02 -m "Add README"
