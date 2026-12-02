---
name: sync-tickets
description: Review a repo and every open ticket in its issue tracker, then bring the tracker up to date with what the code shows, after the user approves each change. Use when asked to sync tickets, update the tracker or backlog from the repo, close tickets that already shipped, or find stale or duplicate tickets.
metadata:
  maturity: draft
---

# Sync tickets

A run is done when every open ticket for this repo has a row in the final report, and each approved update is applied in the tracker.

Write every table cell and tracker comment by pstack's `technical-writing` skill: read its `SKILL.md` before you write the first one.

## 1. Read the tracker config

Read `docs/agents/issue-tracker.md`. Matt Pocock's skills share this file, so keep its format. Its operations (list, comment, close, change status) are the only way you touch the tracker.

If the file is missing, set it up, then continue:

1. Pick a default. A `.scratch/` folder means local markdown. Otherwise, a GitHub or GitLab remote means that host.
2. Ask the user one question: the default, or Linear, or another tracker described in one paragraph.
3. Write the file. For GitHub, GitLab or local markdown, copy the matching `issue-tracker-*.md` template from Matt's `setup-matt-pocock-skills` skill. For Linear, use [references/linear.md](references/linear.md). For any other tracker, write the user's paragraph as the file.

Done when the file exists and names how to list, comment on, and close a ticket, and which status means in progress and which means done. If it names no such status, add `in-progress` and `done` to the file and use them.

## 2. Review the repo

Find the review window. The `Last ticket sync:` line in the config file gives a date and commit. With no line, start at the oldest open ticket's creation date.

Collect, for that window:

- Merged PRs: `gh pr list --state merged` (or the tracker host's equivalent), or merge commits in `git log` when there is no host.
- Commits on the default branch, with their messages.
- Open branches and open PRs, with their last commit date.

Done when you hold a list of merged work, in-flight work and their links.

## 3. List the open tickets

List every ticket in a state that is not done, for this repo or its project only. Read each ticket's body and comments.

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

## 5. Propose the updates

Show one table, one row per open ticket, numbered:

| # | Ticket | Title | Now | Proposed | Evidence |
| --- | --- | --- | --- | --- | --- |

Below it, give the exact text of each comment you will post. Ask the user which rows to apply.

## 6. Apply the approved rows

The tracker is shared state, so apply only the rows the user approved, using the config file's operations. Each Done, Stale and Duplicate row gets its comment, with the evidence link, before any status change.

Then set the `Last ticket sync:` line in `docs/agents/issue-tracker.md` to today's date and the default branch's short commit hash.

## 7. Report

End with this table, one row per open ticket:

| Ticket | Title | Update | Evidence |
| --- | --- | --- | --- |

`Update` says what changed, or `none` with the reason. `Evidence` is a link to the PR, commit or file. With no remote to link to, give the short hash and the commit subject.
