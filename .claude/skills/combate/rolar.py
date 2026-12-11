from datetime import datetime
import random
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")   # permite emojis e acentos no Windows

# Uso: python rolar.py 2d6+3
expr = sys.argv[1] if len(sys.argv) > 1 else "1d20"
m = re.fullmatch(r"(\d*)d(\d+)([+-]\d+)?", expr.replace(" ", ""))
if not m:
    print(f"Expressão inválida: {expr}. Use algo como 1d20 ou 2d6+3")
    sys.exit(1)

qtd = int(m.group(1) or 1)
faces = int(m.group(2))
mod = int(m.group(3) or 0)

dados = [random.randint(1, faces) for _ in range(qtd)]
total = sum(dados) + mod
mod_txt = f" {mod:+d}" if mod else ""
print(f"🎲 {expr} → dados {dados}{mod_txt} = TOTAL {total} · {datetime.now():%H:%M:%S}")