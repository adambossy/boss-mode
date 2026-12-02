# Evidence

- 2026-12-02: first draft, written after a status report came back as dense prose with many inline links per bullet. Not yet run on its eval cases.
- 2026-12-02: round 1 on all 3 eval cases. With the skill, 13 of 14 graders passed. Without it, 9 of 14: the baselines used bullets with several links each, and copied raw commit titles. Both configurations failed the single-answer case's length grader (one to four sentences), which this skill does not govern. The user has not reviewed the outputs yet.
- 2026-12-02: round 2 after the user found the round-1 text outside tables dense: content now sorts into items (tables), fields (own line), notes and summary (one-sentence bullets). A clean-prose grader was added to two cases. With the skill, 14 of 16 graders passed: dense-status-prose kept a two-sentence intro and a two-sentence cell, and the single answer still ran past four sentences. Without it, 9 of 16. The user has not reviewed round 2 yet.
