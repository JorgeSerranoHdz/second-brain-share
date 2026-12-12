# Convenciones

## 1. Arquitectura de carpetas

| Carpeta / Archivo | Función |
| --- | --- |
| `Inicio.md` | Centro de mando visual: incrusta foco, proyectos activos y conceptos para practicar. |
| `Tareas/` | Una nota ligera por tarea de resultado (`tipo: tarea`). Visualizada en `Sistema/Tareas.base`. |
| `Diario/` | Un archivo por mes (`YYYY-MM.md`, encabezados `## YYYY-MM-DD`). Solo días con ingesta real. |
| `Proyectos/` | Proyectos activos, estudios con objetivo propio e ideas (`tipo: proyecto`). Subcarpeta `Proyectos/Nombre/Nombre.md` solo cuando haya aplicaciones hijas. |
| `Conocimiento/` | Conceptos reutilizables, mecanismos, modelos mentales y criterios (`tipo: conocimiento`). |
| `Fuentes/` | Papers, libros, cursos, repositorios y artículos con procedencia y avance (`tipo: fuente`). |
| `Inbox/` | Capturas ambiguas cuyo destino aún no está claro (no es una cola diaria obligatoria). |
| `Adjuntos/` | PDFs y fotos selectivas de libretas o pizarras (`YYYY-MM-DD-tema.jpg`). |
| `Sistema/` | Convenciones, `Perfil.md`, `Indice.json`, plantillas y vistas `.base`. |

**Nombres y enlaces:** nombres humanos con espacios y sin `/ : # ^ | [ ]` (ej. `Descenso por gradiente.md`), coherentes con el `# H1`. Antes de crear, consultar `Sistema/Indice.json` y buscar en español, inglés y sinónimos. Usar `aliases` opcionales. Enlazar solo destinos existentes; usar ruta desde la raíz ante ambigüedad.

## 2. Esquema YAML pequeño y normalizado

| Propiedad | Aplica a | Valores / Formato |
| --- | --- | --- |
| `tipo` | Todas | `tarea`, `proyecto`, `conocimiento`, `fuente` |
| `created`, `updated` | Todas | Fecha ISO local `YYYY-MM-DD`; conservar `created` |
| `areas` | Conocimiento, Fuente, Proyecto | Lista YAML en formato humano consistente sin guiones arbitrarios (ej. `[Matemáticas, Machine Learning, Historia]`) |
| `estado_aprendizaje` | Conocimiento | `sin_evaluar`, `en_practica`, `comprension_declarada`, `demostrado` |
| `uso` | Conocimiento | `consulta` o `aprender` (intención de práctica; independiente de la evaluación) |
| `ultima_evidencia` | Conocimiento (opcional) | `YYYY-MM-DD` de la última práctica o aplicación observada; ordena `Para practicar` |
| `estado_fuente` | Fuente | `pendiente`, `en_curso`, `pausada`, `consultada`, `completada` |
| `estado_proyecto` | Proyecto | `idea`, `activo`, `pausado`, `cerrado` |
| `ambito` | Proyecto, Tarea | `estudio`, `trabajo`, `personal` |
| `rol`, `proyecto` | Solo aplicación hija | `rol: aplicacion`, `proyecto: <Nombre del proyecto>` |
| `estado` | Tarea | `en_foco`, `pendiente`, `en_espera`, `hecha`, `descartada` |
| `prioridad` | Tarea | `P1` (alta), `P2` (media), `P3` (baja) |
| `proyecto` | Tarea (opcional) | Wikilink al proyecto, ej. `"[[Proyectos/Mi Proyecto|Mi Proyecto]]"` |
| `fecha_limite`, `completada` | Tarea (opcionales) | Fecha ISO `YYYY-MM-DD` (solo deadlines reales; `completada` al cerrar) |

Al crear desde plantilla, el agente resuelve siempre `{{date:YYYY-MM-DD}}` y `{{title}}`, y elimina comentarios guía y secciones vacías.

## 3. Ciclo de vida de tareas y diario

