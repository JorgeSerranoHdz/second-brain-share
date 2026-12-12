---
name: registrar-proyecto
description: Gestionar proyectos de trabajo, estudio o personales, ideas, decisiones, experimentos y aplicaciones situadas sin duplicar conceptos generales.
---

# registrar-proyecto

Usa esta skill para crear o evolucionar proyectos, registrar ideas accionables a futuro (`estado_proyecto: idea`) o gestionar aplicaciones situadas. Sigue `AGENTS.md` y `Sistema/Convenciones.md` (§2, §4 y §5).

## Antes de escribir

1. Consulta `Sistema/Indice.json` y busca por nombre, problema y sinónimos para no duplicar proyectos.
2. Un libro o curso por sí solo vive en `Fuentes/`; crea proyecto solo si hay objetivo propio o varias piezas que coordinar.

## Qué conservar según el ámbito

- **Estudio (`ambito: estudio`):** objetivo, profundidad, preferencias locales, orden breve de bloques propuesto, punto trabajado, duda abierta, siguiente paso y posible recuperación futura sin solución (en `## Recorrido y continuidad`). No crear carpetas ni archivos vacíos anticipando un temario.
- **Trabajo o personal (`ambito: trabajo | personal`):** separar claramente idea, decisión tomada, alternativas descartadas, hipótesis, experimento, resultado esperado, resultado observado e interpretación. Fechar cambios materiales. Anonimizar información empresarial sensible.
- **Idea nueva (`estado_proyecto: idea`):** nota concisa en `Proyectos/<Nombre humano>.md` con problema, motivación y preguntas abiertas, sin inventar compromisos ni tareas prematuras.

## Sección o aplicación hija

- Detalle contextual breve → sección dentro del proyecto.
- Aplicación con datos, mecanismo o consecuencias propios que merezca recuperación independiente → carpeta `Proyectos/<Nombre>/` con entrada `Nombre.md` y nota hija desde `Sistema/Plantillas/Aplicacion.md` (`rol: aplicacion`, `proyecto: <Nombre>`).
- Conceptos generales reutilizables → delega a `consolidar-conocimiento` en `Conocimiento/` y enlaza ambos sin copiar toda la teoría.

## Cierre

Integra cambios limpiando redundancias, comprueba concurrencia, mantén `created`, actualiza `updated`, ejecuta `python3 scripts/verificar_vault.py` y `python3 scripts/indexar_vault.py`, e informa brevemente con enlaces.
