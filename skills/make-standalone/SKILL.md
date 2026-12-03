---
name: make-standalone
description: Make a skill standalone by copying every skill and file it depends on, recursively, into the repo that holds it, and pointing its references at the copies. Use when asked to make a skill standalone, self-contained or portable, to vendor or inline its dependencies, or to stop a skill depending on installed plugins or skill libraries.
metadata:
  maturity: draft
---

# Make a skill standalone

A standalone skill runs from its own repo alone. Everything it reads or invokes lives in that repo, either as a file inside the skill or as another skill beside it. A run is done when no reference in the target skills, or in anything copied for them, points outside the repo.

## 1. Find the repo and the targets

The repo is the git root that holds the target skill. Its skills folder is the folder that holds the target, such as `skills/`, `.agents/skills/` or `.claude/skills/`. The targets are the skills the user names, or every skill in the folder when the user asks for the whole repo.

Done when you can name the repo root, the skills folder and the targets.

## 2. Map the dependencies, recursively

Read each target's `SKILL.md` and every file the skill ships. Record each reference to something outside the skill's own folder:

| Kind | Looks like |
| --- | --- |
| Skill invocation | `/plugin:skill`, `/skill` |
| Skill by name | "pstack's `technical-writing` skill", "the `tone` skill", "apply X's Y" |
| File outside the skill | a relative link that leaves the folder, such as `../../docs/x.md`, or a file named inside another skill, such as "the `tracker-*.md` templates from Y" |
| Absolute or home path | `~/.claude/...`, `/Users/...`, a plugin cache path |
| Script | a script run from another skill's or package's folder |

Resolve each reference to its source on disk, taking the first match:

1. A skill or file already in the repo.
2. An installed plugin under `~/.claude/plugins/cache/<marketplace>/<plugin>/<version>/`, newest version first.
3. A user skill under `~/.claude/skills/` or `~/.agents/skills/`.

A reference with no match is unresolved. Then map each resolved dependency the same way, and its dependencies in turn, until a pass finds nothing new. Keep a list of what you have visited, so a cycle stops.

These are not dependencies, so leave them as they are: attribution and license notes, links to web pages, tools and MCP servers, and files the skill reads or writes in the user's project.

Done when every reference is resolved or unresolved, and a full pass finds nothing new.

## 3. Check each source's license

Read the license at the root of the source's plugin or repo, and any license inside the skill's folder. A permissive license (MIT, Apache-2.0, BSD, ISC) allows the copy, and its text travels with the copy. With no license, or a license that forbids redistribution, the dependency is blocked: do not copy it.

Done when every dependency is cleared or blocked.

## 4. Copy each cleared dependency

| Dependency | Copy to |
| --- | --- |
| A whole skill that is read or invoked as a skill | a sibling skill in the skills folder, under its own name, with all of its files |
| Some files of a skill or package, not the skill itself | the folder of the skill that uses them: `references/` for documents and templates, `scripts/` for scripts |

- Copy each file byte for byte. Step 5 changes only the references.
- Put the source's license next to the copy: `LICENSE` in a sibling skill's folder, or `LICENSE-<source>` beside copied files.
- Record where each copy came from: `metadata.source: <plugin> <version> <path>` in a sibling skill's frontmatter, or one bullet per file in `references/SOURCES.md`.
- If the skills folder already holds a different skill with the same name, stop and ask the user. Never overwrite it.

Done when every cleared dependency has a copy, a license and a recorded source.

## 5. Point every reference at its copy

Replace each reference with a relative markdown link to the copy, phrased as an instruction to read it, such as "Read [technical-writing](../technical-writing/SKILL.md) and follow it." This replaces `/plugin:skill` invocations too: an agent can read a linked file even when the skill sets `disable-model-invocation`. Rewrite the outside references inside copied skills the same way. Remove fallbacks that existed only because the dependency might be missing, such as "if it is available". Leave every other word unchanged.

Done when every resolved reference is a relative link.

## 6. Verify

- Search the targets and every copy for plugin namespaces (`/name:name`), home and absolute paths, plugin cache paths, and the names of the source libraries.
- Open every relative link and check that its file exists.
- Each match that remains is an attribution, a web link, a project file, or a blocked or unresolved dependency.

Done when all three hold.

## 7. Report

| Dependency | Needed by | Source and version | Copied to | License |
| --- | --- | --- | --- | --- |

List blocked and unresolved dependencies under the table, one bullet each, with the reference that needs it. Format the report by [pretty-print-report](../pretty-print-report/SKILL.md).
