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

Write four sections unless the user asks for a different number. Section 1 is one sentence of about 25 words. Each later section is about twice as long as the one before it:

| Section | Heading | Target words |
| --- | --- | --- |
| 1 | `## In one sentence` | ~25 |
| 2 | `## In brief` | ~50 |
| 3 | `## In more depth` | ~100 |
| 4 | `## In detail` | ~200 |

Double the target again for each extra section, headed `## At ~N words`. The source is the text to summarize, without the user's request. Drop sections from the end until the last target is shorter than the source, because a summary as long as its source adds nothing.

Above the sections, write one `#` title that states the source's main point.

Done when every section has a heading and a target.

## 3. Write each section as a complete summary

Write each section from scratch, not as a continuation of the one above it:

- Section 1 states the top-ranked fact as one sentence that most accurately sums up the whole source.
- Each later section covers everything the earlier sections said, then adds the next facts in rank order until it reaches its target, leaving out the lower-ranked rest.
- Reword earlier facts to fit the new length rather than pasting in an earlier section's sentences.
- A later section can state an earlier fact more precisely. It never contradicts one.
- Use the source's own names for systems, people, files and commands.

Read pstack's `technical-writing` skill in full and apply it to every section, treating the output as reference. It cannot be invoked, so read the file: `find ~/.claude/plugins -path '*pstack*technical-writing/SKILL.md' | head -1`. Sections 1 and 2 are prose. Sections 3 and up can use short lists or a table when the source has several items that share properties.

Done when every section draft exists.

## 4. Check before sending

Count the words of each section body, leaving out its heading and markdown syntax such as table pipes and bullet markers, and confirm:

- Each section is within 25% of its target.
- Section 1 is one sentence.
- Each section makes sense to a reader who skips every other section.
- No section contradicts another, and none states a fact the source does not support.

Done when all four hold.
