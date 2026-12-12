# Tool-agnostic vault shortcut. Resolves root dynamically from this file's location.
typeset -g SECOND_BRAIN_ROOT="${${(%):-%N}:A:h:h}"
function sb() {
  builtin cd -- "$SECOND_BRAIN_ROOT"
}
