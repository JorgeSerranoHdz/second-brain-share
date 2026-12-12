#!/usr/bin/env python3
"""Generate an idempotent compact JSON index at Sistema/Indice.json.

Only rewrites the index when its serialized content changes, avoiding
unnecessary sync churn (e.g. Obsidian Sync). Zero third-party dependencies.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from verificar_vault import parse_frontmatter, strip_non_navigable

INDEXED_FOLDERS = ("Tareas", "Proyectos", "Conocimiento", "Fuentes", "Diario", "Inbox")
MAX_SUMMARY_CHARS = 240


def extract_summary(text: str) -> str:
    without_fm = re.sub(r"\A---\n.*?\n---(?:\n|$)", "", text, count=1, flags=re.DOTALL)
    without_comments = re.sub(r"<!--.*?-->", "", without_fm, flags=re.DOTALL)
    for block in re.split(r"\n\s*\n", without_comments):
        cleaned = block.strip()
        if not cleaned or cleaned.startswith("#") or cleaned.startswith("```") or cleaned.startswith("|"):
            continue
        single_line = re.sub(r"\s+", " ", cleaned)
        if len(single_line) > MAX_SUMMARY_CHARS:
            return single_line[: MAX_SUMMARY_CHARS - 1].rstrip() + "…"
        return single_line
    return ""


def extract_links(text: str) -> list[str]:
    body = strip_non_navigable(text)
    seen: set[str] = set()
    links: list[str] = []
    for raw in re.findall(r"!?\[\[([^\]]+)\]\]", body):
        target = re.split(r"\\?\|", raw, maxsplit=1)[0].split("#", 1)[0].strip()
        if target and target not in seen:
            seen.add(target)
            links.append(target)
    return links


def build_index(root: Path) -> dict[str, object]:
    entries: list[dict[str, object]] = []
    files = sorted(
        p
        for p in root.rglob("*.md")
        if p.is_file()
        and not any(part.startswith(".") for part in p.relative_to(root).parts)
        and p.relative_to(root).parts[0] in INDEXED_FOLDERS
    )

    for p in files:
        rel = p.relative_to(root).as_posix()
        txt = p.read_text(encoding="utf-8")
        fm, _ = parse_frontmatter(txt)
        fm = fm or {}
        entry: dict[str, object] = {
            "path": rel,
            "folder": p.relative_to(root).parts[0],
            "title": p.stem,
            "tipo": fm.get("tipo", ""),
            "summary": extract_summary(txt),
            "links": extract_links(txt),
        }
        for key in (
            "aliases",
            "areas",
            "ambito",
            "rol",
            "proyecto",
            "estado",
            "prioridad",
            "fecha_limite",
            "completada",
            "estado_proyecto",
            "estado_aprendizaje",
            "uso",
            "ultima_evidencia",
            "estado_fuente",
            "created",
            "updated",
        ):
            val = fm.get(key)
            if val not in (None, "", []):
                entry[key] = val
        entries.append(entry)

    return {
        "schema_version": 1,
        "count": len(entries),
        "notes": entries,
    }


def write_index_if_changed(root: Path, output_rel: Path = Path("Sistema/Indice.json")) -> tuple[bool, int]:
    data = build_index(root)
    serialized = json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    out_path = root / output_rel
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists() and out_path.read_text(encoding="utf-8") == serialized:
        return False, int(data["count"])  # type: ignore[arg-type]
    out_path.write_text(serialized, encoding="utf-8")
    return True, int(data["count"])  # type: ignore[arg-type]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    changed, count = write_index_if_changed(args.root.resolve())
    status = "actualizado" if changed else "sin cambios"
    print(f"Sistema/Indice.json {status} ({count} notas indexadas).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
