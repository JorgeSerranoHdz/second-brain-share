---
name: repasar-conocimiento
description: Practicar recuperación activa y aplicación de conceptos; esperar el intento del usuario, evaluar con rigor y registrar evidencia real con fecha.
---

# repasar-conocimiento

Usa esta skill ante una petición directa de repaso o para una recuperación breve al retomar un tema con `uso: aprender`. Sigue `AGENTS.md` y `Sistema/Convenciones.md` (§6).

## Selección de objetivo

1. Consulta `Sistema/Indice.json` o `Sistema/Por aprender.base` y lee la nota/fuente pertinente.
2. Prioriza por relevancia para el objetivo actual, dificultades previas y `ultima_evidencia` más antigua (o ausente). No uses `updated` como fecha de aprendizaje ni excluyas notas con `estado_aprendizaje: demostrado`.

## Intento antes de solución

- Plantea **una** tarea concreta y acotada: reconstruir un mecanismo, justificar una decisión, interpretar una ecuación o predecir un caso nuevo.
- **Espera la respuesta del usuario** antes de revelar solución o resumen. Si prefiere avanzar sin repaso, respétalo sin insistir.
- Gradúa pistas si se atasca; distingue explícitamente recuperación autónoma de respuesta con ayuda.

## Feedback y evidencia

- Evalúa el razonamiento observado: aciertos, errores, justificaciones ausentes y ayudas usadas. No infieras comprensión por asentimiento o fluidez.
- Si faltan fundamentos, devuelve el foco a `consolidar-conocimiento` para una explicación puntual.
- Si la evidencia cambia el estado o la continuidad (y no se pidió «no guardes»):
  - Registra en `## Evidencia de aprendizaje` (una sola vez, en la nota correspondiente): fecha ISO, pregunta/problema, respuesta observada, ayudas, criterio y límites.
  - Actualiza `ultima_evidencia: YYYY-MM-DD`, `updated` y, solo si corresponde, `estado_aprendizaje` (`en_practica` o `demostrado`). Mantén `uso: aprender` sin cambios.
- Comprueba concurrencia antes de escribir y ejecuta `python3 scripts/verificar_vault.py` y `python3 scripts/indexar_vault.py`.
