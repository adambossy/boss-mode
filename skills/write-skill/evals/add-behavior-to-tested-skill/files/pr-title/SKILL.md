---
name: pr-title
description: Writes a pull request title from the branch's commits. Use when opening a PR or when asked to title one.
metadata:
  maturity: tested
---

# PR title

1. Read the commits on the branch with `git log main..HEAD --format=%s`.
2. Pick the conventional-commit type that covers most of them: `feat`, `fix`, `refactor`, `docs`, `test` or `chore`.
3. Write `<type>(<area>): <change>`, where area is the top-level folder most commits touch and change is under 60 characters, lowercase, with no trailing period.

Done when the title is one line, matches that pattern, and describes the branch as a whole rather than its last commit.
