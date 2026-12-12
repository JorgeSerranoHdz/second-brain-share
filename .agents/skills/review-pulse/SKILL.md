---
name: review-pulse
description: "On-demand clarity and focus audit: cross-checks Tasks/, Projects/, recent Daily/ logs, and To Practice concepts to surface blockers, priorities, and overdue recall."
---

# review-pulse

Use this skill when the user asks for an overall check-in (*"How am I doing?"*, *"Help me refocus"*, *"What's on my plate?"*, *"Run a vault check"*). Always **on demand**, never a mandatory routine.

## Inspection

1. Read `System/Index.json` (and run `python3 scripts/verify_vault.py` if inconsistencies are suspected).
2. Review:
   - All active tasks in `Tasks/` (`in_focus`, `todo`, `waiting`).
   - All projects in `Projects/` (`active`, `paused`, `idea`).
   - Recent entries in the latest `Daily/YYYY-MM.md`.
   - `Knowledge/` notes with `intent: learn` sorted by oldest (or missing) `last_evidence`.
   - Any pending captures in `Inbox/`.

## Single-Screen Diagnosis

Return a concise, actionable briefing (skip empty sections):

1. **Focus & Deadlines:** `in_focus` tasks (flag if > 3), overdue or upcoming deadlines within 7 days, and `waiting` items stalled for > 7 days.
2. **Project & Source Health:** `active` projects with no update in > 14 days, `pending` sources that already have worked notes, and any verifier warnings.
3. **To Practice (top 2–3):** `intent: learn` concepts most overdue by `last_evidence` or carrying open questions relevant to current work.
4. **Inbox & Connectable Ideas:** unresolved captures in `Inbox/` or `idea` projects that relate to active fronts.
5. **Suggested Decisions (max 3):** concrete proposals to simplify or unblock (e.g., demote a focus task, pause/close a stale project, or kick off a short recall check).

Do not modify notes or close tasks automatically during the audit; apply changes only after the user confirms.
