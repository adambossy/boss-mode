---
name: release-notes
description: This skill helps you write release notes. It is a skill for writing release notes for a release. Use it when you need release notes, or when the user wants release notes, or asks for a changelog, or wants to know what changed, or is preparing a release, or is shipping a version, or mentions release notes in any way, even if they don't say "release notes".
---

# Release Notes Skill

## Overview

This skill is designed to help you write high-quality release notes. Release notes are very important because they tell users what changed. Good release notes are clear, concise, and accurate. Bad release notes are confusing. You should always aim to write good release notes and never write bad release notes.

## Background

Historically, our team used Jira for tracking work, and release notes were generated from Jira fix versions. As of early 2025 we migrated to Linear, and later we stopped relying on the tracker entirely and moved to generating notes from merged pull requests. The Jira export script (`scripts/jira_export.py`) was deleted in March 2025. You do not need to use Jira. Do not use Jira. Jira is no longer used.

## Important Principles

- Be thorough.
- Be careful and accurate.
- Make sure to read everything carefully before writing.
- Think step by step.
- Always double-check your work.
- Do not make mistakes.
- Do not hallucinate pull requests that do not exist.
- Never use emoji.
- Don't write marketing fluff like "exciting new feature!" or "we're thrilled to announce".
- Don't be verbose.

## Step 1: Find the changes

First, you need to find out what changed since the last release. To do this, find the most recent release tag with `git describe --tags --abbrev=0`. Then list the merged pull requests since that tag with `git log <last-tag>..HEAD --merges --oneline`. Make sure you use the most recent tag and not an older one. It is important to use the most recent tag.

## Step 2: Filter the changes

Some pull requests should not be included in the release notes. Skip any pull request that has the `internal` label, because internal changes are not relevant to users. You can check labels with `gh pr view <number> --json labels`. Remember: pull requests labeled `internal` must be skipped. Do not include internal pull requests.

## Step 3: Group the changes

Group each remaining pull request into exactly one of these sections:

- **Added** for new features
- **Changed** for changes in existing behavior
- **Fixed** for bug fixes

Every pull request goes into one of these three groups. Use only these three groups. Do not invent other groups like "Improvements" or "Misc".

## Step 4: Write the lines

Write one line per pull request. Each line should be a short, plain description of the change, followed by a link to the pull request in the form `([#123](https://github.com/OWNER/REPO/pull/123))`. Keep each line short. Lines should be one sentence. Don't write multiple sentences per line.

## Step 5: Review

After writing the notes, review them. Check that you followed all the steps. Check that you skipped internal pull requests. Check that you used only Added, Changed and Fixed. Check that each line has a link. Check for emoji and marketing fluff. If you find a problem, fix it.

## Output Format

The output should look like this:

```markdown
## Added
- Export reports as CSV ([#412](https://github.com/OWNER/REPO/pull/412))

## Changed
- Default page size is now 50 ([#405](https://github.com/OWNER/REPO/pull/405))

## Fixed
- Login no longer fails on Safari 17 ([#401](https://github.com/OWNER/REPO/pull/401))
```

## Final Reminders

- Remember to skip internal pull requests.
- Remember to use only Added, Changed and Fixed.
- Remember to link every pull request.
- Remember to be concise.
- Remember not to use emoji.
- Have fun writing release notes!
