# Second Brain — Tool-Agnostic Obsidian + AI Agent System

A **minimalist, automated, tool-agnostic Second Brain** combining two decoupled layers inside a single Obsidian vault (100% native, **zero community plugins required**):

1. **Durable Learning & Knowledge (`Knowledge/`, `Sources/`):** dependency-ordered AI tutoring, selective capture of standalone concepts, and active recall practice backed by real dated evidence (never mistaking an AI-written note for actual mastery).
2. **Lightweight Personal Operations (`Tasks/`, `Daily/`, `Projects/`, `Inbox/`):** interactive task tables with priorities and deadlines powered by Obsidian Bases, monthly chronological logs, project tracking, and an ideas incubator — all updated from a single voice or text daily dump.

Works with any AI agent that reads `AGENTS.md` and `.agents/skills/` (Antigravity, Claude Code, Codex CLI, Cursor, etc.).

---

## How It Works

```text
You speak or type naturally to your AI agent (voice or text)
                          │
                          ▼
   The agent reads AGENTS.md + System/Index.json
   and automatically applies the right skill(s)
                          │
     ┌────────────────────┼────────────────┬───────────────┐
     ▼                    ▼                ▼               ▼
  Tasks/              Projects/        Knowledge/       Daily/
  (Bases table        (Active &        (Concepts &      (Monthly
   + deadlines)        Ideas)           evidence)        summary)
                          │
                          ▼
     View & edit inline with 1 click in Obsidian (Home.md)
```

---

## 3-Step Setup (2 Minutes)

### 1. Clone or download this template
```bash
git clone https://github.com/JorgeSerranoHdz/second-brain-share.git My-Second-Brain
cd My-Second-Brain
```
*(If you want a fresh private vault, remove the `.git` folder after cloning, or connect it to your own private repo / Obsidian Sync.)*

### 2. Open it in Obsidian
1. Open **Obsidian** (**v1.12+** recommended, with the core **Bases** plugin enabled).
2. Choose **Open folder as vault** and select `My-Second-Brain`.
3. Open **`Home.md`** and bookmark or pin it as your first tab.
   - No third-party plugins needed: all 5 database views (`Tasks`, `Projects`, `To Practice`, `Knowledge`, `Sources`) run on native **Obsidian Bases**.

### 3. Open it with your AI agent and fill out your `About Me` by voice
Open `My-Second-Brain` in your preferred AI agent (CLI or IDE) and populate **`System/Profile.md`** in 2–3 minutes using voice dictation (see below).

---

## First Step: Fill Out Your Profile (`About Me`) by Voice

Before studying or tracking projects, give the agent context about who you are so it calibrates depth, examples, and recommendations.

**Fastest workflow (2–3 minutes):** turn on **voice dictation / microphone** in your AI agent and talk freely about these points:

1. **What you currently do:** your role or field of study, typical projects, and day-to-day problems you solve (keep company secrets out).
2. **Background & experience:** education, career path, and domains where you already have hands-on experience.
3. **What you know vs. what you want to learn:** skills you are comfortable with and topics you want to learn from scratch or strengthen.
4. **Direction & goals:** where you want to grow professionally or personally over the next few months.
5. **How you like to learn & work:** preferred rigor, theory-first vs. example-first, concise vs. detailed explanations, and how much structure helps without creating overhead.
6. **Tools & physical workflow:** whether you use notebooks/iPad for derivations or diagrams, whether you like dictating end-of-day dumps, etc.
7. **Interests outside work:** hobbies, books, science, history, sports, music, or any curiosity you also want to explore here.

### Ready-to-Use Prompt
Enable voice input in your agent and say (or paste right before your transcript):

> **"Let's set up my Second Brain profile (`System/Profile.md`). I'm going to talk freely about myself — organize it clearly and honestly without assuming mastery in topics I didn't claim. Here goes: [your voice dictation]."**

The [`setup-profile`](.agents/skills/setup-profile/SKILL.md) skill will structure `System/Profile.md` cleanly and ask at most 2–3 brief follow-up questions if anything important is missing.

---

## What's Inside

### Vault Layout
| Path | Purpose |
| --- | --- |
| `Home.md` | Visual command center embedding In Focus tasks (max 3), Active Projects, and To Practice concepts. |
| `Tasks/` + `System/Tasks.base` | One lightweight note per outcome task (`P1`/`P2`/`P3`, status, linked project, deadline with visual timeline badge). |
| `Daily/` | Lightweight monthly log (`YYYY-MM.md`). Only records days with actual input. |
| `Projects/` + `System/Projects.base` | Active projects, goal-driven studies, and ideas (separate `Active` / `Ideas` tabs). |
| `Knowledge/` + `System/Knowledge.base` | Standalone, reusable concepts with `intent` (`reference`/`learn`) and `last_evidence`. |
| `Sources/` + `System/Sources.base` | Papers, books, courses, articles, and repos with provenance and real progress. |
| `Inbox/` | Ambiguous quick captures that do not yet have a clear home. |
| `Attachments/` | PDFs and selective photos of handwritten notes or diagrams. |
| `System/` | `Conventions.md`, `Profile.md`, `Index.json`, templates, and `.base` views. |
| `.agents/skills/` | 7 standard, interoperable skills automatically orchestrated by the agent. |
| `scripts/` | Structural verifier (`verify_vault.py`), idempotent indexer (`index_vault.py`), and unit tests (Python stdlib, zero dependencies). |

### The 7 Agent Skills (Automatic Intent Routing)
You never need to invoke skill names manually — just speak naturally:
- **`setup-profile`**: builds or updates `System/Profile.md` from a free-form voice or text dump.
- **`process-daily-dump`**: turns an end-of-day dump into `Daily/YYYY-MM.md` entries, `Tasks/` updates, `Projects/` deltas, and ideas.
- **`consolidate-knowledge`**: leads dependency-ordered tutoring sessions and selectively saves reusable notes in `Knowledge/` and `Sources/`.
- **`review-knowledge`**: runs active recall and application practice — waits for your attempt first, then logs dated evidence.
- **`research-topic`**: cross-checks questions against primary sources and recommends readings without polluting your vault.
- **`track-project`**: maintains work, study, or personal projects, decisions, experiments, ideas, and situated applications.
- **`review-pulse`**: on-demand clarity & focus audit (*"How am I doing?"*, *"Help me refocus"*).

---

## Local Verification (Zero Dependencies)

Standard-library Python scripts (no `pip` or virtualenv required):

```bash
python3 scripts/verify_vault.py     # Checks wikilinks, anchors, frontmatter, areas, and WIP limits
python3 scripts/index_vault.py      # Generates System/Index.json idempotently
python3 -m unittest discover -s scripts -p 'test_*.py' -v
```

See **[USER-GUIDE.md](USER-GUIDE.md)** for everyday examples, task lifecycle rules, learning states, and privacy guidelines.
