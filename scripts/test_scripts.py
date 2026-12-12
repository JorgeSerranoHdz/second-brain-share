#!/usr/bin/env python3
"""Unit tests for verify_vault.py and index_vault.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from index_vault import write_index_if_changed
from verify_vault import parse_frontmatter, verify


class VaultScriptsTest(unittest.TestCase):
    def make_vault(self, tmp: Path) -> None:
        for folder in ("Tasks", "Projects", "Knowledge", "Sources", "Daily", "Inbox", "System"):
            (tmp / folder).mkdir(parents=True, exist_ok=True)

    def test_mixed_quote_date_comparison(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "Knowledge" / "Topic.md").write_text(
                '---\ntype: knowledge\nareas:\n  - Machine Learning\ncreated: 2026-11-02\nupdated: "2026-12-02"\nlearning_status: unassessed\nintent: reference\n---\n\n# Topic\n',
                encoding="utf-8",
            )
            errors, warnings, _ = verify(root)
            self.assertEqual(errors, [])
            self.assertEqual(warnings, [])

    def test_inverted_dates_detected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "Knowledge" / "Topic.md").write_text(
                '---\ntype: knowledge\nareas: [ML]\ncreated: "2026-12-10"\nupdated: 2026-12-01\nlearning_status: unassessed\nintent: reference\n---\n\n# Topic\n',
                encoding="utf-8",
            )
            errors, _, _ = verify(root)
            self.assertTrue(any("earlier than created" in e for e in errors))

    def test_broken_anchor_and_escaped_table_link(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "Knowledge" / "Target.md").write_text(
                "---\ntype: knowledge\nareas: [ML]\ncreated: 2026-12-01\nupdated: 2026-12-01\nlearning_status: unassessed\nintent: reference\n---\n\n# Target\n\n## Real Section\nBody.\n",
                encoding="utf-8",
            )
            (root / "Knowledge" / "Origin.md").write_text(
                "---\ntype: knowledge\nareas: [ML]\ncreated: 2026-12-01\nupdated: 2026-12-01\nlearning_status: unassessed\nintent: reference\n---\n\n# Origin\n\n[[Target#Real Section]] and [[Target\\|Table Alias]] and [[Target#Missing]].\n",
                encoding="utf-8",
            )
            errors, _, _ = verify(root)
            self.assertEqual(len(errors), 1)
            self.assertIn("broken anchor: Target#Missing", errors[0])

    def test_wip_limit_and_area_inconsistency_warnings(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            for i in range(4):
                (root / "Tasks" / f"Task {i}.md").write_text(
                    f"---\ntype: task\nstatus: in_focus\npriority: P1\nscope: work\ncreated: 2026-12-12\nupdated: 2026-12-12\n---\n\n# Task {i}\n",
                    encoding="utf-8",
                )
            (root / "Knowledge" / "A.md").write_text(
                "---\ntype: knowledge\nareas: [Machine-Learning]\ncreated: 2026-12-12\nupdated: 2026-12-12\nlearning_status: unassessed\nintent: reference\n---\n\n# A\n",
                encoding="utf-8",
            )
            (root / "Knowledge" / "B.md").write_text(
                "---\ntype: knowledge\nareas: [Machine Learning]\ncreated: 2026-12-12\nupdated: 2026-12-12\nlearning_status: unassessed\nintent: reference\n---\n\n# B\n",
                encoding="utf-8",
            )
            errors, warnings, _ = verify(root)
            self.assertEqual(errors, [])
            self.assertTrue(any("WIP limit exceeded" in w for w in warnings))
            self.assertTrue(any("Inconsistent area variants" in w for w in warnings))

    def test_demonstrated_requires_evidence_and_application_requires_project(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "Knowledge" / "Concept.md").write_text(
                "---\ntype: knowledge\nareas: [ML]\ncreated: 2026-12-12\nupdated: 2026-12-12\nlearning_status: demonstrated\nintent: learn\n---\n\n# Concept\n",
                encoding="utf-8",
            )
            (root / "Projects" / "Child.md").write_text(
                "---\ntype: project\nrole: application\nproject: Ghost\nscope: study\nareas: [ML]\ncreated: 2026-12-12\nupdated: 2026-12-12\nproject_status: active\n---\n\n# Child\n",
                encoding="utf-8",
            )
            errors, _, _ = verify(root)
            self.assertTrue(any("Learning Evidence" in e for e in errors))
            self.assertTrue(any("referenced project does not exist" in e for e in errors))

    def test_indexer_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "Knowledge" / "Concept.md").write_text(
                "---\ntype: knowledge\nareas: [ML]\ncreated: 2026-12-12\nupdated: 2026-12-12\nlearning_status: unassessed\nintent: reference\n---\n\n# Concept\n\nShort summary of the concept.\n",
                encoding="utf-8",
            )
            changed_first, count_first = write_index_if_changed(root)
            changed_second, count_second = write_index_if_changed(root)
            self.assertTrue(changed_first)
            self.assertFalse(changed_second)
            self.assertEqual(count_first, 1)
            self.assertEqual(count_second, 1)

    def test_multiline_list_frontmatter(self) -> None:
        fm, dups = parse_frontmatter(
            "---\ntype: knowledge\nareas:\n  - One\n  - Two\naliases:\n  - Alias A\n---\n"
        )
        self.assertEqual(dups, [])
        assert fm is not None
        self.assertEqual(fm["areas"], ["One", "Two"])
        self.assertEqual(fm["aliases"], ["Alias A"])


if __name__ == "__main__":
    unittest.main()
