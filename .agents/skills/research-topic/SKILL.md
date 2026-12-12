---
name: research-topic
description: Cross-check questions against primary sources (papers, docs, local repos, web) and recommend level-appropriate resources without attributing learning.
---

# research-topic

Use this skill to verify claims with primary sources or select readings, independently or in support of a tutoring session. Follow `AGENTS.md` and `System/Conventions.md`.

## Procedure

1. Check `System/Index.json` to inspect existing sources and notes before searching externally. Never send private notes or confidential data to external searches.
2. Use available local material first (PDFs in `Attachments/`, local repos, user links) and verify against accessible primary sources.
3. Return only what clarifies the mental model or changes a decision: separate essential prerequisites from optional deep dives, include exact locators (section, page, or `file:line`), and state any partial access honestly.
4. Distinguish source claims, inferences, open disagreements, and observed empirical results.

## Capture

- Standalone research or resource lookups **do not create notes by default**.
- Inside a tutoring session, pass verified findings back to `consolidate-knowledge`.
- Create a `Sources/` entry (`Source.md` template) only for sources actually used or slated for study; distinguish what the agent read from what the user studied (keep `source_status` honest).
- Save a broader reference synthesis only when explicitly requested (`learning_status: unassessed`, `intent: reference`).
- If any file is written, check concurrency and run `python3 scripts/verify_vault.py` and `python3 scripts/index_vault.py`.
