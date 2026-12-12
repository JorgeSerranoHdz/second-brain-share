#!/usr/bin/env python3
"""Zero-dependency structural verifier for Second Brain.

Read-only: inspects wikilinks, anchors, frontmatter schema, task WIP limits,
and normalized area consistency without relying on Git or third-party packages.
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import date
from pathlib import Path

CONTENT_FOLDERS = ("Fuentes", "Conocimiento", "Proyectos", "Tareas")
VALID_AMBITOS = {"estudio", "trabajo", "personal"}
VALID_STATES = {
    "fuente": ("estado_fuente", {"pendiente", "en_curso", "pausada", "consultada", "completada"}),
    "conocimiento": (
        "estado_aprendizaje",
        {"sin_evaluar", "en_practica", "comprension_declarada", "demostrado"},
    ),
    "proyecto": ("estado_proyecto", {"idea", "activo", "pausado", "cerrado"}),
    "tarea": ("estado", {"en_foco", "pendiente", "en_espera", "hecha", "descartada"}),
}
VALID_PRIORITIES = {"P1", "P2", "P3"}
VALID_USO = {"consulta", "aprender"}
MAX_FOCUS_TASKS = 3


def strip_quotes(value: str) -> str:
    text = value.strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in ("'", '"'):
        return text[1:-1].strip()
    return text


def normalize_key(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text)
    ascii_like = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"[\s_\-]+", " ", ascii_like).strip().casefold()


def parse_frontmatter(text: str) -> tuple[dict[str, object] | None, list[str]]:
    """Parse flat YAML frontmatter supporting inline and multiline lists."""
    match = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.DOTALL)
    if not match:
        return None, []
    raw_fm = match.group(1)
    props: dict[str, object] = {}
    duplicates: list[str] = []
    current_list_key: str | None = None

    for line in raw_fm.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        list_item = re.match(r"^\s+-\s+(.*)$", line)
        if list_item and current_list_key is not None:
            item = strip_quotes(list_item.group(1))
            val = props[current_list_key]
            if isinstance(val, list):
                val.append(item)
            continue

        kv = re.match(r"^([a-zA-Z0-9_]+):(?:\s*(.*))?$", line)
        if not kv:
            current_list_key = None
            continue

        key = kv.group(1)
        raw_val = (kv.group(2) or "").strip()
        if key in props:
            duplicates.append(key)

        if raw_val == "":
            props[key] = ""
            current_list_key = key
        elif raw_val.startswith("[") and raw_val.endswith("]"):
            inner = raw_val[1:-1].strip()
            props[key] = [strip_quotes(x) for x in inner.split(",") if x.strip()] if inner else []
            current_list_key = None
        else:
            props[key] = strip_quotes(raw_val)
            current_list_key = None

        if current_list_key == key and props[key] == "":
            # Promote to list lazily if subsequent indented `- item` lines appear.
            props[key] = []

    # Collapse empty placeholder lists back to empty string for scalar fields.
    for key in list(props.keys()):
        if key not in ("areas", "aliases", "tags", "cssclasses") and props[key] == []:
            props[key] = ""

    return props, duplicates


def extract_headings(text: str) -> set[str]:
    body = re.sub(r"```.*?```|<!--.*?-->", "", text, flags=re.DOTALL)
    headings = set()
    for match in re.finditer(r"^#{1,6}\s+(.+?)\s*$", body, re.MULTILINE):
        headings.add(match.group(1).strip().casefold())
    return headings


def extract_base_views(text: str) -> set[str]:
    views = set()
    for match in re.finditer(r"^\s+name:\s*(.+?)\s*$", text, re.MULTILINE):
        views.add(strip_quotes(match.group(1)).casefold())
    return views


def parse_iso_date(raw: object) -> date | None:
    if not isinstance(raw, str) or not raw.strip():
        return None
    try:
        return date.fromisoformat(strip_quotes(raw))
    except ValueError:
        return None


def strip_non_navigable(text: str) -> str:
    without_fences = re.sub(r"```.*?```|<!--.*?-->", "", text, flags=re.DOTALL)
    return re.sub(r"`[^`\n]+`", "", without_fences)


def resolve_wikilink(target: str, root: Path, by_name: dict[str, list[Path]]) -> list[Path]:
    exact = root / target
    hits = [p for p in (exact, Path(f"{exact}.md")) if p.is_file()]
    if hits:
        return hits
    if "/" not in target:
        return by_name.get(Path(target).stem.casefold(), [])
    return []


def verify(root: Path) -> tuple[list[str], list[str], int]:
    errors: list[str] = []
    warnings: list[str] = []

    all_files = [
        p
        for p in root.rglob("*")
        if p.is_file()
        and not any(part.startswith(".") for part in p.relative_to(root).parts)
        and "Respaldo-configuracion" not in p.parts
    ]

    by_name: dict[str, list[Path]] = defaultdict(list)
    for p in all_files:
        by_name[p.stem.casefold()].append(p)

    md_files = [p for p in all_files if p.suffix == ".md"]
    headings_cache: dict[Path, set[str]] = {}
    base_views_cache: dict[Path, set[str]] = {}

    project_entries: set[str] = set()
    parsed_notes: dict[Path, tuple[dict[str, object] | None, str]] = {}

    for p in md_files:
        txt = p.read_text(encoding="utf-8")
        fm, _ = parse_frontmatter(txt)
        parsed_notes[p] = (fm, txt)
        rel = p.relative_to(root)
        if rel.parts[0] == "Proyectos" and fm and fm.get("rol") != "aplicacion":
            project_entries.add(p.stem.casefold())

    area_variants: dict[str, set[str]] = defaultdict(set)
    focus_tasks: list[Path] = []

    for p in md_files:
        rel = p.relative_to(root)
        is_template = rel.parts[:2] == ("Sistema", "Plantillas")
        fm, txt = parsed_notes[p]

        # Validate wikilinks and anchors in markdown body.
        body = strip_non_navigable(txt)
        for raw in re.findall(r"!?\[\[([^\]]+)\]\]", body):
            target_part = re.split(r"\\?\|", raw, maxsplit=1)[0].strip()
            if "#" in target_part:
                target, anchor = target_part.split("#", 1)
            else:
                target, anchor = target_part, ""

            if not target:
                # Same-file anchor link [[#Heading]]
                if anchor and not anchor.startswith("^"):
                    local_headings = headings_cache.setdefault(p, extract_headings(txt))
                    if anchor.strip().casefold() not in local_headings:
                        errors.append(f"{rel}: ancla rota en el mismo archivo: #{anchor}")
                continue

            hits = resolve_wikilink(target, root, by_name)
            if len(hits) != 1:
                kind = "ambiguo" if hits else "roto"
                errors.append(f"{rel}: enlace {kind}: {target}")
            elif anchor and not anchor.startswith("^"):
                dest = hits[0]
                if dest.suffix == ".md":
                    dest_headings = headings_cache.setdefault(
                        dest, extract_headings(dest.read_text(encoding="utf-8"))
                    )
                    if anchor.strip().casefold() not in dest_headings:
                        errors.append(f"{rel}: ancla rota: {target}#{anchor}")
                elif dest.suffix == ".base":
                    dest_views = base_views_cache.setdefault(
                        dest, extract_base_views(dest.read_text(encoding="utf-8"))
                    )
                    if anchor.strip().casefold() not in dest_views:
                        errors.append(f"{rel}: vista Base inexistente: {target}#{anchor}")

        if not is_template and "{{" in body:
            errors.append(f"{rel}: variables de plantilla sin resolver")

        if rel.parts[0] not in CONTENT_FOLDERS:
            continue

        fm_fresh, duplicates = parse_frontmatter(txt)
        if fm_fresh is None:
            errors.append(f"{rel}: falta frontmatter")
            continue
        if duplicates:
            errors.append(f"{rel}: propiedades duplicadas: {', '.join(duplicates)}")

        expected_tipo = {
            "Fuentes": "fuente",
            "Conocimiento": "conocimiento",
            "Proyectos": "proyecto",
            "Tareas": "tarea",
        }[rel.parts[0]]

        if fm_fresh.get("tipo") != expected_tipo:
            errors.append(f"{rel}: tipo debe ser {expected_tipo}")

        created_d = parse_iso_date(fm_fresh.get("created"))
        updated_d = parse_iso_date(fm_fresh.get("updated"))
        if created_d is None:
            errors.append(f"{rel}: created no es fecha ISO válida")
        if updated_d is None:
            errors.append(f"{rel}: updated no es fecha ISO válida")
        if created_d and updated_d and created_d > updated_d:
            errors.append(f"{rel}: updated ({updated_d}) es anterior a created ({created_d})")

        state_key, valid_values = VALID_STATES[expected_tipo]
        if fm_fresh.get(state_key) not in valid_values:
            errors.append(f"{rel}: {state_key} inválido ({fm_fresh.get(state_key)!r})")

        if expected_tipo in ("fuente", "conocimiento", "proyecto"):
            areas = fm_fresh.get("areas")
            if not isinstance(areas, list):
                errors.append(f"{rel}: falta lista areas")
            else:
                for area in areas:
                    area_variants[normalize_key(area)].add(area)

        if expected_tipo == "conocimiento":
            if fm_fresh.get("uso") not in VALID_USO:
                errors.append(f"{rel}: uso inválido ({fm_fresh.get('uso')!r})")
            raw_ev = fm_fresh.get("ultima_evidencia", "")
            if raw_ev != "" and parse_iso_date(raw_ev) is None:
                errors.append(f"{rel}: ultima_evidencia no es fecha ISO válida")
            if fm_fresh.get("estado_aprendizaje") == "demostrado":
                if not re.search(r"^## Evidencia de aprendizaje\s*$", txt, re.MULTILINE):
                    errors.append(f"{rel}: demostrado sin sección '## Evidencia de aprendizaje'")
                if raw_ev == "":
                    warnings.append(f"{rel}: demostrado sin fecha ultima_evidencia")

        if expected_tipo == "proyecto":
            if fm_fresh.get("ambito") not in VALID_AMBITOS:
                errors.append(f"{rel}: ambito inválido ({fm_fresh.get('ambito')!r})")
            if fm_fresh.get("rol") == "aplicacion":
                parent_proj = str(fm_fresh.get("proyecto", "")).strip()
                if not parent_proj:
                    errors.append(f"{rel}: aplicación sin propiedad proyecto")
                elif parent_proj.casefold() not in project_entries:
                    errors.append(f"{rel}: proyecto referenciado no existe ({parent_proj})")

        if expected_tipo == "tarea":
            if fm_fresh.get("prioridad") not in VALID_PRIORITIES:
                errors.append(f"{rel}: prioridad inválida ({fm_fresh.get('prioridad')!r})")
            if fm_fresh.get("ambito") not in VALID_AMBITOS:
                errors.append(f"{rel}: ambito inválido ({fm_fresh.get('ambito')!r})")
            raw_due = fm_fresh.get("fecha_limite", "")
            if raw_due != "" and parse_iso_date(raw_due) is None:
                errors.append(f"{rel}: fecha_limite no es fecha ISO válida")
            raw_done = fm_fresh.get("completada", "")
            if raw_done != "" and parse_iso_date(raw_done) is None:
                errors.append(f"{rel}: completada no es fecha ISO válida")
            if fm_fresh.get("estado") == "hecha" and raw_done == "":
                warnings.append(f"{rel}: tarea hecha sin fecha completada")
            if fm_fresh.get("estado") == "en_foco":
                focus_tasks.append(rel)

    if len(focus_tasks) > MAX_FOCUS_TASKS:
        warnings.append(
            f"Límite WIP superado: {len(focus_tasks)} tareas en_foco (máximo {MAX_FOCUS_TASKS}): "
            + ", ".join(str(p) for p in focus_tasks)
        )

    for norm_area, variants in sorted(area_variants.items()):
        if len(variants) > 1:
            warnings.append(f"Área con variantes inconsistentes ({norm_area}): {', '.join(sorted(variants))}")

    for name, paths in by_name.items():
        notes = [p for p in paths if p.suffix == ".md" and p.relative_to(root).parts[0] in CONTENT_FOLDERS]
        if len(notes) > 1:
            warnings.append("Título repetido: " + ", ".join(str(p.relative_to(root)) for p in notes))

    return errors, warnings, len(md_files)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors, warnings, count = verify(args.root.resolve())
    for item in errors:
        print("ERROR:", item)
    for item in warnings:
        print("AVISO:", item)
    print(
        f"{count} notas comprobadas; {len(errors)} errores; {len(warnings)} avisos. "
        "No valida veracidad conceptual ni renderizado visual en Obsidian."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
