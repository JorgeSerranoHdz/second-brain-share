# Second Brain — Sistema agnóstico con Obsidian + Agente IA

Un **Second Brain minimalista, automatizado y agnóstico de herramienta** que combina dos capas desacopladas en un único vault de Obsidian (100 % nativo, **0 plugins comunitarios**):

1. **Aprendizaje y conocimiento duradero (`Conocimiento/`, `Fuentes/`):** tutoría guiada por dependencias, registro selectivo de conceptos autónomos y práctica de recuperación activa basada en evidencia real (sin confundir «nota generada por IA» con haber aprendido algo).
2. **Operación personal ligera (`Tareas/`, `Diario/`, `Proyectos/`, `Inbox/`):** tablero visual de tareas con prioridades y deadlines en Obsidian Bases, diario cronológico mensual, gestión de proyectos e incubadora de ideas, actualizable desde un solo dictado diario.

Funciona con cualquier agente que lea `AGENTS.md` y `.agents/skills/` (Antigravity, Claude Code, Codex CLI, Cursor, etc.).

---

## Cómo funciona

```text
Hablas o dictas al agente (voz o texto)
                │
                ▼
  El agente lee AGENTS.md + Sistema/Indice.json
  y aplica automáticamente la skill adecuada
                │
    ┌───────────┼───────────┬───────────────┐
    ▼           ▼           ▼               ▼
Tareas/     Proyectos/  Conocimiento/    Diario/
(tabla      (activos    (conceptos       (resumen
Bases)      e ideas)    + evidencia)     mensual)
                │
                ▼
  Visualizas y editas con 1 clic en Obsidian (Inicio.md)
```

---

## Instalación en 3 pasos (2 minutos)

### 1. Clona o descarga el repositorio
```bash
git clone https://github.com/JorgeSerranoHdz/second-brain-share.git Mi-Second-Brain
cd Mi-Second-Brain
```
*(Si quieres usarlo como tu propio vault personal independiente, puedes borrar la carpeta `.git` tras clonarlo o crear tu propio repositorio privado / activar Obsidian Sync.)*

### 2. Ábrelo en Obsidian
1. Abre **Obsidian** (recomendado **v1.12+** con el plugin nativo **Bases** activado).
2. Pulsa **Abrir carpeta como vault** y selecciona la carpeta `Mi-Second-Brain`.
3. Abre **`Inicio.md`** y añádela a **Marcadores** (o fíjala como primera pestaña).
   - No necesitas instalar ningún plugin comunitario: las 5 vistas (`Tareas`, `Proyectos`, `Para practicar`, `Conocimientos`, `Recursos`) usan **Obsidian Bases** nativo.

### 3. Ábrelo con tu agente IA y rellena tu `About Me` por voz
Abre la carpeta `Mi-Second-Brain` desde tu agente IA habitual (terminal o IDE) y completa tu perfil en **`Sistema/Perfil.md`** en 2 minutos usando voz o dictado (ver sección siguiente).

---

## Primer paso obligatorio: rellena tu Perfil (`About Me`) hablando por voz

Antes de empezar a estudiar o gestionar proyectos, dale contexto al agente sobre quién eres. La forma más rápida y natural es **activar el micrófono / dictado de voz** y hablar libremente durante 2–3 minutos cubriendo estos puntos:

1. **A qué te dedicas actualmente:** tu rol, tipo de proyectos que llevas, qué problemas resuelves en tu día a día (sin incluir datos confidenciales de tu empresa).
2. **Formación y experiencia previa:** estudios, trayectoria y áreas en las que ya tienes base práctica.
3. **Qué conocimientos tienes y cuáles quieres reforzar:** qué dominas con soltura, qué temas quieres aprender desde cero o profundizar (técnicos o de cualquier disciplina).
4. **Dirección y objetivos:** hacia dónde quieres crecer profesional o personalmente en los próximos meses.
5. **Cómo te gusta aprender y trabajar:** nivel de rigor preferido, si prefieres teoría primero o casos prácticos, si prefieres explicaciones breves y directas, cuánta estructura te ayuda sin agobiarte.
6. **Tus herramientas y libretas:** si usas papel/iPad para esquemas o ejercicios, si sueles dictar al final del día, etc.
7. **Intereses fuera del trabajo:** hobbies, lecturas, ciencia, historia, deportes, música o cualquier curiosidad que también quieras guardar aquí.

