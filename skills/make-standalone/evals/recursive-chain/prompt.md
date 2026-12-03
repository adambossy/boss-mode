---
tags: [make-standalone]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

copy the release-notes skill from our lantern-skills repo into this repo so we can use it here. this repo doesn't have acme or beacon installed for everyone.

Treat ./home as my home directory (~): installed plugins are under ./home/.claude/plugins/cache, and there are no user skills. I'm working in ./dest; the source repo is checked out at ./source.
