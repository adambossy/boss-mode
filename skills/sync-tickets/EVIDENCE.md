# Evidence

- 2026-11-30: first draft. Round 1 on all 3 eval cases: 14/14 with the skill, 8/14 without. Not yet reviewed.
- 2026-12-02: round 2, same draft: 13/14 with the skill, 8/14 without. In `merged-pr-closes-ticket`, ticket 02 stayed `ready-for-agent` because Matt's local-markdown template names no in-progress status.
- 2026-12-02: step 1 now adds `in-progress` and `done` to the config when it names neither. A rerun of `merged-pr-closes-ticket` with the skill moved ticket 02 to `in-progress`. The other two cases have not been rerun since this change, and no output has been reviewed yet.
