# Boss Mode

A personal library of agent skills. It sits on top of four libraries installed whole: [pstack](https://github.com/poteto/pstack), [Matt Pocock's skills](https://github.com/mattpocock/skills), [GStack](https://github.com/garrytan/gstack) and ponytail. Boss Mode only holds what is new or changed.

## Skills

| Skill | Maturity | What it does |
| --- | --- | --- |
| [priority-tickets](skills/priority-tickets/SKILL.md) | draft | Lists the highest-priority open tickets in a scope you pass in, grouped by urgency and progress |
| [write-skill](skills/write-skill/SKILL.md) | draft | Writes or tightens a skill, proves it on reviewed examples, and records how far it has been tested |
| [progressive-disclosure](skills/progressive-disclosure/SKILL.md) | draft | Rewrites a text as standalone summaries that start at one sentence and double in length |

## Maturity

Every skill carries `metadata.maturity` in its frontmatter and a dated log in `EVIDENCE.md`:

- **draft**: written or changed, not yet re-run on its eval cases.
- **tested**: every eval case run and approved since the last behavior change.
- **proven**: tested, and used for real at least 5 times across 2 or more repos with no correction.

## Credits

`write-skill` adapts ideas from Matt Pocock's `writing-great-skills` (MIT, Copyright (c) 2026 Matt Pocock), GStack's `write-skill` (MIT, Copyright (c) 2026 Garry Tan) and Anthropic's `skill-creator`.
