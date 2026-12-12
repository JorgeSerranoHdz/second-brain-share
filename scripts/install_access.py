#!/usr/bin/env python3
"""Install or remove the `sb` vault shortcut in ~/.zshrc (with backup and idempotency)."""

from __future__ import annotations

import argparse
import os
import re
import shlex
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

START = "# >>> Second Brain managed access >>>"
END = "# <<< Second Brain managed access <<<"

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--zshrc", type=Path, default=Path(os.environ.get("ZDOTDIR", str(Path.home()))) / ".zshrc")
parser.add_argument("--remove", action="store_true")
args = parser.parse_args()

target = args.zshrc.expanduser().resolve()
text = target.read_text(encoding="utf-8") if target.exists() else ""
pattern = re.compile(re.escape(START) + r"\n.*?" + re.escape(END) + r"\n?", re.DOTALL)

if text.count(START) != text.count(END) or text.count(START) > 1:
    raise SystemExit("Ambiguous managed block in zshrc; inspect manually before modifying.")

old = pattern.search(text)
if args.remove:
    new = pattern.sub("", text)
else:
    if not old:
        if re.search(r"(?m)^\s*(?:alias\s+)?(?:function\s+)?sb\s*(?:=|\(\)|\{)", text):
            raise SystemExit("`sb` is already defined in zshrc; refusing to overwrite.")
        if target == (Path(os.environ.get("ZDOTDIR", str(Path.home()))) / ".zshrc").resolve():
            result = subprocess.run(["/bin/zsh", "-ic", "whence -w sb"], capture_output=True, text=True)
            if any(line in result.stdout for line in ("sb: alias", "sb: function", "sb: command")):
                raise SystemExit("Shell conflict detected for `sb`; refusing to overwrite.")
    script = Path(__file__).resolve().with_name("access.zsh")
    block = f"{START}\nsource {shlex.quote(str(script))}\n{END}\n"
    new = pattern.sub(lambda _: block, text) if old else text + ("" if not text or text.endswith("\n") else "\n") + "\n" + block

if new == text:
    print("No changes: shortcut already configured.")
    raise SystemExit(0)

if target.exists():
    backup = target.with_name(target.name + ".second-brain-" + datetime.now().strftime("%Y%m%d-%H%M%S-%f") + ".bak")
    shutil.copy2(target, backup)
    print("Backup:", backup)

target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(new, encoding="utf-8")
print("Updated:", target)
