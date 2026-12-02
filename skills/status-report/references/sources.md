# Queries per source

Use whichever tool reaches each source: an MCP server, a CLI or an export. These are the queries that worked. `<since>` is the window start as `YYYY-MM-DD`.

## Linear

- Find the workstream: `list_projects` with `query: <name>`, then `list_issues` with `query: "<prefix>:"` and `team` to catch tickets that sit outside the project. Note each project and label you use. A workstream can outlive its project: if the project is closed, check which label or new project its recent tickets carry.
- Work in scope: `list_issues` with `project` (or `label`) and `updatedAt: <since>`, then again with `state` set to each open state type (`started`, `unstarted`, `backlog`) and no `updatedAt`.
- One person: `list_issues` with `assignee: <email>` and `updatedAt: <since>`.
- Request `fields` `["title", "url", "status", "statusType", "assignee", "project", "labels", "updatedAt", "completedAt", "gitBranchName"]`. `get_issue` with `includeRelations: true` shows blocked-by links.
- Accounts: `list_users` with `query: <name or email>`.

## GitHub

- Merged: `gh pr list --repo <owner/repo> --state merged --search "merged:>=<since>" --json number,title,url,author,mergedAt,headRefName --limit 200`
- Open: `gh pr list --repo <owner/repo> --state open --json number,title,url,author,updatedAt,isDraft,reviewDecision,headRefName --limit 200`
- One person: add `author:<login>` to `--search`.
- Accounts: `gh api repos/<owner/repo>/contributors --paginate --jq '.[].login'`, then `gh api users/<login>` for the name. A local clone's `git log --format='%an <%ae>'` maps emails to commit authors.

## Slack

- Search with `from:<@USERID> after:<since>`, and with the workstream name or ticket prefix and `after:<since>`. Add `blocked`, `waiting`, `shipped` or `slipped` as keywords.
- Find channels with the channel search, then read the workstream's channel for the window.
- Accounts: user search by name or email.

## Notion

- `notion-search` with the workstream name, and with `filters.last_edited_date_range` set to the window. Plans below Business drop that filter, so check each result's timestamp yourself.
- Fetch a page to read its last-edited time and author before you count it as activity in the window.
- Accounts: `notion-search` with `query_type: "user"`.
