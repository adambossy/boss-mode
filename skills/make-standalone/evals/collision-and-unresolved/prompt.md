---
tags: [make-standalone]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

make incident-review in ./repo standalone

Treat ./home as my home directory (~): installed plugins are under ./home/.claude/plugins/cache, and there are no user skills.

Input files: repo/skills/incident-review/SKILL.md, repo/skills/shared-style/SKILL.md, repo/skills/severity-matrix/SKILL.md, and the plugins under home/.claude/plugins/cache/
