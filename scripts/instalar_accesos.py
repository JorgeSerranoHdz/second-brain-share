#!/usr/bin/env python3
"""Instala o retira el acceso `sb` en zshrc, con respaldo e idempotencia."""
import argparse
import os
import re
import shlex
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

START = '# >>> Second Brain managed access >>>'
END = '# <<< Second Brain managed access <<<'
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--zshrc', type=Path, default=Path(os.environ.get('ZDOTDIR', str(Path.home()))) / '.zshrc')
p.add_argument('--remove', action='store_true')
a = p.parse_args()
target = a.zshrc.expanduser().resolve()
text = target.read_text() if target.exists() else ''
pattern = re.compile(re.escape(START) + r'\n.*?' + re.escape(END) + r'\n?', re.DOTALL)
if text.count(START) != text.count(END) or text.count(START) > 1:
    raise SystemExit('Bloque ambiguo; revisar manualmente sin sobrescribir.')
old = pattern.search(text)
if a.remove:
    new = pattern.sub('', text)
else:
    if not old:
        if re.search(r'(?m)^\s*(?:alias\s+)?(?:function\s+)?sb\s*(?:=|\(\)|\{)', text):
            raise SystemExit('sb ya definido en zshrc; no se reemplaza.')
        if target == (Path(os.environ.get('ZDOTDIR', str(Path.home()))) / '.zshrc').resolve():
            result = subprocess.run(['/bin/zsh', '-ic', 'whence -w sb'], capture_output=True, text=True)
            if any(line in result.stdout for line in ('sb: alias', 'sb: function', 'sb: command')):
                raise SystemExit('Conflicto del comando sb en shell; no se reemplaza.')
    script = Path(__file__).resolve().with_name('acceso.zsh')
    block = f'{START}\nsource {shlex.quote(str(script))}\n{END}\n'
    new = pattern.sub(lambda _: block, text) if old else text + ('' if not text or text.endswith('\n') else '\n') + '\n' + block
if new == text:
    print('Sin cambios: configuración ya aplicada.')
    raise SystemExit(0)
if target.exists():
    backup = target.with_name(target.name + '.second-brain-' + datetime.now().strftime('%Y%m%d-%H%M%S-%f') + '.bak')
    shutil.copy2(target, backup)
    print('Respaldo:', backup)
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(new)
print('Actualizado:', target)
