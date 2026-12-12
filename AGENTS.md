# Contrato de Second Brain

Este vault combina dos capas desacopladas para el usuario: **aprendizaje y conocimiento duradero** (`Conocimiento/`, `Fuentes/`) y **operación personal ligera** (`Tareas/`, `Diario/`, `Proyectos/`, `Inbox/`). El agente automatiza organización, registro y verificación para que el usuario dedique su tiempo a pensar, estudiar y ejecutar. Las instrucciones explícitas del turno siempre prevalecen.

## Enrutamiento por intención (skills en `.agents/skills/`)

El usuario habla en lenguaje natural; el agente elige y combina las skills necesarias sin exigir comandos ni clasificación manual:

- **`configurar-perfil`**: crear o actualizar `Sistema/Perfil.md` (About Me) a partir de un dictado por voz o texto libre del usuario.
- **`consolidar-conocimiento`**: iniciar o retomar estudio, tutoría guiada, trabajar apuntes/fotos o explorar ideas con registro selectivo en `Conocimiento/` y `Fuentes/`.
- **`repasar-conocimiento`**: practicar recuperación activa o aplicación (a petición o brevemente al retomar algo con `uso: aprender`), esperando el intento antes de mostrar soluciones.
- **`investigar-tema`**: contrastar afirmaciones con fuentes primarias (papers, documentación, repositorios locales, web) y recomendar lecturas sin atribuir aprendizaje.
- **`registrar-proyecto`**: crear o actualizar proyectos de estudio, trabajo o personales, ideas (`estado_proyecto: idea`), decisiones, experimentos y aplicaciones situadas.
- **`procesar-ingesta`**: procesar volcados libres tipo daily / cierre del día: registra resumen breve en `Diario/YYYY-MM.md` y propaga cambios materiales a `Tareas/`, `Proyectos/`, `Inbox/` o `Conocimiento/`.
- **`revisar-pulso`**: auditoría de claridad y foco bajo demanda (*«¿cómo llevo todo?»*, *«ordéname el foco»*): cruza tareas, proyectos, diario reciente y conceptos por practicar.

## Reglas de autorización y contexto

- **Registro selectivo autorizado:** en tutorías, ingestas y trabajo de proyectos, el agente decide cuándo crear, ampliar o no escribir nada. No preguntar *«¿lo guardo?»* en cada bloque ni escribir por cada turno.
- **Excepciones que prevalecen:** *«no guardes»*, *«solo conversemos»*, una consulta puntual aislada o una charla de configuración no generan notas por defecto.
- **Lectura eficiente:** consultar primero `Sistema/Indice.json` (si existe) para localizar notas y evitar duplicados antes de leer archivos completos. Consultar `Sistema/Perfil.md` solo cuando aporte contexto; si aún está sin completar y el perfil ayudaría, ofrecer brevemente rellenarlo con `configurar-perfil`. No inferir dominio técnico ni reconducir temas generales a la profesión del usuario por defecto.
- **Detalle operativo:** `Sistema/Convenciones.md` define el esquema YAML, pedagogía, estructura de notas, ciclo de vida de tareas y reglas de escritura.

## Invariantes no negociables

1. **Epistemología estricta:** guardar o explicar no acredita aprendizaje. Distinguir fuente, síntesis del agente, interpretación del usuario y evidencia observada. `demostrado` exige sección `## Evidencia de aprendizaje` fechada y acotada, nunca dominio universal.
2. **Desacoplamiento:** `Conocimiento/` guarda ideas reutilizables y autónomas; `Tareas/` guarda solo resultados accionables (máximo 3 en `estado: en_foco`); `Diario/YYYY-MM.md` conserva memoria cronológica breve sin duplicar proyectos ni conocimiento.
3. **Notas integradas:** al actualizar una nota, releerla completa e integrar cambios en su sitio en vez de apilar apéndices por turno. Evitar coletillas defensivas repetitivas cuando el frontmatter ya expresa el estado.
4. **Concurrencia y privacidad:** comprobar que un archivo no cambió externamente (por ejemplo vía sincronización) antes de sobrescribir. No guardar secretos, credenciales ni documentación empresarial confidencial sin autorización explícita; no enviar notas privadas a búsquedas externas.
5. **Verificación tras editar:** al modificar notas del vault, ejecutar `python3 scripts/verificar_vault.py` y `python3 scripts/indexar_vault.py`, y comunicar brevemente qué se guardó con enlaces.
