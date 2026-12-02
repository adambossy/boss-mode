# Boss Mode

A personal library of agent skills. It sits on top of four libraries installed whole: [pstack](https://github.com/poteto/pstack), [Matt Pocock's skills](https://github.com/mattpocock/skills), [GStack](https://github.com/garrytan/gstack) and ponytail. Boss Mode only holds what is new or changed.

## Skills

| Skill | Maturity | What it does |
| --- | --- | --- |
| [report-layout](skills/report-layout/SKILL.md) | draft | Lays out reports and digests that list many items as tables, one row per item, with at most one link per sentence |
| [status-report](skills/status-report/SKILL.md) | draft | Reports what shipped, what is in flight, and what is blocked or stale for a workstream or a set of people, with a link on every item |
| [write-skill](skills/write-skill/SKILL.md) | draft | Writes or tightens a skill, proves it on reviewed examples, and records how far it has been tested |

## Maturity

Every skill carries `metadata.maturity` in its frontmatter and a dated log in `EVIDENCE.md`:

- **draft**: written or changed, not yet re-run on its eval cases.
- **tested**: every eval case run and approved since the last behavior change.
- **proven**: tested, and used for real at least 5 times across 2 or more repos with no correction.

## Credits

`write-skill` adapts ideas from Matt Pocock's `writing-great-skills` (MIT, Copyright (c) 2026 Matt Pocock), GStack's `write-skill` (MIT, Copyright (c) 2026 Garry Tan) and Anthropic's `skill-creator`.
