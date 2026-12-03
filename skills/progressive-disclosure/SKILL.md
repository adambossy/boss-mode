---
name: progressive-disclosure
description: Rewrite a body of text as sections that each summarize all of it, starting with one sentence and doubling in length each section. Use when asked for a progressive-disclosure version of a doc, thread, ticket or report, or for a summary a reader can stop reading at any depth.
metadata:
  maturity: draft
---

# Progressive disclosure

A reader stops at whatever depth they have time for. Each section therefore covers the whole source on its own, at a finer level of detail than the section before it. A run is done when every section stands alone, the sections double in length, and no section contradicts another.

## 1. Read the source and rank its facts

Read all of the source. List its facts in order of importance to someone who has not read it: the outcome or decision first, then the reason, then who and what it affects, then what happens next, then the details that support those.

Done when every fact a reader would act on has a rank.

## 2. Set the length of each section

Write four sections unless the user asks for a different number. Section 1 is what you would say if someone asked what the source is about in passing. Each later section is about twice as long as the one before it, so the sizes scale with section 1:

| Section | Heading |
| --- | --- |
| 1 | `## In one sentence` |
| 2 | `## In brief` |
| 3 | `## In more depth` |
| 4 | `## In detail` |

Head each extra section `## In more detail`. The source is the text to summarize, without the user's request. Write fewer sections when the source is short: stop before any section that, at twice the length of the one before it, would be more than two-thirds as long as the source, because a summary that long nearly repeats it.

If the user asks for only some sections, size them as if every section were written, and output only the ones asked for.

Above the sections, write one `#` title that states the source's main point.

Done when the number of sections is set.

## 3. Write each section as a complete summary

Write each section from scratch, not as a continuation of the one above it:

- Section 1 is what you would say if someone asked what the source is about in passing. It sums up the whole source as accurately as it can.
- Each later section covers everything the earlier sections said, then adds the next facts in rank order until it reaches its target, leaving out the lower-ranked rest.
- Reword earlier facts to fit the new length rather than pasting in an earlier section's sentences.
- A later section can state an earlier fact more precisely. It never contradicts one.
- Use the source's own names for systems, people, files and commands.

Read pstack's `technical-writing` skill in full and apply it to every section, treating the output as reference. It cannot be invoked, so read the file: `find ~/.claude/plugins -path '*pstack*technical-writing/SKILL.md' | head -1`. Sections 1 and 2 are prose. Sections 3 and up can use short lists or a table when the source has several items that share properties.

Done when every section draft exists.

## 4. Check before sending

Count the words of each section body, leaving out its heading and markdown syntax such as table pipes and bullet markers, and confirm:

- Section 1 is what you would say if someone asked what the source is about in passing.
- Each later section is 1.5 to 2.5 times as long as the one before it.
- Each section makes sense to a reader who skips every other section.
- No section contradicts another, and none states a fact the source does not support.

Done when all four hold.
