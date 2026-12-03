---
name: write-skill
description: Write a new agent skill or tighten an existing one, prove it on examples the user reviews, and record how far it has been tested. Use when asked to write, create, improve, slim down or refine a skill or slash command.
metadata:
  maturity: draft
---

# Write a skill

A skill exists to make an agent take the same steps every run. Each line costs context on every use, so each line has to change what the model does compared with running without it.

## 1. Pin down the job

Take what the conversation already says, then ask only for what is missing:

- What the skill does, and the one outcome that means a run is done.
- Each distinct situation that should trigger it, as one phrase per situation.
- Who invokes it. If only the user types it, set `disable-model-invocation: true`: it then costs no context, and the description becomes a one-line summary for humans.
- Where it lives: Boss Mode's `skills/`, or the current repo's skill folder (`.agents/skills/` or `.claude/skills/`).

For an existing skill, read all of it and its `EVIDENCE.md` before changing anything.

## 2. Write it lean

Put each fact on the lowest level that still reaches the agent before it needs it:

| Level | Holds |
| --- | --- |
| description | what the skill is, plus one trigger per situation; loaded every session |
| `SKILL.md` | what every run needs, as steps that each end on a checkable done-condition |
| `references/` | what only some runs need, behind a line that says when to read it |
| `scripts/` | anything deterministic the agent would otherwise rewrite each run |

For each change, stop at the first rung that handles it:

1. Fix it below the skill: a script, a clearer error message, a check.
2. Leave it out if a fresh session already does it right without the line.
3. Edit the line that already covers the idea; each meaning lives in one place.
4. Write a rule, with at most one clause of why. The story behind it goes in the commit message.

Then reread sentence by sentence and cut:

- **No-op**: the model already does this by default. Delete the whole sentence.
- **Duplication**: one meaning stated twice. Keep the better one.
- **Sediment**: a layer that no longer bears on what the skill does.
- **Negation**: a "don't" that names the unwanted behavior. State the target behavior; keep a prohibition only as a hard safety guardrail.
- **Spelled-out clusters**: "fast, deterministic, low-overhead" becomes one word the model already knows, such as *tight*.

## 3. Prove it on examples

Run Anthropic's `skill-creator` skill for the mechanics: 2 to 3 realistic prompts saved as case folders under `evals/`, each run with and without the skill, then its review viewer so the user reads every output and leaves feedback. Its writing guide is replaced by section 2.

The outputs are what the skill produces. When it writes or changes files, grade those files rather than the agent's closing reply, and collect them with the scripts beside this skill:

1. Commit the case folders, so HEAD of the branch holding the skill under eval has the starting files.
2. After each run, `python3 scripts/changes.py <case dir> <run dir> <iteration>/<case>/<configuration>/outputs` saves every file the run added or changed, compared with the case's `files/` at that HEAD.
3. Open the viewer with `python3 scripts/review.py <skill-creator dir> <workspace> <generate_review.py args>` in place of skill-creator's `generate_review.py`. It shows each file as its own output, and a Compare tab lays out each case as what the run started from, the result with the skill, and the result without it.

Revise from the feedback, fixing the cause in a way that holds beyond these examples. Repeat until the user approves every output or a round changes nothing.

When the user approves an output, update that case's `case.yaml` to describe it and turn each checkable point of their feedback into a grader, so the case records what good looks like. Keep one case per distinct situation.

## 4. Record maturity

Set `metadata.maturity` and append a dated line to `EVIDENCE.md` saying what ran and what the user approved:

| Maturity | Earned when |
| --- | --- |
| `draft` | written or changed, and not yet re-run on its eval cases |
| `tested` | every eval case run and approved by the user since the last behavior change |
| `proven` | tested, and used for real at least 5 times across 2 or more repos with no correction |

A behavior-changing edit sets maturity back to `draft`. End by telling the user the maturity and what would raise it.
