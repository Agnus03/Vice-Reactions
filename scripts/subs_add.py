#!/usr/bin/env python3
"""subs_add.py: añade líneas propias a un .ass generado por gta_shorts.py (diálogos de NPC, mensajes del juego…).

La transcripción automática no recoge las voces del juego; si una frase de un NPC es el momento que la gente
cita, se añade como subtítulo con el hablante en color.

Uso:
  python scripts/subs_add.py output/<name>.ass "9.0-10.0|AGENTE|ESTA GENTE… MENUDA OBSESIÓN TIENEN CON NOSOTROS"
  (tiempos del short final; formato INICIO-FIN|HABLANTE|TEXTO; HABLANTE puede ir vacío)
Después: render con --subs-file output/<name>.ass
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

SPEAKER = "&H0066FF99&"  # verde (BGR en ASS)


def ts(t: float) -> str:
    h, m = int(t // 3600), int(t % 3600 // 60)
    return f"{h}:{m:02d}:{t % 60:05.2f}"


def main() -> None:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    p = Path(sys.argv[1])
    txt = p.read_text(encoding="utf-8-sig")
    m = re.search(r"\\pos\((\d+),(\d+)\)", txt)
    x, y = (m.group(1), m.group(2)) if m else ("540", "1060")
    lines = txt.rstrip("\n").split("\n")
    for spec in sys.argv[2:]:
        rng, speaker, text = (spec.split("|", 2) + ["", ""])[:3]
        a, b = (float(v) for v in rng.split("-"))
        who = f"{{\\c{SPEAKER}}}{speaker.upper()}:{{\\c&H00FFFFFF&}} " if speaker else ""
        lines.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\pos({x},{y})\\fs66}}{who}{text.upper()}")
        print(f"[ok] {a:.2f}–{b:.2f}s  {speaker + ': ' if speaker else ''}{text}")
    p.write_text("\n".join(lines) + "\n", encoding="utf-8-sig")


if __name__ == "__main__":
    main()
