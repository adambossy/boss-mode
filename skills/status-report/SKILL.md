---
name: status-report
description: Write a status update for one workstream, a set of people, or both, from evidence in the issue tracker, code host, chat and docs, with a link on every item. Use when asked for a status report, status update, weekly update or standup summary for a project or team, when asked what someone has been working on, or what changed since the last update.
argument-hint: "[workstream or people] [labels, projects, title keywords, repos, channels, people, since]"
metadata:
  maturity: draft
---

# Status report

A run is done when the user has the report in chat, every item in it carries a link, and the report is saved for the next run to diff against.

The tools are read-only for this skill. Search, list and read. Never post, comment, react or change a status.

## 1. Fix the scope and the window

Settle these, asking once for whatever is missing. Take each from the request or the skill's arguments first, then from the saved scope at `<reports folder>/<slug>/scope.md`:

- **Workstream**: its filters, as any mix of tracker labels, tracker projects, title keywords, code repos and chat channels. Work matching any filter is in scope.
- **People**: the people to report on. With a workstream and no people, report on everyone with work in scope. With people and no workstream, report on all of their work.
- **Window**: from the date of the last report to today, unless the request gives a start date. Look for the last report in the reports folder (step 6). With no last report, use the last 7 days and say that this is the first report.

Done when you can name the filters, the people and the window.

## 2. Map each person to their accounts

Build one row per person: name, email, tracker user, code-host login, chat handle. Start from `people.md` in the reports folder if it exists. Fill gaps from user lists in each tool, and from the author and assignee fields on the work you find. A login that does not match a name is a lead. Confirm it from an email, a profile or an assignee before you use it.

Done when every person has a row. A blank cell means that you searched for the account and did not find it.

## 3. Gather evidence from each source

Query each source for the window and the people. [references/sources.md](references/sources.md) has the queries for Linear, GitHub, Slack and Notion. If the user gave exports or files, those are the sources.

| Source | What to collect |
| --- | --- |
| Issue tracker | tickets in scope that changed in the window, plus every open ticket in scope, with status, assignee and last update |
| Code host | PRs merged, opened or updated in the window, with author, review state and linked ticket |
| Chat | messages that say blocked, waiting, shipped, decided, or slipped, in the workstream's channels and from the people |
| Docs | specs, plans and notes created or edited in the window |

Collect open tickets in scope whatever their age. A ticket nobody touched for weeks is the stale work the report exists to surface.

If a source fails or you cannot reach it, record the source and the error, and continue with the rest.

Done when each source is either queried or recorded as unreachable.

## 4. Merge the evidence into items

One item is one piece of work. A ticket, its PRs and the messages about it form one item. Join them by the ticket id in a branch name, PR title or message. When no id links them, join them only if they plainly describe the same change.

Give each item one state, using the first row that matches:

| State | Evidence |
| --- | --- |
| Shipped | PR merged or ticket done in the window |
| Blocked | blocked status or label, or a message in the window that says the work waits on someone or something |
| Stale | started, and no commit, PR update, ticket change or message for 7 or more days |
| In flight | started, with activity in the last 7 days |

Started means in progress, in review, or with an open PR. Leave out tickets that nobody has started, and items outside the workstream. If an item's scope is unclear, keep it and say so in its row.

Done when every item has a state, an owner and at least one link. An item with no link leaves the report.

## 5. Compare with the last report

With a last report, list what changed since it:

- New items, and items that shipped.
- Items that became blocked or stale, and blockers that cleared.
- Items in the last report that no longer appear, with the reason: canceled, moved out of scope, or reassigned.

## 6. Write and save the report

Lay it out by [pretty-print-report](../pretty-print-report/SKILL.md): items in tables, fields on their own lines, everything else in one-sentence bullets. Read it before you write. Invoke `/pstack:technical-writing` for the words if it is available; otherwise follow the fallback that pretty-print-report gives.

```markdown
# <Workstream or people> status, <today>

**Window:** <start> to <today>, <since the report of <date> | first report>

**Unreachable:** <each source that failed, and why>

## Summary
- <up to 3 one-sentence bullets: the state of the work, then the one thing that most needs attention>

## Work
| State | Owner | Item | Status | Since last report | Links |
```

Every item is one row of the one table, sorted by State (Blocked, Stale, In flight, Shipped, Dropped), then by Owner. Item is what the work does for a user, in a short clause. Status is what the reader needs about the row: what it waits on, days idle, review state, or merge date. Since last report is new, shipped, became blocked, became stale, blocker cleared, or `—`; leave the column out on a first report. Dropped rows are items from the last report that no longer qualify, with the reason (canceled, out of scope, reassigned) in Status. A person with no evidence gets one row with State `No evidence`, Item `—`, and the sources searched in Status. The Owner column carries the person, so there is no section per person. Leave out the Unreachable line when every source answered. The report holds nothing else: people, filters and sources live in `scope.md`, and scope calls, assumptions and file paths stay out.

Save the report as `<reports folder>/<workstream or people slug>/<today>.md`, the filters and people as `<reports folder>/<slug>/scope.md`, and the account map as `<reports folder>/people.md`. The reports folder is the one the user names. The default is `.scratch/status-reports/` in the current repo.

Done when the report is in chat and all three files are saved.
