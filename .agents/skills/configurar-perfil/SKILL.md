---
name: configurar-perfil
description: "Crear o actualizar Sistema/Perfil.md (About Me) a partir de un dictado por voz o texto libre del usuario, calibrando contexto y preferencias sin inventar conocimientos."
---

# configurar-perfil

Usa esta skill cuando el usuario quiera crear, inicializar o actualizar su perfil (`Sistema/Perfil.md`), especialmente al empezar a usar el Second Brain mediante un dictado por voz.

## Puntos clave a cubrir

Al procesar el dictado o texto del usuario, organiza solo lo que realmente haya aportado en estas tres secciones de `Sistema/Perfil.md`:

1. **Contexto profesional y dirección:** a qué se dedica o qué estudia, formación y experiencia previa, tipo de problemas habituales y dirección/objetivos a medio plazo.
2. **Fortalezas y áreas a reforzar:** conocimientos o experiencia con los que se siente cómodo, temas que quiere aprender o profundizar, y una nota explícita de calibración (no asumir dominio profundo solo por la profesión ni reconducir temas generales al ámbito laboral por defecto).
3. **Preferencias de aprendizaje y trabajo:** cómo aprende mejor, nivel de rigor y estilo de explicación deseado, uso de libretas/voz/herramientas e intereses fuera del trabajo.

## Procedimiento

1. Lee el estado actual de `Sistema/Perfil.md`. Si ya tiene contenido real, intégralo con los cambios nuevos sin perder información válida.
2. Si el usuario solo pide empezar (*«vamos a configurar mi perfil»*) sin haber dictado todavía, muéstrale la lista breve de los puntos clave e invítalo a hablar libremente por voz o texto en un solo mensaje.
3. Redacta `Sistema/Perfil.md` de forma clara, concisa y honesta:
   - Elimina los comentarios guía de la plantilla inicial.
   - **Nunca inventes** experiencia, conocimientos, títulos ni objetivos que el usuario no haya mencionado.
   - **Privacidad:** si el dictado menciona nombres de clientes, secretos o datos confidenciales de empresa, abstrae o avisa al usuario para mantener el perfil limpio.
4. Si falta algún punto importante que afectaría a las tutorías (por ejemplo, cómo prefiere que le expliquen o qué áreas quiere reforzar), haz **como máximo 2–3 preguntas breves** al final tras guardar la primera versión, sin bloquear el alta.
5. Ejecuta `python3 scripts/verificar_vault.py` y comunica el enlace a `Sistema/Perfil.md`.
