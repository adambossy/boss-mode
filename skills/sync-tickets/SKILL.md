---
name: sync-tickets
description: Review a repo and every open ticket in its issue tracker, then bring the tracker up to date with what the code shows, after the user approves each change. Use when asked to sync tickets, update the tracker or backlog from the repo, close tickets that already shipped, or find stale or duplicate tickets.
argument-hint: "[scope: labels, projects or name patterns; tickets matching any are synced]"
metadata:
  maturity: draft
---

# Sync tickets

A run is done when every open ticket for this repo is accounted for in the final report, by its own row or a group's count, and each approved update is applied in the tracker.

Write every table cell and tracker comment by pstack's `technical-writing` skill (`/pstack:technical-writing`), lay out the proposal and the report by the `pretty-print-report` skill, and size each tracker comment by the `progressive-disclosure` skill (step 5). Read all three `SKILL.md` files before you write the first line. The columns given below are fixed; `pretty-print-report` governs the cells, the link labels and the prose around the tables.

## 1. Read the tracker config

Read `docs/agents/issue-tracker.md`. Matt Pocock's skills share this file, so keep its format. Its operations (list, comment, close, change status) are the only way you touch the tracker.

If the file is missing, set it up, then continue:

1. Pick a default. A `.scratch/` folder means local markdown. Otherwise, a GitHub or GitLab remote means that host.
2. Ask the user one question: the default, or Linear, or another tracker described in one paragraph.
3. Write the file. For GitHub, GitLab or local markdown, copy the matching `issue-tracker-*.md` template from Matt's `setup-matt-pocock-skills` skill. For Linear, use [references/linear.md](references/linear.md). For any other tracker, write the user's paragraph as the file.

Done when the file exists and names how to list, comment on, and close a ticket, and which status means in progress and which means done. If it names no such status, add `in-progress` and `done` to the file and use them.

## 2. Review the repo

Find the review window. A `Last ticket sync:` line in the config file with the same scope as this run (step 3) gives a date and commit. With no such line, start at the oldest open ticket's creation date.

Collect, for that window:

- Merged PRs: `gh pr list --state merged` (or the tracker host's equivalent), or merge commits in `git log` when there is no host.
- Commits on the default branch, with their messages.
- Open branches and open PRs, with their last commit date.

Done when you hold a list of merged work, in-flight work and their links.

## 3. List the open tickets

List every ticket in a state that is not done, within the scope. Read each ticket's body and comments.

The scope comes from the user's request: labels, projects, or a pattern for either, such as "the `Mobile` label, or any project named `Mobile*`". A ticket is in scope when it matches any of them. With no scope given, the scope is the repo's project. If no single project maps to the repo and the open tickets span more than one, ask the user for a scope before you list.

## 4. Match each ticket to evidence

For each ticket, look for, strongest first:

1. A merged PR, branch or commit that names the ticket id (`#12`, `ENG-123`, the local file name).
2. A merged PR or commit whose change does what the ticket asks.
3. Code on the default branch that does what the ticket asks. Read the code; a title match is a lead, not evidence.

Then pick one update:

| Update | When |
| --- | --- |
| Done | merged work does what the ticket asks, and the code on the default branch confirms it |
| In progress | an open branch or PR does the work |
| Comment | partial work landed; the comment says what shipped and what is left |
| Stale | no matching work, and no ticket or code activity in 60 days; comment asking whether it is still wanted |
| Duplicate | another open ticket asks for the same thing; comment linking the older ticket |
| No change | the ticket's status already matches the evidence |

Stale and Duplicate only flag a ticket. Closing it is the user's call.

A started ticket (in progress or in review) that goes stale gets its own row: someone claimed it. An unstarted ticket (backlog, todo, triage) that goes stale joins one group per status instead. A stale backlog is a planning question, not a per-ticket one.

## 5. Propose the updates

With 30 or fewer open tickets, show one table, one row per open ticket, numbered:

| # | Ticket | Title | Now | Proposed | Evidence |
| --- | --- | --- | --- | --- | --- |

With more, give a row only to tickets whose proposed update is not No change, and not a stale group. Then add one numbered row per stale group, and one unnumbered line of No change counts by status:

| # | Group | Tickets | Oldest | Proposed |
| --- | --- | --- | --- | --- |
| 12 | Stale in Backlog | 866 | 2025-03-04 | Comment asking whether each is still wanted |

Save each group's ticket list to `.scratch/sync-tickets/<date>-<group>.md`, and link the file from its row, so the user can check which tickets a group holds.

Below the tables, give the exact comment for every row. A group shares one comment. Ask the user which rows to apply.

Every update gets a comment, status changes included, so the ticket records why it changed. Write each comment like the `## In brief` section of the `progressive-disclosure` skill, with no heading: prose that sums up the update on its own, about twice what you would say about it in passing. Rank its facts the same way: first the update and the evidence for it, with a link, then what is left or did not ship. For example: "#123 merged on Nov 3 and adds the export button, so this ticket is done. The CSV option it also asked for did not ship."

If the config file has a `Comment suffix:` line, or the user's request names a suffix, end every comment with it, after a space.

## 6. Apply the approved rows

The tracker is shared state, so apply only the rows the user approved, using the config file's operations. Post each row's comment first, then change its status. If the user approves a row but declines its comment, ask once whether to change the status without a record, since the comment is the only record of why it changed.

Then set the `Last ticket sync:` line for this scope in `docs/agents/issue-tracker.md` to today's date, the default branch's short commit hash, and the scope, such as `Last ticket sync: 2026-12-02 a1b2c3d (label Mobile, projects Mobile*)`. Keep one line per scope.

## 7. Report

Give this table, with the same rows as the proposal: one per ticket, or, with more than 30 tickets, one per proposed ticket and per group:

| Ticket | Title | Update | Evidence |
| --- | --- | --- | --- |

`Update` says what changed, or `none` with the reason. `Evidence` is a link to the PR, commit or file. With no remote to link to, give the short hash and the commit subject. A group row gives its ticket count, how many were updated, and the link to its saved list. Close with the No change counts by status.
