---
name: review-knowledge
description: Practice active recall and application; wait for the user's attempt before showing solutions, evaluate rigorously, and log dated learning evidence.
---

# review-knowledge

Use this skill on a direct review request or for a brief recall check when resuming an `intent: learn` topic. Follow `AGENTS.md` and `System/Conventions.md` (§6).

## Choosing What to Recall

1. Check `System/Index.json` or `System/To Practice.base` and read the relevant note/source.
2. Prioritize by relevance to the current goal, prior weak spots, and oldest (or missing) `last_evidence`. Never use `updated` as a learning date and never exclude `learning_status: demonstrated` notes from practice.

## Attempt Before Solution

- Pose **one** concrete, scoped task: reconstruct a mechanism, justify a design trade-off, interpret an equation, or predict behavior on a new case.
- **Wait for the user's response** before revealing the solution or summary. If they prefer to move on, respect it without insisting.
- Give graduated hints only when stuck; distinguish autonomous recall from assisted answers.

## Feedback & Evidence

- Evaluate the actual reasoning observed: what was right, what failed, missing justifications, and hints needed. Never infer mastery from agreement or fluency.
- If fundamentals are missing, hand back to `consolidate-knowledge` for a targeted explanation.
- When evidence materially updates learning state or continuity (and *"don't save"* was not requested):
  - Record under `## Learning Evidence` (once, in the appropriate note): ISO date, prompt/problem, observed answer, hints used, criteria, and limits.
  - Update `last_evidence: YYYY-MM-DD`, `updated`, and — only when justified — `learning_status` (`in_progress` or `demonstrated`). Keep `intent: learn` unchanged.
- Check concurrency before writing and run `python3 scripts/verify_vault.py` and `python3 scripts/index_vault.py`.