### Prompt listo para copiar y pegar
Activa el dictado por voz en tu agente y di (o pega antes de tu audio):

> **«Vamos a configurar mi perfil del Second Brain (`Sistema/Perfil.md`). Voy a hablarte libremente de mí y quiero que lo estructures de forma clara, honesta y sin asumir dominio en temas que no he mencionado. Aquí va: [tu dictado por voz].»**

La skill [`configurar-perfil`](.agents/skills/configurar-perfil/SKILL.md) se encargará de organizar tu perfil en `Sistema/Perfil.md` y preguntarte brevemente solo si falta algún detalle útil.

---

## Qué incluye el sistema

### Estructura del vault
| Ruta | Propósito |
| --- | --- |
| `Inicio.md` | Centro de mando visual: incrusta foco (máx. 3 tareas), proyectos activos y conceptos a practicar. |
| `Tareas/` + `Sistema/Tareas.base` | Una nota ligera por tarea de resultado (`P1`/`P2`/`P3`, estado, proyecto, deadline con semáforo automático). |
| `Diario/` | Registro cronológico mensual (`YYYY-MM.md`). Solo guarda días con ingesta real. |
| `Proyectos/` + `Sistema/Proyectos.base` | Proyectos activos, estudios con objetivo propio e ideas (pestañas separadas `Activos` / `Ideas`). |
| `Conocimiento/` + `Sistema/Conocimientos.base` | Conceptos autónomos y reutilizables, con `uso` (`consulta`/`aprender`) y `ultima_evidencia`. |
| `Fuentes/` + `Sistema/Recursos.base` | Libros, papers, cursos, repositorios y artículos con procedencia y avance real. |
| `Inbox/` | Capturas rápidas ambiguas que aún no tienen destino claro. |
| `Adjuntos/` | PDFs y fotos selectivas de apuntes o diagramas. |
| `Sistema/` | `Convenciones.md`, `Perfil.md`, `Indice.json`, plantillas y vistas `.base`. |
| `.agents/skills/` | 7 skills estándar e interoperables que el agente combina automáticamente. |
| `scripts/` | Verificador estructural (`verificar_vault.py`), indexador (`indexar_vault.py`) y tests (Python stdlib, 0 dependencias). |

### Las 7 skills que coordina el agente automáticamente
No necesitas invocarlas por nombre; basta hablar en lenguaje natural:
- **`configurar-perfil`**: crea o actualiza tu `Sistema/Perfil.md` a partir de un dictado libre.
- **`procesar-ingesta`**: convierte un volcado diario en entradas de `Diario/YYYY-MM.md`, tareas en `Tareas/`, cambios en `Proyectos/` e ideas.
- **`consolidar-conocimiento`**: dirige tutorías por bloques y decide qué merece guardarse en `Conocimiento/` y `Fuentes/`.
- **`repasar-conocimiento`**: plantea preguntas de recuperación activa esperando tu intento y registra evidencia real con fecha.
- **`investigar-tema`**: contrasta dudas con fuentes primarias y recomienda lecturas sin ensuciar el vault.
- **`registrar-proyecto`**: mantiene proyectos de trabajo, estudio o personales, decisiones, experimentos, ideas y aplicaciones situadas.
- **`revisar-pulso`**: auditoría de foco bajo demanda (*«¿cómo llevo todo?»*, *«ordéname el foco»*).

---

## Verificación local (0 dependencias)

Incluye scripts en Python estándar (sin `pip` ni entornos virtuales):

```bash
python3 scripts/verificar_vault.py     # Valida enlaces, anclas, frontmatter, áreas y límite de foco
python3 scripts/indexar_vault.py       # Genera Sistema/Indice.json de forma idempotente
python3 -m unittest discover -s scripts -p 'test_*.py' -v
```

Consulta **[GUIA-DE-USO.md](GUIA-DE-USO.md)** para ejemplos prácticos del día a día, gestión de tareas, estados de aprendizaje y buenas prácticas de privacidad.
