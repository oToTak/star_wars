#!/usr/bin/env python3
"""Перевірка перед злиттям гілки: `python check.py` з кореня репо.
0 пройшли, 77 тут не запустити (треба Windows чи GPU), інше впали. Без мережі й секретів.
Тестів у репо нема: перевіряється, що кожен Python-файл розбирається."""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def syntax():
    """Кожен Python-файл репо розбирається (нічого не запускає й не пише)."""
    names = subprocess.run(["git", "ls-files", "-z", "--", "*.py", "*.pyw"], cwd=ROOT, capture_output=True,
                           check=True).stdout.decode("utf-8").split("\0")
    bad = []
    for name in names:
        if name and (ROOT / name).is_file():
            try:
                compile((ROOT / name).read_bytes(), name, "exec")
            except (SyntaxError, ValueError) as e:
                bad.append(f"{name}: {e}")
    return bad


bad = syntax()
print("\n".join(bad) or "синтаксис Python: гаразд")
sys.exit(1 if bad else 0)
