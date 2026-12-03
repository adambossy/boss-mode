---
tags: [make-standalone]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

make the skills in ./repo standalone. they lean on a couple of installed plugins and I want the repo to work on a machine that doesn't have them.

Treat ./home as my home directory (~): installed plugins are under ./home/.claude/plugins/cache, and there are no user skills.

Input files: repo/README.md, repo/skills/release-notes/SKILL.md, repo/skills/weekly-digest/SKILL.md, and the plugins under home/.claude/plugins/cache/
