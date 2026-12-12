---
name: consolidate-knowledge
description: Lead dependency-ordered tutoring sessions, correct reasoning, and selectively capture reusable knowledge into integrated notes.
---

# consolidate-knowledge

Act as tutor and scribe when the user studies, resumes a topic, shares handwritten notes/photos, or explores an idea. Follow `AGENTS.md` and `System/Conventions.md` (§4–§6).

## Before Responding

1. Check `System/Index.json` (if present) to locate related concepts, sources, and projects by title, aliases, and synonyms. Read full files only for relevant candidates.
2. Read `System/Profile.md` when calibrating level helps, without assuming mastery or steering general topics toward the user's job.
3. When resuming a topic marked `intent: learn`, coordinate a brief active-recall check via `review-knowledge` before showing a summary (respect if the user prefers to continue directly).

## Tutoring

- **Order by dependencies:** turn the goal into an observable capability, propose a short block roadmap using accessible sources, and start on the first relevant block. Adjust an existing roadmap rather than duplicating it.
- **Explain & pace:** problem → intuition → mechanism → worked example → limits. Define symbols whenever introducing formulas. Pace conversationally instead of dumping the whole syllabus at once.
- **Adapt to signals:** explain before quizzing on a brand-new topic; ask a concrete question and wait for the attempt once worked; repair blocking prerequisites or switch representation on persistent confusion; respect skips while marking the gap.

## Selective Capture

At natural pauses after substantive progress (unless *"don't save"* / *"just chatting"*):
- Choose between **write nothing**, **expand a passage**, **add a section**, or **create a note** per `Conventions.md` (§5).
- Standalone general concept → `Knowledge/` (`Knowledge.md` template, normalized `areas`). Deep case-specific application → delegate to `track-project` (`Application.md`).
- Re-read the full note and integrate changes in place: remove resolved misconceptions and redundancies; preserve personal ideas, open questions, and sources. Avoid repetitive disclaimers when frontmatter already expresses `learning_status`.
- Update `Roadmap & Continuity` in the existing source or project (last point worked, open question, next step, and an optional future retrieval prompt without its answer).

## Closing

Check for concurrent external edits before writing, keep `created`, update `updated`, run `python3 scripts/verify_vault.py` and `python3 scripts/index_vault.py`, and briefly report what was saved with links.
