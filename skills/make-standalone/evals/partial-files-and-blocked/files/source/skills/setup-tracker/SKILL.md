---
name: setup-tracker
description: Configure which issue tracker the agent uses. Use when asked to set up the tracker.
---

# Set up the tracker

1. Ask which tracker the project uses: GitHub, GitLab or Linear.
2. Write `docs/agents/tracker.md` in the user's project.
3. For GitHub or GitLab, copy the matching `tracker-*.md` template from Kite's `kite-setup` skill into that file. For Linear, write the file by hand.
4. Check the file by `/orbit:style-check`.
