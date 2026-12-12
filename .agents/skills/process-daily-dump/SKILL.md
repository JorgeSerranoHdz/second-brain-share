---
name: process-daily-dump
description: "Process free-form daily updates or brain dumps: logs a concise summary in Daily/YYYY-MM.md and propagates real changes to Tasks/, Projects/, Inbox/, or Knowledge/."
---

# process-daily-dump

Use this skill when the user shares a free-form update of events, progress, blockers, upcoming tasks, ideas, or reflections. Follow `AGENTS.md` and `System/Conventions.md` (§2, §3).

## Step 1: Classify Without Inventing

Check `System/Index.json` to match existing projects and tasks. Classify each item in the input:
- **Project event / progress / decision** → update the existing project (or create via `track-project`).
- **New actionable outcome or status change** → create or update a note in `Tasks/` (`Task.md` template).
- **New actionable idea** → note in `Projects/` with `project_status: idea` via `track-project`.
- **Worked concept / study question** → hand off to `consolidate-knowledge` only if it has reusable substance.
- **Ambiguous capture that cannot be resolved safely** → save briefly in `Inbox/`.
- **Trivial time-specific errand** → note briefly that it belongs in a reminders/calendar app and do not create a file in `Tasks/`.

## Step 2: Strict Rules for `Tasks/`

- Actionable human filename (`Tasks/Prepare API load tests.md`), matching `# H1`.
- Populate `type: task`, `status` (`todo` by default; `in_focus` only if explicitly requested or swapping out another), `priority` (`P1`/`P2`/`P3`), `scope`, `project` (wikilink when applicable), `due_date` (only real deadlines), `created`, and `updated`.
- **WIP limit ≤ 3:** before setting `status: in_focus`, count existing `in_focus` tasks. If 3 already exist, leave the new one in `todo` (or ask which task should step down).
- **Closing:** when the user reports completing a task, set `status: done`, set `completed_at: YYYY-MM-DD`, and update the parent project if the outcome changes its state.
- **Blockers:** when waiting on someone else, set `status: waiting` and record who/what blocks it in the body.

## Step 3: Chronological Entry in `Daily/YYYY-MM.md`

- Open or create `Daily/YYYY-MM.md` for the given date's month (or local today if unspecified).
- Under `## YYYY-MM-DD`, add 2–6 concise bullets capturing facts, decisions, completions, or ideas with links to created/updated notes. If the date heading already exists, merge without duplicating.

## Closing

Check concurrency before writing, run `python3 scripts/verify_vault.py` and `python3 scripts/index_vault.py`, and return a compact list of what changed (with links) plus any ambiguous item or WIP decision needing user input.
