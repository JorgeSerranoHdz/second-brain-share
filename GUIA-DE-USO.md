# Guía de uso — Second Brain

Un sistema unificado, minimalista y agnóstico de herramienta para **pensar, estudiar, ejecutar proyectos y conservar conocimiento reutilizable**. Tú razonas, decides y dictas; cualquier agente compatible con `AGENTS.md` y `.agents/skills/` se encarga de organizar, conectar y verificar el vault.

Accesos principales: [[Inicio]] · [[Sistema/Tareas.base|Tareas]] · [[Sistema/Proyectos.base|Proyectos e ideas]] · [[Sistema/Por aprender.base|Para practicar]] · [[Sistema/Conocimientos.base|Conocimientos]] · [[Sistema/Recursos.base|Recursos]] · [[Sistema/Perfil|Mi perfil]].

---

## 1. Primer arranque: rellena tu About Me (`Sistema/Perfil.md`) hablando por voz

Antes de empezar a usarlo a diario, dale contexto al agente sobre quién eres para que calibre el nivel de las explicaciones, los ejemplos y las recomendaciones.

**La forma más fácil (2–3 minutos):** abre tu agente IA en la carpeta de este vault, **activa el micrófono / dictado por voz** y háblale de forma natural sobre estos puntos:

1. **En qué trabajas o qué estudias actualmente:** tu rol, tipo de proyectos que llevas y problemas habituales (sin incluir datos confidenciales de tu empresa).
2. **Formación y experiencia previa:** estudios, trayectoria y qué bases ya traes.
3. **Qué conocimientos tienes hoy:** herramientas, materias o disciplinas que manejas con comodidad.
4. **Qué quieres aprender o reforzar:** lagunas concretas, temas técnicos o cualquier materia que te apetezca estudiar.
5. **Tus objetivos a medio plazo:** hacia dónde quieres orientar tu carrera, tus estudios o tus proyectos personales.
6. **Cómo te gusta aprender y trabajar:** si prefieres teoría antes que práctica o al revés, qué nivel de profundidad y rigor te resulta cómodo, si prefieres explicaciones breves y directas.
7. **Tu flujo de trabajo y soporte físico:** si usas libretas para esquemas o ejercicios, si prefieres dictar al final del día, etc.
8. **Intereses fuera del trabajo:** hobbies, ciencia, historia, libros, deportes, música o cualquier curiosidad que también quieras guardar aquí.

### Prompt listo para usar
Pega o di esto antes de empezar tu dictado de voz:

> *«Vamos a rellenar mi perfil (`Sistema/Perfil.md`). Voy a hablarte libremente sobre mí; ordénalo de forma clara, concisa y sin asumir que domino temas que no he mencionado. Aquí va: [tu dictado por voz].»*

El agente activará la skill `configurar-perfil`, actualizará [[Sistema/Perfil|Sistema/Perfil.md]] y te preguntará brevemente solo si falta algún punto útil. Puedes actualizarlo más adelante cuando cambien tus objetivos.

---

## 2. Mapa rápido del sistema

| Lugar | Para qué sirve |
| --- | --- |
| [[Inicio]] | **Centro de mando:** vista única con tu foco (máx. 3 tareas), proyectos activos y conceptos a practicar. |
| `Tareas/` + [[Sistema/Tareas.base\|Tareas]] | Tareas de resultado con prioridad (`P1`/`P2`/`P3`), estado, proyecto y fecha límite editable con un clic. |
| `Diario/` | Registro cronológico ligero en un archivo por mes (`YYYY-MM.md`). Solo guarda días con ingesta real. |
| `Proyectos/` + [[Sistema/Proyectos.base\|Proyectos]] | Proyectos activos, estudios con objetivo propio e ideas (pestañas separadas `Activos` / `Ideas`). |
| `Conocimiento/` + [[Sistema/Conocimientos.base\|Conocimientos]] | Conceptos autónomos y reutilizables. Separados por `uso` (`consulta` vs. `aprender`) y evidencia real. |
| `Fuentes/` + [[Sistema/Recursos.base\|Recursos]] | Papers, libros, cursos, artículos y repositorios con procedencia y avance. |
| `Inbox/` | Capturas rápidas ambiguas que aún no encajan en otro sitio. |
| `Adjuntos/` | PDFs y fotos selectivas de apuntes o diagramas (`YYYY-MM-DD-tema.jpg`). |

**Límite sano:** aquí entran **tareas de resultado** ligadas a tu trabajo, estudios o proyectos. Los recados con hora exacta o alarmas (*«llamar al dentista a las 17:00»*) siguen mejor en tu app de recordatorios o calendario.

---

## 3. Cómo usarlo día a día (en lenguaje natural)

No necesitas memorizar comandos, plantillas ni nombres de skills. Abre tu agente habitual en la carpeta del vault y habla o dicta con naturalidad:

### A. Volcado del día / ingesta rápida (`procesar-ingesta`)
> *«Hoy cerramos el diseño de la API del proyecto X, pero quedamos a la espera de que el equipo de plataforma apruebe los permisos. Tengo que preparar las pruebas de carga antes del viernes (prioridad alta). Además se me ocurrió montar un pequeño visor de finanzas personales. Actualiza todo.»*

