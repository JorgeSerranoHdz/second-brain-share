# Acceso rápido agnóstico al vault. La ruta se resuelve desde este archivo al cargarlo.
typeset -g SECOND_BRAIN_ROOT="${${(%):-%N}:A:h:h}"
function sb() {
  builtin cd -- "$SECOND_BRAIN_ROOT"
}
