---
name: pretty-print-report
description: Format dense information as tables, short labeled fields and one-sentence bullets instead of paragraphs. Use when a reply lists several things that share properties, such as people, tasks, records, options, results or events, or when a sentence or bullet would carry two or more links or several facts.
metadata:
  maturity: draft
---

# Pretty print report

A reader scans dense information for one fact at a time. Every fact needs a place the eye can land on by itself. A run is done when items sit in tables, fields sit on their own lines, and everything else is short bullets.

## 1. Sort the content into four shapes

| Shape | What goes in it | Layout |
| --- | --- | --- |
| Items | things that share two or more properties: records, tasks, people, options, results, events | a table, by step 2 |
| Fields | one labeled value that frames the whole reply, such as a date range, a source or a scope | its own line, by step 3 |
| Notes | facts about the reply itself: assumptions, gaps, caveats | bullets, by step 3 |
| Summary | what the content adds up to, and the one thing that most needs the reader | up to 3 bullets, by step 3 |

A numbered list, a paragraph per item, and a run of bullets that each repeat the same kinds of facts are all items, so they become tables. An answer about one item stays prose: one to four sentences, each with at most one link.

Done when every piece of content has a shape.

## 2. Build the tables

| Choice | Rule |
| --- | --- |
| Row | one item. Parts of one thing share its row, so their links share one cell. |
| Columns | one per property that differs across rows. A property with the same value in every row goes in the table's heading instead. |
| Column order | the group first, then the property the reader looks rows up by, then the rest in the order the reader needs them, with links and dates last. |
| Cells | one value or one plain clause, under about 15 words, with links only in the links column. |
| Links | short labels only, such as an id, a number, or one word like `doc` or `thread`. Several links in one cell are separated by commas. |
| Empty cell | `—`. |
| Grouping | alike items share one table, with the group as its first column when the reader treats groups differently, because separate markdown tables size their columns separately and never line up. Items that need different columns go in a separate table. |

Sort rows by group, the group that most needs the reader first, then by the lookup column, then by date.

Done when every list of items is a table, and alike items share one.

## 3. Keep everything outside the tables to one fact per line

- **A field** is one line, `**Label:** value`. A field that holds several values is a `**Label**` line followed by one bullet per value.
- **A note** is one bullet holding one sentence. Group notes under a short heading such as Notes or Assumptions.
- **The summary** is at most 3 bullets, one sentence each, right under the title and fields.
- **A link** outside a table appears at most once per bullet or line.
- Separate blocks with a blank line, so no two fields or bullets run together into one paragraph.

Invoke `/pstack:technical-writing` for the words if it is available. Otherwise write short sentences, use the real names, and leave nothing a reader has to decode.

Done when no paragraph outside a table runs longer than one sentence.

## 4. Check before sending

- Every list of items is a table, including one hidden in a paragraph, and alike items share one table.
- Every field sits on its own line, and every value in a multi-value field has its own bullet.
- Every bullet holds one sentence and at most one link.
- No cell holds more than one sentence, and link text is a short label, never a title or a raw URL.

Done when all four hold.
