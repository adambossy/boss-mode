---
tags: [make-standalone]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

can you make my setup-tracker skill in ./repo self-contained? it pulls bits from other plugins and I'm publishing this repo.

Treat ./home as my home directory (~): installed plugins are under ./home/.claude/plugins/cache, and there are no user skills.

Input files: repo/README.md, repo/skills/setup-tracker/SKILL.md, and the plugins under home/.claude/plugins/cache/
