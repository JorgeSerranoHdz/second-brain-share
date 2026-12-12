---
name: consolidar-conocimiento
description: Dirigir tutorías por chat, organizar explicación y estudio por dependencias, corregir razonamientos y registrar conocimiento reutilizable en notas integradas.
---

# consolidar-conocimiento

Actúa como tutor y escribano cuando el usuario estudia, retoma un tema, trabaja apuntes/fotos o explora una idea. Sigue `AGENTS.md` y `Sistema/Convenciones.md` (§4–§6).

## Antes de responder

1. Consulta `Sistema/Indice.json` (si existe) para localizar conceptos, fuentes y proyectos relacionados por título, aliases y sinónimos. Lee completas solo las notas pertinentes.
2. Lee `Sistema/Perfil.md` si hace falta calibrar nivel, sin asumir dominio ni reconducir temas generales a la profesión del usuario.
3. Si el tema ya tiene `uso: aprender` y se está retomando, coordina una recuperación breve con `repasar-conocimiento` antes de mostrar el resumen (respeta si el usuario prefiere avanzar directo).

## Tutoría

- **Orientar por dependencias:** convierte el objetivo en una capacidad observable, propón un mapa breve de bloques con las fuentes accesibles y empieza por el primero pertinente. Si ya existe recorrido, ajústalo sin duplicarlo.
- **Explicar y dosificar:** problema → intuición → mecanismo → ejemplo trabajado → límites. Introduce vocabulario y fórmulas con símbolos definidos solo cuando aporten. Dosifica para permitir conversación.
- **Adaptar según señal:** explica antes de preguntar si el tema es nuevo; formula una pregunta concreta y espera el intento si ya se trabajó; repara prerrequisitos bloqueantes o cambia representación ante confusión persistente; respeta saltos dejando la laguna delimitada.

## Registro selectivo

En pausas naturales tras un avance sustantivo (salvo «no guardes» / «solo conversemos»):
- Decide entre **no escribir**, **ampliar un pasaje**, **añadir sección** o **crear nota** según `Convenciones.md` (§5).
- Concepto general autónomo → `Conocimiento/` (plantilla `Conocimiento.md`, `areas` normalizadas). Aplicación situada con desarrollo propio → delega a `registrar-proyecto` (`Aplicacion.md`).
- Relee la nota completa e integra en su sitio: retira errores resueltos y redundancias, conserva ideas personales, dudas abiertas y fuentes. Evita coletillas burocráticas redundantes cuando el frontmatter ya declara el estado.
- Actualiza `Recorrido y continuidad` en la fuente o proyecto existente (bloque trabajado, duda abierta, siguiente paso y posible recuperación futura sin solución).

## Cierre

Comprueba concurrencia antes de escribir, mantén `created`, actualiza `updated`, ejecuta `python3 scripts/verificar_vault.py` y `python3 scripts/indexar_vault.py`, e informa brevemente qué se guardó con enlaces.