Qué pasa: el agente registra un resumen breve en `Diario/YYYY-MM.md`, actualiza el proyecto, crea la tarea en `Tareas/` (con `fecha_limite` y `prioridad: P1`) y guarda la idea en `Proyectos/` con `estado_proyecto: idea`.

### B. Estudiar con tutor (`consolidar-conocimiento`)
> *«Quiero entender cómo funciona el descenso por gradiente con este capítulo y estos apuntes; enséñame por bloques a nivel práctico.»*

Qué pasa: el agente lee el contexto guardado, propone un recorrido corto por dependencias, explica en dosis conversacionales, corrige tus razonamientos y decide selectivamente qué guardar en `Conocimiento/`, `Fuentes/` o `Proyectos/`.

### C. Practicar y retener (`repasar-conocimiento`)
> *«Hazme una pregunta sobre alguno de los conceptos de mi lista para practicar.»*

Qué pasa: consulta [[Sistema/Por aprender.base|Para practicar]] (ordenado por `ultima_evidencia` más antigua), plantea un problema sin revelar la solución, evalúa tu intento y registra evidencia real con su fecha.

### D. Investigar sin acumular (`investigar-tema`)
> *«Compara PostgreSQL frente a DuckDB para analítica local con fuentes primarias y dime qué conviene probar primero. No guardes notas todavía.»*

Qué pasa: contrasta fuentes accesibles y responde con trade-offs y límites, sin ensuciar el vault con notas no trabajadas.

### E. Proyectos, decisiones e ideas (`registrar-proyecto`)
> *«Registra que en el proyecto X descartamos la alternativa A por coste de mantenimiento y vamos con la B; si el tiempo de respuesta no baja de 200 ms en dos semanas lo revisamos.»*

Qué pasa: actualiza la nota del proyecto separando hipótesis, decisión tomada y criterio de verificación.

### F. Recuperar claridad cuando hay ruido (`revisar-pulso`)
> *«¿Cómo llevo todo? Ordéname el foco.»*

Qué pasa: cruza `Tareas/`, `Proyectos/`, `Diario/` reciente y `Para practicar` para mostrarte exceso de foco, bloqueos viejos, proyectos parados y 2–3 prioridades claras.

### Cuándo NO guardar
Di **«solo conversemos»** o **«no guardes esta sesión»** y el agente no modificará ningún archivo.

---

## 4. Cómo leer y editar en Obsidian

1. **Ancla [[Inicio]]** en Marcadores (o déjala como primera pestaña fija). Al abrir Obsidian ves tus tareas en foco, proyectos activos y conceptos por practicar.
2. **En [[Sistema/Tareas.base|Tareas]]:**
   - Usa las pestañas superiores: `En foco` · `Activas` · `Por proyecto` · `En espera` · `Completadas`.
   - Haz clic directamente en cualquier celda para cambiar `estado`, `prioridad` (`P1`/`P2`/`P3`) o elegir `fecha_limite` en el calendario nativo.
   - Al marcar una tarea como `hecha`, desaparece de las vistas activas y pasa a `Completadas`.
3. **En [[Sistema/Proyectos.base|Proyectos]]:** cambia entre las pestañas `Activos`, `Ideas` y `Todos`.
4. **Saltar rápido:** `Cmd+O` (o `Ctrl+O`) busca cualquier nota por título o alias.

---

## 5. Apuntes en papel y estados de aprendizaje

- **Apuntes / fotos:** adjunta una foto solo cuando capture una derivación, esquema o error revelador (*«Revisa esta foto de mi libreta y dime el primer paso que falla sin resolverlo entero»*).
- **Estados de aprendizaje:**
  - `sin_evaluar`: explicado o consultado, aún sin comprobación.
  - `comprension_declarada`: expresas entenderlo, sin ejercicio verificado.
  - `en_practica`: trabajando el concepto y sus límites.
  - `demostrado`: existe evidencia fechada y acotada en `## Evidencia de aprendizaje` (no implica dominio permanente).
- **`uso: aprender` vs. `uso: consulta`:** expresa si quieres seguir practicando el concepto. Aprobar un ejercicio actualiza `ultima_evidencia`, pero no saca la nota de `Para practicar` hasta que cambies `uso` a `consulta`.

---

## 6. Mantenimiento, verificación y privacidad

- **Verificación e índice local (0 dependencias):** tras cualquier lote de cambios, el agente ejecuta:
  ```zsh
  python3 scripts/verificar_vault.py
  python3 scripts/indexar_vault.py
  ```
- **Acceso rápido en terminal (macOS/Linux con zsh):** puedes instalar el alias `sb` con `python3 scripts/instalar_accesos.py` para entrar directamente en la carpeta del vault desde cualquier terminal.
- **Respaldo y sincronización:** Obsidian `File Recovery` viene habilitado; puedes añadir **Obsidian Sync**, iCloud/Syncthing o tu propio repositorio Git privado.
- **Privacidad:** no guardes credenciales, tokens ni documentación empresarial confidencial sin autorización explícita; anonimiza nombres, clientes y métricas sensibles en notas de trabajo.
