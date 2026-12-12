---
name: revisar-pulso
description: "Auditoría de claridad y foco bajo demanda: cruza Tareas/, Proyectos/, Diario/ reciente y Por aprender para detectar bloqueos, prioridades y repasos pendientes."
---

# revisar-pulso

Usa esta skill cuando el usuario pida una visión global (*«¿cómo llevo todo?»*, *«ordéname el foco»*, *«qué tengo pendiente»*, *«hazme un chequeo del vault»*). Es **bajo demanda**, nunca una rutina obligatoria.

## Lectura

1. Ejecuta o consulta `Sistema/Indice.json` (y `python3 scripts/verificar_vault.py` si sospechas incoherencias).
2. Revisa:
   - Todas las tareas activas en `Tareas/` (`en_foco`, `pendiente`, `en_espera`).
   - Todos los proyectos en `Proyectos/` (`activo`, `pausado`, `idea`).
   - Las últimas entradas del archivo más reciente en `Diario/`.
   - Las notas de `Conocimiento/` con `uso: aprender` ordenadas por `ultima_evidencia` más antigua (o ausente).
   - `Inbox/` si contiene capturas pendientes.

## Diagnóstico en 1 pantalla

Devuelve un informe breve y accionable (sin prosa larga) con estos 5 bloques — omite los vacíos:

1. **Foco y plazos:** tareas en `en_foco` (señalar si supera 3), deadlines vencidos o en los próximos 7 días, y bloqueos en `en_espera` con más de 7 días sin moverse.
2. **Salud de proyectos y fuentes:** proyectos `activo` sin actualización reciente (>14 días), fuentes en `pendiente` que ya tienen notas trabajadas, e incoherencias detectadas por el verificador.
3. **Para practicar (top 2–3):** conceptos con `uso: aprender` más oxidados según `ultima_evidencia` o con dudas abiertas relevantes para el foco actual.
4. **Inbox e ideas conectables:** capturas en `Inbox/` por aterrizar o ideas en `Proyectos/` (`estado_proyecto: idea`) que conecten con frentes activos.
5. **Propuesta de decisión (máx. 3):** acciones concretas sugeridas para simplificar o desbloquear (por ejemplo: bajar una tarea de foco, cerrar/pausar un proyecto o iniciar una recuperación breve).

No modifiques notas ni cierres tareas automáticamente durante el diagnóstico; aplica cambios solo cuando el usuario confirme qué decisión toma.
