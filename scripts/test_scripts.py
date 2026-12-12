#!/usr/bin/env python3
"""Unit tests for verificar_vault.py and indexar_vault.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from indexar_vault import write_index_if_changed
from verificar_vault import parse_frontmatter, verify


class VaultScriptsTest(unittest.TestCase):
    def make_vault(self, tmp: Path) -> None:
        for folder in ("Tareas", "Proyectos", "Conocimiento", "Fuentes", "Diario", "Inbox", "Sistema"):
            (tmp / folder).mkdir(parents=True, exist_ok=True)

    def test_mixed_quote_date_comparison(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "Conocimiento" / "Tema.md").write_text(
                '---\ntipo: conocimiento\nareas:\n  - Machine Learning\ncreated: 2026-11-02\nupdated: "2026-12-02"\nestado_aprendizaje: sin_evaluar\nuso: consulta\n---\n\n# Tema\n',
                encoding="utf-8",
            )
            errors, warnings, _ = verify(root)
            self.assertEqual(errors, [])
            self.assertEqual(warnings, [])

    def test_inverted_dates_detected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "Conocimiento" / "Tema.md").write_text(
                '---\ntipo: conocimiento\nareas: [ML]\ncreated: "2026-12-10"\nupdated: 2026-12-01\nestado_aprendizaje: sin_evaluar\nuso: consulta\n---\n\n# Tema\n',
                encoding="utf-8",
            )
            errors, _, _ = verify(root)
            self.assertTrue(any("anterior a created" in e for e in errors))

    def test_broken_anchor_and_valid_anchor(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "Conocimiento" / "Destino.md").write_text(
                "---\ntipo: conocimiento\nareas: [ML]\ncreated: 2026-12-01\nupdated: 2026-12-01\nestado_aprendizaje: sin_evaluar\nuso: consulta\n---\n\n# Destino\n\n## Sección real\nTexto.\n",
                encoding="utf-8",
            )
            (root / "Conocimiento" / "Origen.md").write_text(
                "---\ntipo: conocimiento\nareas: [ML]\ncreated: 2026-12-01\nupdated: 2026-12-01\nestado_aprendizaje: sin_evaluar\nuso: consulta\n---\n\n# Origen\n\n[[Destino#Sección real]] y [[Destino\\|Alias en tabla]] y [[Destino#No existe]].\n",
                encoding="utf-8",
            )
            errors, _, _ = verify(root)
            self.assertEqual(len(errors), 1)
            self.assertIn("ancla rota: Destino#No existe", errors[0])

    def test_wip_limit_and_area_inconsistency_warnings(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            for i in range(4):
                (root / "Tareas" / f"Tarea {i}.md").write_text(
                    f"---\ntipo: tarea\nestado: en_foco\nprioridad: P1\nambito: trabajo\ncreated: 2026-12-12\nupdated: 2026-12-12\n---\n\n# Tarea {i}\n",
                    encoding="utf-8",
                )
            (root / "Conocimiento" / "A.md").write_text(
                "---\ntipo: conocimiento\nareas: [Machine-Learning]\ncreated: 2026-12-12\nupdated: 2026-12-12\nestado_aprendizaje: sin_evaluar\nuso: consulta\n---\n\n# A\n",
                encoding="utf-8",
            )
            (root / "Conocimiento" / "B.md").write_text(
                "---\ntipo: conocimiento\nareas: [Machine Learning]\ncreated: 2026-12-12\nupdated: 2026-12-12\nestado_aprendizaje: sin_evaluar\nuso: consulta\n---\n\n# B\n",
                encoding="utf-8",
            )
            errors, warnings, _ = verify(root)
            self.assertEqual(errors, [])
            self.assertTrue(any("Límite WIP superado" in w for w in warnings))
            self.assertTrue(any("variantes inconsistentes" in w for w in warnings))

    def test_demostrado_requires_evidence_and_application_requires_project(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "Conocimiento" / "Concepto.md").write_text(
                "---\ntipo: conocimiento\nareas: [ML]\ncreated: 2026-12-12\nupdated: 2026-12-12\nestado_aprendizaje: demostrado\nuso: aprender\n---\n\n# Concepto\n",
                encoding="utf-8",
            )
            (root / "Proyectos" / "Hija.md").write_text(
                "---\ntipo: proyecto\nrol: aplicacion\nproyecto: Fantasma\nambito: estudio\nareas: [ML]\ncreated: 2026-12-12\nupdated: 2026-12-12\nestado_proyecto: activo\n---\n\n# Hija\n",
                encoding="utf-8",
            )
            errors, _, _ = verify(root)
            self.assertTrue(any("Evidencia de aprendizaje" in e for e in errors))
            self.assertTrue(any("proyecto referenciado no existe" in e for e in errors))

    def test_indexer_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "Conocimiento" / "Concepto.md").write_text(
                "---\ntipo: conocimiento\nareas: [ML]\ncreated: 2026-12-12\nupdated: 2026-12-12\nestado_aprendizaje: sin_evaluar\nuso: consulta\n---\n\n# Concepto\n\nResumen breve del concepto.\n",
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
            "---\ntipo: conocimiento\nareas:\n  - Uno\n  - Dos\naliases:\n  - Alias A\n---\n"
        )
        self.assertEqual(dups, [])
        assert fm is not None
        self.assertEqual(fm["areas"], ["Uno", "Dos"])
        self.assertEqual(fm["aliases"], ["Alias A"])


if __name__ == "__main__":
    unittest.main()
