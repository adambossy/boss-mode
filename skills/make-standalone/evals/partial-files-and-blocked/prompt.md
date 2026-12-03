---
tags: [make-standalone]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

bring my setup-tracker skill over into this repo and make it self-contained. it pulls bits from other plugins and this repo is public.

Treat ./home as my home directory (~): installed plugins are under ./home/.claude/plugins/cache, and there are no user skills. I'm working in ./dest; the source repo is checked out at ./source.
