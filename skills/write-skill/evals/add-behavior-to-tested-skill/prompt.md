---
tags: [write-skill]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

update my pr-title skill in ./pr-title/ so that when the branch name contains a Linear ticket id like SPA-1234, the title ends with it in brackets, e.g. fix(api): handle empty payload [SPA-1234]

Input files: pr-title/SKILL.md, pr-title/EVIDENCE.md
