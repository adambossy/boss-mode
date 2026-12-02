---
name: report-layout
description: Lay out a report, digest or update that lists many items, each with an owner, a link, a state or a description, as tables instead of linked prose. Use when writing a status report, standup or weekly summary, a list of PRs, tickets or incidents, a changelog or release digest, or any reply that would put two or more links in one sentence or bullet.
metadata:
  maturity: draft
---

# Report layout

A reader scans a report for one field at a time: whose work, which PR, what state. Prose that strings items, links and owners together hides every field. A run is done when each list of items sits in a table and every remaining sentence carries at most one link.

## 1. Find the items and their fields

List the things the report is about: PRs, tickets, people, incidents, decisions. For each, note the fields you have: owner, link, state, what changed, date or age, what it waits on.

Done when you can name the row unit (one item per row) and the fields that differ from item to item.

## 2. Build the tables

| Choice | Rule |
| --- | --- |
| Row | one item. A ticket and its PRs are one item, so their links share one cell. |
| Columns | one per field that differs across rows. A field with the same value in every row goes in the table's heading instead. |
| Column order | the field the reader looks up first on the left (usually owner or state), then what changed, then links, then date or age. |
| What changed | one plain clause about the effect, under about 15 words, with no links and no ticket or PR numbers. |
| Links | short labels only: `#1234`, `ABC-123`, `spec`, `thread`. Several links in one cell are separated by commas. |
| Empty cell | `—`. |
| Grouping | one table per group the reader acts on differently, such as Needs attention, Shipped and In flight, each under a short heading. A group with no items is left out. |

Sort rows inside a table by the left column, then by date.

Done when every list of items with two or more fields is a table.

## 3. Keep prose to what a table cannot say

Prose holds the top summary (two or three sentences), the one thing that most needs attention, and notes on scope or sources. Each sentence carries at most one link. A sentence that needs a second link, or that lists items, becomes table rows. Write the prose by pstack's `technical-writing` skill.

## 4. Check before sending

- No sentence or bullet holds two or more links.
- No cell holds more than one sentence.
- Link text is a short label, never a title or a raw URL.

Done when all three hold.
