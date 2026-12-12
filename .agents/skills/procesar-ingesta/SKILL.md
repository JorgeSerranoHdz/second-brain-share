---
name: procesar-ingesta
description: "Procesar volcados libres tipo daily / cierre del día: registra resumen breve en Diario/YYYY-MM.md y propaga cambios reales a Tareas/, Proyectos/, Inbox/ o Conocimiento/."
---

# procesar-ingesta

Usa esta skill cuando el usuario comparte un volcado de hechos, avances, bloqueos, tareas pendientes, ideas o reflexiones del día en lenguaje libre. Sigue `AGENTS.md` y `Sistema/Convenciones.md` (§2 y §3).

## Paso 1: Clasificar sin inventar

Consulta `Sistema/Indice.json` para reconocer proyectos y tareas existentes. Clasifica cada pieza del input:
- **Hecho / avance / decisión de proyecto** → actualizar proyecto existente (o proponer creación vía `registrar-proyecto`).
- **Resultado accionable nuevo o cambio de estado** → crear o actualizar nota en `Tareas/` (plantilla `Tarea.md`).
- **Idea nueva accionable** → nota en `Proyectos/` con `estado_proyecto: idea` vía `registrar-proyecto`.
- **Concepto trabajado / duda de estudio** → derivar a `consolidar-conocimiento` solo si tiene sustancia reutilizable.
- **Captura ambigua que no puede resolverse sin inventar** → guardar brevemente en `Inbox/`.
- **Recado trivial con hora exacta** → avisar brevemente que encaja mejor en recordatorios/calendario y no crear archivo en `Tareas/`.

## Paso 2: Reglas estrictas para `Tareas/`

- Nombre humano accionable (`Tareas/Preparar pruebas de carga.md`), coherente con `# H1`.
- Rellena `tipo: tarea`, `estado` (`pendiente` por defecto; `en_foco` solo si el usuario lo indica o sustituye otra), `prioridad` (`P1`/`P2`/`P3`), `ambito`, `proyecto` (wikilink si aplica), `fecha_limite` (solo si hay deadline real), `created` y `updated`.
- **Límite WIP ≤ 3:** antes de marcar `en_foco`, comprueba cuántas tareas ya están `en_foco`. Si ya hay 3, deja la nueva en `pendiente` (o pregunta cuál sale de foco).
- **Cierre:** si el usuario indica que terminó una tarea, cámbiala a `estado: hecha`, añade `completada: YYYY-MM-DD` y actualiza el proyecto correspondiente si el resultado cambia su estado.
- **Bloqueo:** si depende de terceros, pasa a `estado: en_espera` y anota el bloqueo en el cuerpo.

## Paso 3: Registro cronológico en `Diario/YYYY-MM.md`

- Abre o crea `Diario/YYYY-MM.md` del mes de la fecha indicada (o fecha local si no se especifica).
- Bajo `## YYYY-MM-DD`, añade 2–6 viñetas concisas con hechos, decisiones, cierres o ideas del día y enlaces a las notas creadas o actualizadas. Si el día ya existe, integra sin duplicar.

## Cierre

Comprueba concurrencia antes de escribir, ejecuta `python3 scripts/verificar_vault.py` y `python3 scripts/indexar_vault.py`, y devuelve un resumen compacto en lista de qué cambió (con enlaces) y cualquier punto ambiguo o límite de foco que requiera decisión del usuario.
