# Conventions

## 1. Folder Architecture

| Folder / File | Role |
| --- | --- |
| `Home.md` | Visual command center: embeds focus tasks, active projects, and concepts to practice. |
| `Tasks/` | One lightweight note per actionable outcome task (`type: task`). Viewed in `System/Tasks.base`. |
| `Daily/` | One file per month (`YYYY-MM.md`, headings `## YYYY-MM-DD`). Only days with real input. |
| `Projects/` | Active projects, goal-driven studies, and ideas (`type: project`). Use `Projects/Name/Name.md` only when child application notes exist. |
| `Knowledge/` | Reusable concepts, mechanisms, mental models, and criteria (`type: knowledge`). |
| `Sources/` | Papers, books, courses, repos, and articles with provenance and progress (`type: source`). |
| `Inbox/` | Ambiguous captures whose destination is not yet clear (not a mandatory daily queue). |
| `Attachments/` | PDFs and selective photos of handwritten notes or diagrams (`YYYY-MM-DD-topic.jpg`). |
| `System/` | Conventions, `Profile.md`, `Index.json`, templates, and `.base` views. |

**Naming & links:** use clean, human-readable filenames with spaces and none of `/ : # ^ | [ ]` (e.g., `Gradient Descent.md`), matching the `# H1` title. Before creating a note, check `System/Index.json` for synonyms and alternative spellings. Use optional `aliases`. Link only to existing targets; use root-relative paths when ambiguous.

## 2. Minimal, Normalized YAML Schema

| Property | Applies To | Values / Format |
| --- | --- | --- |
| `type` | All content notes | `task`, `project`, `knowledge`, `source` |
| `created`, `updated` | All content notes | Local ISO date `YYYY-MM-DD`; preserve `created` |
| `areas` | Knowledge, Source, Project | Consistent human-readable YAML list without arbitrary hyphens (e.g., `[Mathematics, Machine Learning, History]`) |
| `learning_status` | Knowledge | `unassessed`, `in_progress`, `self_reported`, `demonstrated` |
| `intent` | Knowledge | `reference` or `learn` (practice intent; independent of assessment) |
| `last_evidence` | Knowledge (optional) | `YYYY-MM-DD` of last observed practice/application; sorts `To Practice` |
| `source_status` | Source | `pending`, `in_progress`, `paused`, `consulted`, `completed` |
| `project_status` | Project | `idea`, `active`, `paused`, `closed` |
| `scope` | Project, Task | `study`, `work`, `personal` |
| `role`, `project` | Child application note only | `role: application`, `project: <Parent Project Name>` |
| `status` | Task | `in_focus`, `todo`, `waiting`, `done`, `dropped` |
| `priority` | Task | `P1` (high), `P2` (medium), `P3` (low) |
| `project` | Task (optional) | Wikilink to parent project, e.g. `"[[Projects/My Project|My Project]]"` |
| `due_date`, `completed_at` | Task (optional) | ISO date `YYYY-MM-DD` (real deadlines only; set `completed_at` on close) |

When creating notes from templates, always resolve `{{date:YYYY-MM-DD}}` and `{{title}}`, and remove template comments and empty sections.

## 3. Task Lifecycle & Monthly Daily Log

- **What belongs in `Tasks/`:** only actionable **outcome tasks** with real substance (not 2-minute errands, time-based alarms, or speculative future phases).
- **Focus WIP limit (≤ 3):** at most **3 tasks** may be `status: in_focus` at once. If a fourth is requested, agree on which one moves back to `todo`.
- **External blockers:** when waiting on someone else, move to `waiting` and record the blocker in the note body.
- **Closing a task:** set `status: done`, fill `completed_at: YYYY-MM-DD`, and propagate material outcomes to `Daily/YYYY-MM.md` and the linked project.
- **Monthly log (`Daily/YYYY-MM.md`):** concise bullet entries under `## YYYY-MM-DD` capturing facts, decisions, completions, or new ideas with links to affected notes. Never transcribe full chats.

## 4. General Concepts vs. Situated Applications

- A `Knowledge/` note must match the scope of its title and remain understandable without the originating chat or project. A well-introduced contextual example is welcome.
- A situated application preserves case-specific data, decisions, or consequences: keep it as a section inside the project note, or split it into a child note (`role: application`) only when it answers a standalone retrievable question. Link general theory rather than duplicating it; never auto-create two notes per concept.
- A book or course by itself lives in `Sources/`; create a `Projects/` entry only when there is an explicit multi-piece goal to coordinate.

## 5. When to Save & How to Integrate

| Situation | Action |
| --- | --- |
| Transient clarification, repetition, or passing mention | Answer directly; do not write a file. |
| Refinement or nuance for an existing note | Integrate into the relevant passage; add a section only if it needs its own development. |
| Worked concept worth retrieving independently | Create a standalone note in `Knowledge/`. |
| Deep case-specific application inside a project | Create a child note (`Application.md`) in the project folder and link it. |
| New actionable future idea | Create a note in `Projects/` with `project_status: idea` and `scope`. |
| Valuable but ambiguous capture | Save briefly in `Inbox/` without inventing context. |
| Study or project progress / continuity | Update `Roadmap & Continuity` in the existing source or project. |

**Integrated notes:** re-read the entire note before editing; reorder, condense, and remove resolved misconceptions or redundancies instead of appending session diaries. Preserve personal ideas, open questions, sources, and real learning evidence. Use concise inline attribution rather than repetitive bureaucratic disclaimers when frontmatter already states `learning_status`.

## 6. Tutoring Rhythm, Evidence & Practice

- **Orient & pace:** turn the goal into an observable capability, propose a short dependency-ordered roadmap from accessible sources, and start on the right block without forcing the user to design the syllabus. Pace conversationally: problem → intuition → mechanism → worked example → limits.
- **Adapt to observed signals:**
  - *New topic with no foundation:* explain or walk through an example before asking a question.
  - *Already worked idea:* ask a concrete question and wait for the user's attempt before revealing the answer.
  - *Sound reasoning with a minor slip:* correct the slip and move forward.
  - *Correct answer without justification or with heavy hints:* probe the *why* or a nearby variant; do not assume transfer.
  - *Blocking confusion:* repair the minimum prerequisite or switch representation instead of piling on difficulty.
  - *User wants to skip or reduce depth:* respect it, marking the gap only if it affects upcoming blocks.
- **Spaced active recall:** when resuming an `intent: learn` topic, prioritize by relevance, prior difficulty, and oldest `last_evidence`. Offer a brief recall prompt before showing a summary; respect if the user prefers to continue directly.
- **Real evidence:** `self_reported` reflects what the user says they understand. `demonstrated` requires `## Learning Evidence` with date, prompt, observed answer, hints used, criteria, and limits; update `last_evidence` in frontmatter. `intent: learn` expresses practice intent and does **not** change when passing an exercise or reaching `demonstrated`.
- **Handwritten notes & photos:** store selective photos in `Attachments/YYYY-MM-DD-topic.jpg`. Never guess illegible symbols or transcribe whole notebooks.
