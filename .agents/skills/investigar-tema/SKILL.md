---
name: investigar-tema
description: Contrastar preguntas con fuentes primarias (papers, documentación, repositorios locales, web) y recomendar recursos al nivel del usuario sin atribuir aprendizaje.
---

# investigar-tema

Usa esta skill para resolver dudas con fuentes o seleccionar lecturas, de forma independiente o como apoyo a una tutoría. Sigue `AGENTS.md` y `Sistema/Convenciones.md`.

## Procedimiento

1. Consulta `Sistema/Indice.json` para revisar fuentes y notas existentes antes de buscar fuera. No envíes notas privadas ni datos confidenciales a búsquedas externas.
2. Usa primero el material ya disponible (PDFs en `Adjuntos/`, repositorios locales, enlaces aportados) y contrasta con fuentes primarias accesibles.
3. Entrega solo lo que aclara el modelo mental o cambia una decisión: separa prerrequisitos imprescindibles de profundización opcional, indica localizadores reales (sección, página o `archivo:línea`) y declara cualquier acceso parcial.
4. Distingue afirmación de fuente, inferencia, desacuerdo y resultado observado.

## Registro

- Una consulta o búsqueda independiente **no crea notas por defecto**.
- Dentro de una tutoría, devuelve lo verificado a `consolidar-conocimiento`.
- Guarda una ficha en `Fuentes/` (plantilla `Fuente.md`) solo para fuentes realmente útiles o que se vayan a trabajar; distingue lo consultado por el agente de lo estudiado por el usuario (`estado_fuente` honesto).
- Una síntesis de consulta amplia se guarda solo si el usuario la pide expresamente (`estado_aprendizaje: sin_evaluar`, `uso: consulta`).
- Si se escriben archivos, comprueba concurrencia y ejecuta `python3 scripts/verificar_vault.py` y `python3 scripts/indexar_vault.py`.
