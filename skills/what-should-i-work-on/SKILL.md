---
name: what-should-i-work-on
description: Pick the three tickets the user should work on next, from the open tickets assigned to them or to nobody, ranked by business impact, priority, deadline, who asked, the user's expertise and effort. Use when asked "what should I work on next?", "what's next for me?", "pick my next ticket", or to prioritize the user's queue.
argument-hint: "[scope: teams, projects or labels; hours available]"
metadata:
  maturity: draft
---

# What should I work on?

A run is done when the user has three ranked tickets in chat, each with its score broken down and a link.

The tracker is read-only for this skill. Search, list and read. Never assign, comment or change a status; offer to assign the pick to the user at the end.

## 1. List the candidates

Use the tracker named in `.scratch/agents/issue-tracker.md` if the repo has one, otherwise the tracker the user's tools reach (in Linear, `assignee: "me"`). List open tickets that are:

- assigned to the user, or
- unassigned, in the user's teams, or in the scope the user gave.

Drop tickets that are done, canceled, blocked by an open ticket, or in progress under someone else. Read each candidate's body, labels, comments and linked customer requests.

Done when you hold the candidate list. With more than 50, keep the 50 with the highest tracker priority and say how many you cut.

## 2. Learn the user's expertise

From the last 90 days, collect what the user shipped: merged PRs (`gh pr list --author @me --state merged --search "merged:>=<date>"`), their files and directories, and the projects and labels of tickets they closed. Done when you can name the 3 to 5 areas they work in most.

## 3. Learn who asked

For each candidate, find who filed it or asked for it, in the ticket, its comments or the linked thread, and their role. Look up roles in whatever lists them: an org-chart skill such as `who-owns-what`, chat profile titles, the tracker's user list. A ticket that a customer asked for counts the customer's account. Note any date the asker gave ("by Friday", "before the renewal").

## 4. Score each candidate

Add the points from each row. Impact carries the most weight, so a ticket that loses customers money outranks almost anything else.

| Factor | Points |
| --- | --- |
| Impact | customer money at risk (billing, payments, lost revenue, customer data loss) 6; customer-facing outage or broken flow 4; internal system outage 3; other customer-facing work 1; internal work 0 |
| Priority | urgent 4, high 3, medium 2, low 1, none 0 |
| Deadline | due date or asker's date overdue or within 2 days 3, within 7 days 2, within 30 days 1 |
| Who asked | founder, exec, or a customer escalation 2; manager or team lead 1 |
| Expertise | inside one of the user's areas 2, next to one 1, outside 0 |
| Effort | the estimate, or your read of the ticket, fits in one day 1 |

Judge Impact from the ticket's text, labels and linked reports, not from its title alone. When a factor has no evidence, score it 0 and say so in the row.

Break ties by the older ticket first. If the user gave hours available, rank tickets whose effort fits those hours ahead of ones that don't, at equal scores.

## 5. Report

Lay it out by [pretty-print-report](../pretty-print-report/SKILL.md). Read it before you write.

```markdown
## Work on next

| # | Ticket | Title | Score | Impact | Pri | Due | Asked by | Fit | Effort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

- **1. <ticket>**: <one sentence on why it is first, naming the factor that decided it>
- **2. <ticket>**: ...
- **3. <ticket>**: ...

**Considered:** <N> tickets (<assigned> assigned to you, <unassigned> unassigned). **Next up:** <tickets ranked 4 to 6, linked>.
```

Each factor cell gives its points and the evidence in a few words, such as `6 · double charges` or `0 · no date`. Ticket is a link.

End by asking whether to assign the unassigned picks to the user.