- **Qué entra en `Tareas/`:** únicamente **tareas de resultado** accionables con entidad propia (no recados de 2 minutos ni alarmas con hora, ni fases futuras de un proyecto).
- **Límite de foco (WIP ≤ 3):** máximo **3 tareas** simultáneas con `estado: en_foco`. Si se propone una cuarta, acordar cuál vuelve a `pendiente`.
- **Bloqueos:** si depende de terceros, mover a `en_espera` y anotar el bloqueo en el cuerpo.
- **Cierre:** al completarse, cambiar `estado: hecha`, rellenar `completada: YYYY-MM-DD` y, si cambia un proyecto o hito relevante, propagarlo en `Diario/YYYY-MM.md` y el proyecto.
- **Diario mensual (`Diario/YYYY-MM.md`):** entradas cortas en viñetas bajo `## YYYY-MM-DD` con hechos, decisiones, cierres o ideas del día y enlaces a las notas tocadas. Nunca transcribir conversaciones completas.

## 4. Conceptos generales vs. aplicaciones situadas

- Una nota de `Conocimiento/` debe corresponder a su título y entenderse sin el chat o proyecto de origen. Puede incluir un ejemplo contextual bien introducido.
- Una aplicación concreta conserva datos, decisiones o consecuencias propios del caso: vive como sección del proyecto o como nota hija (`rol: aplicacion`) solo si responde a una pregunta que merezca recuperarse por separado. Enlazar la teoría sin copiarla entera; no crear dos notas por cada concepto por defecto.
- Un libro o curso por sí solo basta en `Fuentes/`; crear proyecto en `Proyectos/` solo cuando haya un objetivo propio o varias piezas que coordinar.

## 5. Cuándo guardar y cómo integrar

| Situación | Acción |
| --- | --- |
| Aclaración transitoria, repetición o término solo mencionado | Responder; no escribir archivo. |
| Mejora o matiz de una nota existente | Integrar en el pasaje pertinente; crear sección solo si tiene desarrollo propio. |
| Concepto trabajado que merece recuperación independiente | Crear nota general autónoma en `Conocimiento/`. |
| Aplicación con desarrollo propio dentro de un proyecto | Crear nota hija (`Aplicacion.md`) en la carpeta del proyecto y enlazarla. |
| Idea nueva accionable a futuro | Crear nota en `Proyectos/` con `estado_proyecto: idea` y `ambito`. |
| Captura valiosa pero ambigua | Guardar brevemente en `Inbox/` sin inventar contexto. |
| Avance o punto de continuidad de estudio/proyecto | Actualizar `Recorrido y continuidad` en la fuente o proyecto existente. |

**Notas integradas:** releer la nota completa al editarla; reordenar, condensar y retirar errores ya resueltos o redundancias en vez de añadir apéndices por sesión. Conservar ideas personales, dudas abiertas, fuentes y evidencia histórica pertinente. Usar atribuciones breves y naturales (citas junto a hechos, atribución concisa cuando sea síntesis asistida) sin cerrar cada nota con coletillas burocráticas que repiten lo que ya dice `estado_aprendizaje`.

## 6. Dirección de tutoría, evidencia y práctica

- **Orientar y dosificar:** convertir el objetivo en una capacidad observable, proponer un recorrido breve por dependencias usando fuentes accesibles y empezar por el bloque adecuado sin pedir al usuario que diseñe la clase. Dosificar en turnos conversacionales: problema → intuición → mecanismo → ejemplo → límites.
- **Adaptar según señal:**
  - *Tema nuevo sin base:* explicar o mostrar ejemplo antes de preguntar.
  - *Idea ya trabajada:* plantear una pregunta concreta y esperar el intento antes de resolverla.
  - *Razonamiento suficiente con desliz menor:* corregir el desliz y avanzar.
  - *Acierto sin justificación o con mucha ayuda:* comprobar el porqué o un caso cercano; no asumir transferencia.
  - *Confusión bloqueante:* reparar el prerrequisito mínimo o cambiar representación; no apilar dificultad.
  - *El usuario pide saltar o reducir profundidad:* respetarlo dejando localizada la laguna si afecta a continuar.
- **Recuperación distribuida:** al retomar algo con `uso: aprender`, priorizar por importancia, dificultad previa y `ultima_evidencia` más antigua. Ofrecer una pregunta concreta antes de mostrar el resumen; respetar si prefiere avanzar directo.
- **Evidencia real:** `comprension_declarada` refleja lo que el usuario dice entender. `demostrado` exige `## Evidencia de aprendizaje` con fecha, problema, respuesta observada, ayudas, criterio y límites; actualizar `ultima_evidencia` en el frontmatter. `uso: aprender` expresa intención de práctica y **no** cambia al acertar ni al alcanzar `demostrado`.
- **Libretas y fotos:** fotos selectivas en `Adjuntos/YYYY-MM-DD-tema.jpg`. No inventar trazos ilegibles ni transcribir libretas enteras.
