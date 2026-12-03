# Linear template for `.scratch/agents/issue-tracker.md`

Ask for the team key and, if the repo maps to one project, its name. Then write this file, with the placeholders filled in:

```markdown
# Issue tracker: Linear

Issues for this repo live in Linear, team `<TEAM>`, project `<PROJECT or "any">`. Use the Linear MCP tools for all operations. Code lives on GitHub: use `gh` for PRs.

## Conventions

- **List issues**: `list_issues` with `team: <TEAM>`, `project: <PROJECT>`, and each state that is not Done or Canceled. For a scoped run, call it once per label (`label:`) and once per project (`project:`) in the scope, and merge the results by id. For a project name pattern, find the matching projects with `list_projects` first.
- **Read an issue**: `get_issue` with the id (`<TEAM>-123`), then `list_comments`.
- **Comment on an issue**: `save_comment` with the issue id and body.
- **Change status**: `list_issue_statuses` for the team, then `save_issue` with the id and the status name.
- **Close**: `save_issue` with status `Done` (or `Canceled` for a duplicate), after posting the comment.

Linear links a PR to an issue when the branch name or PR title holds the issue id, such as `adam/eng-123-fix-login`.

## When a skill says "publish to the issue tracker"

Create a Linear issue with `save_issue` in team `<TEAM>`.

## When a skill says "fetch the relevant ticket"

Run `get_issue` with the id.
```
