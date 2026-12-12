---
name: track-project
description: Manage work, study, or personal projects, ideas, decisions, experiments, and situated applications without duplicating general concepts.
---

# track-project

Use this skill to create or evolve projects, log actionable future ideas (`project_status: idea`), or manage situated application notes. Follow `AGENTS.md` and `System/Conventions.md` (§2, §4, §5).

## Before Writing

1. Check `System/Index.json` by name, problem, and synonyms to avoid duplicate projects.
2. A standalone book or course lives in `Sources/`; create a project only when coordinating an explicit goal or multiple pieces.

## What to Keep by Scope

- **Study (`scope: study`):** goal, target depth, local preferences, concise proposed block sequence, last point worked, open question, next step, and optional future recall prompt without its solution (under `## Roadmap & Continuity`). Never create empty placeholder files for a syllabus.
- **Work or personal (`scope: work | personal`):** clearly separate idea, decision taken, rejected alternatives, hypothesis, experiment, expected outcome, observed outcome, and interpretation. Date material changes. Anonymize sensitive company data.
- **New idea (`project_status: idea`):** concise note in `Projects/<Human Title>.md` capturing the problem, motivation, and open questions without inventing premature commitments or tasks.

## Section vs. Child Application Note

- Brief contextual detail → keep as a section inside the project note.
- Application with its own data, mechanism, or consequences worth standalone retrieval → folder `Projects/<Name>/` with entry `Name.md` and child note from `System/Templates/Application.md` (`role: application`, `project: <Name>`).
- Reusable general concepts → delegate to `consolidate-knowledge` in `Knowledge/` and link both without copying full theory.

## Closing

Integrate edits cleanly, check concurrency, preserve `created`, update `updated`, run `python3 scripts/verify_vault.py` and `python3 scripts/index_vault.py`, and report changes briefly with links.
