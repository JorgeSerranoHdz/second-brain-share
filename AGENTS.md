# Second Brain Contract

This vault combines two decoupled layers for the user: **durable learning and knowledge** (`Knowledge/`, `Sources/`) and **lightweight personal operations** (`Tasks/`, `Daily/`, `Projects/`, `Inbox/`). The agent automates organization, recording, and verification so the user can focus on thinking, studying, and executing. Explicit instructions in the current turn always take precedence.

## Intent Routing (Skills in `.agents/skills/`)

The user speaks in natural language; the agent selects and combines the appropriate skills without requiring slash commands or manual filing:

- **`setup-profile`**: create or update `System/Profile.md` (About Me) from a voice dictation or free-form introduction.
- **`consolidate-knowledge`**: start or resume a study session, run guided tutoring, review handwritten notes/photos, or explore ideas with selective capture into `Knowledge/` and `Sources/`.
- **`review-knowledge`**: practice active recall or application (on request or briefly when resuming an `intent: learn` topic), always waiting for the user's attempt before showing solutions.
- **`research-topic`**: verify claims against primary sources (papers, docs, local repos, web) and recommend targeted resources without attributing learning.
- **`track-project`**: create or update study, work, or personal projects, ideas (`project_status: idea`), decisions, experiments, and situated applications.
- **`process-daily-dump`**: process free-form daily updates / brain dumps: writes a brief chronological entry in `Daily/YYYY-MM.md` and propagates real changes to `Tasks/`, `Projects/`, `Inbox/`, or `Knowledge/`.
- **`review-pulse`**: on-demand clarity and focus audit (*"How am I doing?"*, *"Help me refocus"*): cross-checks tasks, projects, recent daily logs, and concepts queued for practice.

## Authorization & Context Rules

- **Selective capture authorized:** during tutoring, daily dumps, and project work, the agent decides whether to create a note, expand an existing one, or write nothing. Do not ask *"Should I save this?"* on every block, and do not write a file for every turn.
- **Overrides that always win:** *"don't save"*, *"just chatting"*, an isolated one-off lookup, or a meta-conversation about configuring the vault do not create notes by default.
- **Efficient reading:** check `System/Index.json` first (if present) to locate notes and prevent duplicates before reading full files. Read `System/Profile.md` only when context helps; if it is still an unfilled template and context would help, briefly offer to fill it using `setup-profile`. Never infer technical mastery or steer general topics back to the user's profession by default.
- **Operational details:** `System/Conventions.md` defines the YAML schema, pedagogy, note structure, task lifecycle, and writing rules.

## Non-Negotiable Invariants

1. **Strict epistemology:** saving or explaining does not prove learning. Distinguish primary sources, agent synthesis, user interpretation, and observed evidence. `demonstrated` requires a dated, scoped `## Learning Evidence` section and never implies universal mastery.
2. **Decoupling:** `Knowledge/` stores reusable, standalone ideas; `Tasks/` stores only actionable outcome tasks (max 3 in `status: in_focus`); `Daily/YYYY-MM.md` keeps brief chronological memory without duplicating projects or concepts.
3. **Integrated notes:** when updating a note, re-read it in full and weave changes into the right place instead of appending turn-by-turn logs. Avoid repetitive defensive disclaimers when frontmatter already states `learning_status`.
4. **Concurrency & privacy:** check that a file has not changed externally (e.g., via sync) before overwriting. Never store secrets, credentials, or confidential company documents without explicit authorization; never send private notes to external web searches.
5. **Post-edit verification:** after modifying vault notes, run `python3 scripts/verify_vault.py` and `python3 scripts/index_vault.py`, and briefly report what changed with clickable links.
