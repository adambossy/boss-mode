---
name: clearly-format-report
description: Lay out a report, digest or update that lists many items, each with an owner, a link, a state or a description, as tables, short fields and bullets instead of linked prose. Use when writing a status report, standup or weekly summary, a list of PRs, tickets or incidents, a changelog or release digest, or any reply that would put two or more links in one sentence or bullet.
metadata:
  maturity: draft
---

# Clearly format report

A reader scans a report for one fact at a time: whose work, which PR, what state, what window. Every fact needs a place the eye can land on by itself. A run is done when items sit in tables, fields sit on their own lines, and everything else is short bullets.

## 1. Sort the content into four shapes

| Shape | What goes in it | Layout |
| --- | --- | --- |
| Items | things with two or more fields each: PRs, tickets, findings, people's work, blockers | a table, by step 2 |
| Fields | one labeled value that frames the report: window, people, sources, filters, project, status | its own line, by step 3 |
| Notes | facts about scope, assumptions, gaps, where files were saved | bullets, by step 3 |
| Summary | the state of the work and the one thing that most needs attention | up to 3 bullets, by step 3 |

A numbered list of findings, a paragraph per person, and a run of linked bullets are all items, so they become tables. An answer about one item stays prose: one to four sentences, each with at most one link.

Done when every piece of content has a shape.

## 2. Build the tables

| Choice | Rule |
| --- | --- |
| Row | one item. A ticket and its PRs are one item, so their links share one cell. |
| Columns | one per field that differs across rows. A field with the same value in every row goes in the table's heading instead. |
| Column order | the group first, then the field the reader looks up next (usually owner), then what changed, then links, then date or age. |
| What changed | one plain clause about the effect, under about 15 words, with no links and no ticket or PR numbers. |
| Links | short labels only: `#1234`, `ABC-123`, `spec`, `thread`. Several links in one cell are separated by commas. |
| Empty cell | `—`. |
| Grouping | alike items share one table, with the group (such as Needs attention, In flight, Shipped) as its first column, because separate markdown tables size their columns separately and never line up. Items that need different columns go in a separate table. |

Sort rows by group, most urgent group first, then by owner, then by date.

Done when every list of items is a table, and alike items share one.

## 3. Keep everything outside the tables to one fact per line

- **A field** is one line, `**Label:** value`. A field that holds several values (people, sources, filters) is a `**Label**` line followed by one bullet per value.
- **A note** is one bullet holding one sentence. Group notes under a short heading such as Notes or Assumptions.
- **The summary** is at most 3 bullets, one sentence each, right under the title and fields.
- **A link** outside a table appears at most once per bullet or line.
- Separate blocks with a blank line, so no two fields or bullets run together into one paragraph.

Write the words by pstack's `technical-writing` skill: short sentences, the real names, nothing a reader has to decode.

Done when no paragraph outside a table runs longer than one sentence.

## 4. Check before sending

- Every list of items is a table, including findings, blockers and per-person work, and alike items share one table.
- Every field sits on its own line, and every value in a multi-value field has its own bullet.
- Every bullet holds one sentence and at most one link.
- No cell holds more than one sentence, and link text is a short label, never a title or a raw URL.

Done when all four hold.
