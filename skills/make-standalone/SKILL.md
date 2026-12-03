---
name: make-standalone
description: Copy a skill into a destination repo together with every skill and file it depends on, recursively, so it runs there with nothing else installed. Use when asked to copy, port or vendor a skill into a repo, or to make a skill standalone, self-contained or portable. Run it from the destination repo.
metadata:
  maturity: draft
---

# Make a skill standalone

A standalone skill runs from the repo that holds it. Everything it reads or invokes lives in that repo, either as a file inside the skill or as another skill beside it. A run is done when the destination holds the source skills, every dependency they need is copied or reported, and no reference points outside the destination.

## 1. Fix the source and the destination

- **Destination**: the git root of the current folder, unless the user names another repo. Its skills folder is the one it already uses, such as `skills/`, `.agents/skills/` or `.claude/skills/`. If it has none, ask which to create.
- **Sources**: the skills the user names, by path or by name. Find a skill named without a path in the source repo the user names, then in the installed plugins and user skills (step 2).
- The source repo is read-only. Every write goes to the destination.

When the source skill already lives in the destination, the run makes it standalone in place, and step 4 copies only its dependencies.

Done when you can name the destination's skills folder and the path of every source skill.

## 2. Map the dependencies, recursively

Read each source skill's `SKILL.md` and every file it ships. Record each reference to something outside the skill's own folder:

| Kind | Looks like |
| --- | --- |
| Skill invocation | `/plugin:skill`, `/skill` |
| Skill by name | "pstack's `technical-writing` skill", "the `tone` skill", "apply X's Y" |
| File outside the skill | a relative link that leaves the folder, such as `../../docs/x.md` or `../other-skill/SKILL.md`, or a file named inside another skill, such as "the `tracker-*.md` templates from Y" |
| Absolute or home path | `~/.claude/...`, `/Users/...`, a plugin cache path |
| Script | a script run from another skill's or package's folder |

Resolve each reference to its source on disk, taking the first match:

1. A skill or file already in the destination.
2. A skill or file in the source skill's own repo, such as a sibling skill it links to.
3. An installed plugin under `~/.claude/plugins/cache/<marketplace>/<plugin>/<version>/`, newest version first.
4. A user skill under `~/.claude/skills/` or `~/.agents/skills/`.

A reference with no match is unresolved. Then map each dependency found in 2 to 4 the same way, and its dependencies in turn, until a pass finds nothing new. Keep a list of what you have visited, so a cycle stops.

These are not dependencies, so leave them as they are: attribution and license notes, links to web pages, tools and MCP servers, and files the skill reads or writes in the user's project.

Done when every reference is resolved or unresolved, and a full pass finds nothing new.

## 3. Check each third-party license

The source repo the user named needs no check: the user chose to copy it. For every dependency from a plugin or another author's skill, read the license at the root of its plugin or repo, and any license inside the skill's folder. A permissive license (MIT, Apache-2.0, BSD, ISC) allows the copy, and its text travels with the copy. With no license, or a license that forbids redistribution, the dependency is blocked: do not copy it.

Done when every third-party dependency is cleared or blocked.

## 4. Copy into the destination

| What | Copy to |
| --- | --- |
| A source skill | the destination's skills folder, under its own name, with all of its files |
| A whole skill that is read or invoked as a skill | the same folder, beside the skills that need it, with all of its files |
| Some files of a skill or package, not the skill itself | the folder of the skill that uses them: `references/` for documents and templates, `scripts/` for scripts |

- Copy each file byte for byte. Step 5 changes only the references.
- Put a third-party source's license next to its copy: `LICENSE` in a copied skill's folder, or `LICENSE-<source>` beside copied files.
- Record where each third-party copy came from: `metadata.source: <plugin> <version> <path>` in a copied skill's frontmatter, or one bullet per file in `references/SOURCES.md`.
- A skill the destination already holds with identical content is reused, not copied again. If it holds a different skill with the same name, stop and ask the user. Never overwrite it.

Done when every source skill and every cleared dependency is in the destination.

## 5. Point every reference at its copy

In every file copied or changed in step 4, replace each reference with a relative markdown link to the destination's copy, phrased as an instruction to read it, such as "Read [technical-writing](../technical-writing/SKILL.md) and follow it." This replaces `/plugin:skill` invocations too: an agent can read a linked file even when the skill sets `disable-model-invocation`. Remove fallbacks that existed only because the dependency might be missing, such as "if it is available". Leave every other word unchanged.

Done when every resolved reference is a relative link inside the destination.

## 6. Verify

- Search everything copied or changed for plugin namespaces (`/name:name`), home and absolute paths, plugin cache paths, paths into the source repo, and the names of the source libraries.
- Open every relative link and check that its file exists in the destination.
- Each match that remains is an attribution, a web link, a project file, or a blocked or unresolved dependency.
- The source repo has no changes.

Done when all four hold.

## 7. Report

| Dependency | Needed by | Source and version | Copied to | License |
| --- | --- | --- | --- | --- |

List reused, blocked and unresolved dependencies under the table, one bullet each, with the reference that needs it. Format the report by [pretty-print-report](../pretty-print-report/SKILL.md).
