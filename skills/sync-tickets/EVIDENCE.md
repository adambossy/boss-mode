# Evidence

- 2026-11-30: first draft. Round 1 on all 3 eval cases: 14/14 with the skill, 8/14 without. Not yet reviewed.
- 2026-12-02: round 2, same draft: 13/14 with the skill, 8/14 without. In `merged-pr-closes-ticket`, ticket 02 stayed `ready-for-agent` because Matt's local-markdown template names no in-progress status.
- 2026-12-02: step 1 now adds `in-progress` and `done` to the config when it names neither. A rerun of `merged-pr-closes-ticket` with the skill moved ticket 02 to `in-progress`. The other two cases have not been rerun since this change, and no output has been reviewed yet.
- 2026-12-02: a real run on a Linear tracker with 1,733 open tickets showed two gaps: a proposal table with one row per ticket is unreadable at that size, and 866 unstarted tickets came out stale with no rule for them. Above 30 open tickets, step 5 now lists only tickets with a proposed change, plus one row per stale group of unstarted tickets. No eval covers this yet; every fixture has fewer than 30 tickets.
- 2026-12-02: the same real run synced every open ticket in the Linear team, though only about a tenth belonged to the product the user cared about. The skill now takes a scope (labels, projects, or name patterns for either) from the request, asks for one when the team spans several projects, and records the scope on its `Last ticket sync:` line. No eval covers scoping yet.
