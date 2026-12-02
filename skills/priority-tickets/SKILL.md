---
name: priority-tickets
description: List the highest-priority open tickets in a scope the user names (labels, projects, teams, people), grouped by urgency and progress, with a link on each. Use when asked for the highest-priority, urgent or most important outstanding tickets, or for a priority check on a label, project or team.
argument-hint: "<scope, e.g. label Foo and any project named Foo*> [min priority, default High]"
metadata:
  maturity: draft
---

# Priority tickets

Scope for this run: $ARGUMENTS

A run is done when the user has, in chat, every open ticket in scope at or above the priority floor, each with a link, status and assignee.

The tracker is read-only for this skill: list and read, never change a ticket.

## 1. Settle the scope

Read the scope from the arguments, or from the request if there are none. A scope is any mix of:

- **Labels**: tickets carrying any of them.
- **Projects**: exact names, or a pattern such as "any project named Foo". Resolve a pattern by searching projects by name, archived ones included, and checking each name against the pattern yourself. Keep finished projects: they can still hold open tickets.
- **Teams** and **people**: narrow the set to them.
- **Priority floor**: default High, so Urgent and High.

Ask once if the request names no scope at all.

Done when you can list the label, project, team and person filters, and the priority floor.

## 2. Collect the tickets

Query once per label and once per resolved project, at each priority at or above the floor. Labels and projects overlap but neither covers the other: a ticket in a matching project often lacks the label. Follow every page until the tool reports no more.

Merge by ticket id, then keep only open tickets: drop any whose status type is completed, canceled or duplicate. Apply the team and person filters last.

Done when every query has run to its last page and the merged list holds only open tickets.

## 3. Report

Group the tickets, highest priority first. Within each priority level, use these groups in order, by status type since status names differ between teams, and leave out any that is empty:

1. Started (in progress, in review).
2. Unstarted with an assignee, grouped by assignee in alphabetical order.
3. Unstarted with no assignee.
4. Backlog or triage.

Within a group, list the most recently updated first. Each ticket is one line: linked id, title, status, assignee, and `due <date>` when one is set. Bold the lines assigned to the requester. End by calling out each due date in the next 60 days.

Open with one line giving the ticket count at each priority level and the scope searched.
