#!/usr/bin/env python3
"""clip.py: herramientas para elegir y cortar clips (lo que antes se hacía a mano, 14–17 dic 2026).

Subcomandos (todos leen las fuentes de creadores/<autor>/fuentes/<id>/):
  novedades [--streamer X] [--n 10] [--todos] [--anotar]
      Últimos vídeos de GTA de cada streamer (campo "youtube" de streamers.json), con vistas y duración.
      Marca los que ya están hechos. --anotar los añade a ENLACES.md como pendientes (solo si el usuario lo pide).
  texto FUENTE [--desde 12:00 --hasta 15:00] [--palabras] [--buscar palabra …]
      Transcripción del .vtt: por bloques de 10 s (para leerla entera), palabra a palabra con su segundo
      (para cortar) o buscando palabras con contexto. FUENTE = carpeta de la fuente o su .vtt.
  hoja ARCHIVO [--desde S --hasta S] [--paso 1] [--subs] [--salida X.png]
      Hoja de fotogramas con el segundo del archivo y el minuto del vídeo original. --subs recorta solo la
      franja de los subtítulos del juego (para leer lo que dicen los NPC).
  whisper VIDEO [--desde S --hasta S]
      Palabras que oye Whisper (small) con su segundo: para comprobar los subtítulos y los cortes de un render.
  juntar SALIDA.mkv ARCHIVO@A-B [ARCHIVO@A-B …]
      Une trozos de tramos distintos en un archivo (recodificado: los tiempos cuadran) y crea SALIDA.vtt con los
      subtítulos desplazados igual. Imprime la tabla para calcular --start/--keep.
  cam ARCHIVO --streamer X [--facecam nombre]
      Cuánto cambia la zona de la cam a lo largo del tramo y qué --cam-umbral detecta los planos en los que el
      editor la amplía o la quita.

Los segundos de ARCHIVO son del propio archivo. En los sec_INICIO_FIN.mp4 el minuto del vídeo original se
calcula como FIN − duración + segundo (yt-dlp corta en el fotograma clave anterior).
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

_spec = importlib.util.spec_from_file_location("gta_shorts", Path(__file__).with_name("gta_shorts.py"))
gs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gs)

ROOT = Path(__file__).resolve().parent.parent
FONT = "C\\:/Windows/Fonts/arial.ttf"
GTA = re.compile(r"\bgta\b|grand theft auto|leonida|vice city", re.I)


def sec(s: str | float | None) -> float | None:
    """'1:02:03', '12:30', '95.5' → segundos."""
    if s is None or s == "":
        return None
    if isinstance(s, (int, float)):
        return float(s)
    p = [float(x) for x in str(s).replace(",", ".").split(":")]
    return sum(v * 60 ** i for i, v in enumerate(reversed(p)))


def mmss(t: float) -> str:
    t = int(round(t))
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60:02d}:{t % 60:02d}"


def ff() -> str:
    return gs.need("ffmpeg")


def norm(t: str) -> str:
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")


def probe(p: Path) -> dict:
    """Como gs.probe, pero sin imprimir el comando (las herramientas de aquí se usan a menudo y en bucle)."""
    r = subprocess.run([gs.need("ffprobe"), "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height:format=duration", "-of", "json", str(p)], capture_output=True, text=True)
    d = json.loads(r.stdout or "{}")
    st = (d.get("streams") or [{}])[0]
    return {"w": int(st.get("width", 1920)), "h": int(st.get("height", 1080)),
            "duration": float((d.get("format") or {}).get("duration", 0) or 0)}


def dur_of(p: Path) -> float:
    return probe(p)["duration"]


def offset_of(p: Path) -> float:
    """Segundo del vídeo original en el que empieza un sec_INICIO_FIN.mp4 (0 si no sigue ese nombre)."""
    m = re.match(r"sec_(\d+)_(\d+)", p.stem)
    if not m:
        return 0.0
    return max(0.0, int(m.group(2)) - dur_of(p))


def vtt_of(src: Path) -> Path:
    if src.suffix == ".vtt":
        return src
    d = src if src.is_dir() else src.parent
    for name in ("subs.es.vtt", "subs.es-orig.vtt"):
        if (d / name).exists():
            return d / name
    v = sorted(d.glob("*.vtt"))
    if not v:
        sys.exit(f"[error] No hay .vtt en {d}")
    return v[0]


def words_of(src: Path) -> list[tuple[float, float, str]]:
    return [(w[0], w[1], w[2]) for w in gs.vtt_words(vtt_of(src), 0.0, 0.0, 10 ** 6)]


# ---------------------------------------------------------------- texto
def bloques(words: list, a: float = 0, b: float = 1e9, paso: float = 10.0) -> list[str]:
    out, cur, t0 = [], [], None
    for s, _, w in words:
        if not (a <= s <= b):
            continue
        if t0 is None or s - t0 >= paso:
            if cur:
                out.append(f"{mmss(t0)}  {' '.join(cur)}")
            cur, t0 = [], s
        cur.append(w)
    if cur:
        out.append(f"{mmss(t0)}  {' '.join(cur)}")
    return out


def cmd_texto(a) -> None:
    words = words_of(Path(a.fuente))
    lo, hi = sec(a.desde) or 0.0, sec(a.hasta) or 1e9
    if a.buscar:
        keys = [norm(k) for k in a.buscar]
        last = -99.0
        for i, (s, _, w) in enumerate(words):
            ww = norm(w)
            if lo <= s <= hi and any(k in ww for k in keys) and s - last > 20:
                last = s
                ctx = " ".join(x[2] for x in words if s - 8 <= x[0] <= s + 12)
                print(f"{s:8.1f}  {mmss(s)}  {ctx}")
        return
    if a.palabras:
        print(" | ".join(f"{s:.2f} {w}" for s, _, w in words if lo <= s <= hi))
        return
    print("\n".join(bloques(words, lo, hi, a.paso)))


# ---------------------------------------------------------------- hoja
def cmd_hoja(a) -> None:
    src = Path(a.archivo)
    d = dur_of(src)
    off = offset_of(src)
    lo = sec(a.desde) or 0.0
    hi = min(d, sec(a.hasta) or d)
    n = max(1, int((hi - lo) / a.paso))
    info = probe(src)
    w, h = info["w"], info["h"]
    if a.subs:  # franja de los subtítulos del juego (abajo, centrada)
        crop = f"crop={int(w * 0.57)}:{int(h * 0.075)}:{int(w * 0.215)}:{int(h * 0.868)},scale=560:-1"
        cols = 4
        fs = 18
    else:
        crop = "scale=320:-1"
        cols = a.cols
        fs = 22
    rows = (n + cols - 1) // cols
    v0 = lo + off
    if off + hi >= 3600:  # h:mm:ss para los directos largos (antes salía «78:30» en vez de «1:18:30»)
        reloj = (f"%{{eif\\:(t+{v0})/3600\\:d}}\\:%{{eif\\:mod((t+{v0})/60\\,60)\\:d\\:2}}"
                 f"\\:%{{eif\\:mod(t+{v0}\\,60)\\:d\\:2}}")
    else:
        reloj = f"%{{eif\\:(t+{v0})/60\\:d}}\\:%{{eif\\:mod(t+{v0}\\,60)\\:d\\:2}}"
    label = f"%{{eif\\:t+{lo}\\:d}}s  {reloj}"
    out = Path(a.salida) if a.salida else src.parent / "hojas" / f"{src.stem}_{int(lo)}-{int(hi)}{'_subs' if a.subs else ''}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    vf = (f"fps=1/{a.paso},{crop},drawtext=fontfile='{FONT}':text='{label}':x=3:y=3:fontsize={fs}:"
          f"fontcolor=yellow:box=1:boxcolor=black@0.7,tile={cols}x{rows}")
    r = subprocess.run([ff(), "-v", "error", "-y", "-ss", f"{lo:.3f}", "-t", f"{hi - lo:.3f}", "-i", str(src),
                        "-vf", vf, "-frames:v", "1", str(out)], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"[error] ffmpeg: {r.stderr[-400:]}")
    print(f"[ok] {out}  ({n} fotogramas; etiqueta = segundo del archivo y minuto del vídeo original)")


# ---------------------------------------------------------------- whisper
def cmd_whisper(a) -> None:
    import wave
    import numpy as np  # type: ignore
    from faster_whisper import WhisperModel  # type: ignore
    src = Path(a.video)
    lo = sec(a.desde) or 0.0
    hi = sec(a.hasta) or dur_of(src)
    tmp = Path(tempfile.gettempdir()) / "clip_whisper.wav"
    subprocess.run([ff(), "-v", "error", "-y", "-ss", f"{lo:.3f}", "-t", f"{hi - lo:.3f}", "-i", str(src),
                    "-ac", "1", "-ar", "16000", str(tmp)], check=True)
    wf = wave.open(str(tmp))
    audio = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    wf.close()
    model = WhisperModel(a.modelo, device="cpu", compute_type="int8")
    segs, _ = model.transcribe(audio, language=a.lang, word_timestamps=True)  # array: evita el decodificador de av
    print(" | ".join(f"{x.start + lo:.2f} {x.word.strip()}" for s in segs for x in (s.words or [])))


# ---------------------------------------------------------------- juntar
def cmd_juntar(a) -> None:
    out = Path(a.salida)
    parts = []
    for spec in a.trozos:
        path, _, rng = spec.rpartition("@")
        x, _, y = rng.partition("-")
        p = Path(path)
        parts.append((p, sec(x), sec(y), offset_of(p)))
    ins, fc, labels = [], [], ""
    for i, (p, x, y, _) in enumerate(parts):
        ins += ["-i", str(p)]
        fc.append(f"[{i}:v]trim={x}:{y},setpts=PTS-STARTPTS[v{i}];[{i}:a]atrim={x}:{y},asetpts=PTS-STARTPTS[a{i}]")
        labels += f"[v{i}][a{i}]"
    fc.append(f"{labels}concat=n={len(parts)}:v=1:a=1[v][a]")
    enc = ["-c:v", "h264_nvenc", "-cq", "16", "-preset", "p5"] if not a.cpu else ["-c:v", "libx264", "-crf", "14"]
    r = subprocess.run([ff(), "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                        *enc, "-r", "60", "-c:a", "flac", str(out)], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"[error] ffmpeg: {r.stderr[-400:]}")
    # subtítulos: cada bloque del .vtt cuyo inicio cae en un trozo se desplaza a su sitio en el archivo unido
    vtt = vtt_of(parts[0][0])
    txt = vtt.read_text(encoding="utf-8")
    blocks = re.split(r"\n\n+", txt)
    keep, t_out, table = [blocks[0]], 0.0, []

    def ts(s: str) -> float:
        hh, mm, ss = s.split(":")
        return int(hh) * 3600 + int(mm) * 60 + float(ss)

    def fmt(t: float) -> str:
        return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}"

    for p, x, y, off in parts:
        v0, v1 = off + x, off + y
        shift = t_out - v0
        for b in blocks[1:]:
            m = re.search(r"(\d+:\d+:\d+\.\d+) --> ", b)
            if m and v0 <= ts(m.group(1)) < v1:
                keep.append(re.sub(r"\d+:\d+:\d+\.\d+", lambda q: fmt(max(0.0, ts(q.group(0)) + shift)), b))
        table.append((t_out, t_out + (y - x), v0, v1, p.name))
        t_out += y - x
    out.with_suffix(".vtt").write_text("\n\n".join(keep) + "\n", encoding="utf-8")
    print(f"[ok] {out} y {out.with_suffix('.vtt').name}  ({t_out:.1f} s)")
    print("  archivo unido      ←  vídeo original")
    for a0, a1, v0, v1, name in table:
        print(f"  {a0:7.1f}–{a1:7.1f} s  ←  {mmss(v0)}–{mmss(v1)}  ({name})")
    print("  Render: --subs-vtt <SALIDA>.vtt --vtt-offset 0; segundo del unido = inicio del trozo + (minuto − inicio en el vídeo).")


# ---------------------------------------------------------------- cam
def cmd_cam(a) -> None:
    import numpy as np  # type: ignore
    src = Path(a.archivo)
    face, _, _, entry = gs.load_layout(a.streamer)
    if a.facecam:
        face = (entry.get("facecams") or {}).get(a.facecam) or sys.exit(f"[error] No hay facecam '{a.facecam}'")
    info = probe(src)
    f = gs.scale_rect(face, info)

    def frames(rate: float, lo: float | None = None, d: float | None = None):
        win = ["-ss", f"{lo:.3f}", "-t", f"{d:.3f}"] if lo is not None else []
        r = subprocess.run([ff(), "-v", "error", *win, "-i", str(src), "-vf",
                            f"fps={rate},crop={f['w']}:{f['h']}:{f['x']}:{f['y']},scale=32:20:flags=area,format=rgb24",
                            "-f", "rawvideo", "-"], capture_output=True)
        return np.frombuffer(r.stdout, np.uint8).reshape(-1, 20, 32, 3).astype(np.float32)

    ref_all = frames(2)
    ref = np.median(ref_all, axis=0)
    e_all = np.abs(ref_all - ref).mean(axis=(1, 2, 3))
    base = float(np.median(e_all))
    lo = sec(a.desde) or 0.0
    hi = sec(a.hasta) or info["duration"]
    err = np.abs(frames(2, lo, hi - lo) - ref).mean(axis=(1, 2, 3))
    # Umbral de Otsu entre «cam en su sitio» y «cam ampliada o quitada» (dos grupos de diferencias)
    vals = np.concatenate([e_all, err])
    best, sugerido = -1.0, None
    for thr in np.arange(base + 5, float(vals.max()), 1.0):
        lo_g, hi_g = vals[vals <= thr], vals[vals > thr]
        if len(lo_g) < 3 or len(hi_g) < 3:
            continue
        sep = len(lo_g) * len(hi_g) * (hi_g.mean() - lo_g.mean()) ** 2
        if sep > best and hi_g.mean() - lo_g.mean() > 15:
            best, sugerido = sep, float(thr)
    if sugerido is None:
        print(f"Zona de la cam ({a.streamer}): diferencia típica {base:.0f}; no hay planos claramente distintos "
              f"(el render usa {max(25.0, 4 * base):.0f} por defecto).")
        sugerido = max(25.0, 4 * base)
    else:
        sugerido = round(max(25.0, sugerido))
        print(f"Zona de la cam ({a.streamer}{'/' + a.facecam if a.facecam else ''}): diferencia típica {base:.0f}; "
              f"por defecto el render usa {max(25.0, 4 * base):.0f}. Sugerido: --cam-umbral {sugerido}")
    spans, start = [], None
    for i, v in enumerate(err):
        t = lo + i / 2
        if v > sugerido and start is None:
            start = t
        if v <= sugerido and start is not None:
            spans.append((start, t))
            start = None
    if start is not None:
        spans.append((start, hi))
    print("Planos que se mostrarían completos (cam ampliada o sin cam): "
          + (", ".join(f"{x:.1f}–{y:.1f}s ({y - x:.1f})" for x, y in spans) or "ninguno"))
    print("Por segundo: " + " ".join(f"{lo + i / 2:.0f}:{v:.0f}" for i, v in enumerate(err) if i % 2 == 0))


# ---------------------------------------------------------------- novedades
def cmd_novedades(a) -> None:
    cfg = json.loads((ROOT / "streamers.json").read_text(encoding="utf-8"))
    enl = (ROOT / "ENLACES.md").read_text(encoding="utf-8") if (ROOT / "ENLACES.md").exists() else ""
    nuevos: dict[str, list[str]] = {}
    for key, e in cfg.items():
        if not isinstance(e, dict) or not e.get("youtube") or (a.streamer and key != a.streamer):
            continue
        handles = e["youtube"] if isinstance(e["youtube"], list) else [e["youtube"]]
        for h in handles:
            r = subprocess.run([gs.need("yt-dlp"), "--flat-playlist", "--encoding", "utf-8",
                                "--extractor-args", "youtube:lang=es",
                                "--playlist-end", str(a.n), "--print",
                                "%(id)s|%(view_count)s|%(duration_string)s|%(title)s",
                                f"https://www.youtube.com/{h}/videos"], capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
            print(f"\n== {key} ({h})")
            if r.returncode and not r.stdout:
                print(f"   [aviso] {r.stderr.strip()[-200:]}")
                continue
            for ln in r.stdout.splitlines():
                vid, views, dur, title = (ln.split("|", 3) + ["", "", "", ""])[:4]
                if not a.todos and not GTA.search(title):
                    continue
                hecho = (ROOT / "creadores" / key / "fuentes" / vid).exists() or vid in enl
                v = f"{int(views):,}".replace(",", ".") if views.isdigit() else "?"
                print(f"   {'✓' if hecho else '·'} {v:>11} {dur:>8}  {title[:80]}  https://youtu.be/{vid}")
                if not hecho:
                    nuevos.setdefault(key, []).append(f"https://www.youtube.com/watch?v={vid}")
    print("\n✓ = ya analizado (fuente en creadores/ o en ENLACES.md) · = pendiente")
    if a.anotar and nuevos:
        txt = enl
        for key, urls in nuevos.items():
            title = {"elrubius": "Rubius", "auronplay": "AuronPlay", "illojuan": "IlloJuan", "danirep": "DaniRep",
                     "djmariio": "DjMaRiiO", "vegetta777": "Vegetta777"}.get(key, key)
            m = re.search(rf"^## {re.escape(title)}\s*$", txt, re.M)
            add = "".join(f"- [ ] {u}\n" for u in urls)
            txt = txt[:m.end()] + "\n" + add.rstrip("\n") + txt[m.end():] if m else txt.rstrip("\n") + f"\n\n## {title}\n{add}"
        (ROOT / "ENLACES.md").write_text(txt, encoding="utf-8")
        print(f"[ok] {sum(len(v) for v in nuevos.values())} enlaces añadidos a ENLACES.md como pendientes")


def main() -> None:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("novedades")
    p.add_argument("--streamer")
    p.add_argument("--n", type=int, default=10)
    p.add_argument("--todos", action="store_true", help="también vídeos que no son de GTA")
    p.add_argument("--anotar", action="store_true", help="añadir los pendientes a ENLACES.md")
    p = sub.add_parser("texto")
    p.add_argument("fuente")
    p.add_argument("--desde")
    p.add_argument("--hasta")
    p.add_argument("--paso", type=float, default=10.0)
    p.add_argument("--palabras", action="store_true")
    p.add_argument("--buscar", nargs="*")
    p = sub.add_parser("hoja")
    p.add_argument("archivo")
    p.add_argument("--desde")
    p.add_argument("--hasta")
    p.add_argument("--paso", type=float, default=1.0)
    p.add_argument("--cols", type=int, default=10)
    p.add_argument("--subs", action="store_true")
    p.add_argument("--salida")
    p = sub.add_parser("whisper")
    p.add_argument("video")
    p.add_argument("--desde")
    p.add_argument("--hasta")
    p.add_argument("--modelo", default="small")
    p.add_argument("--lang", default="es")
    p = sub.add_parser("juntar")
    p.add_argument("salida")
    p.add_argument("trozos", nargs="+", help="ARCHIVO@A-B (segundos del archivo)")
    p.add_argument("--cpu", action="store_true")
    p = sub.add_parser("cam")
    p.add_argument("archivo")
    p.add_argument("--streamer", required=True)
    p.add_argument("--facecam")
    p.add_argument("--desde")
    p.add_argument("--hasta")
    a = ap.parse_args()
    {"novedades": cmd_novedades, "texto": cmd_texto, "hoja": cmd_hoja, "whisper": cmd_whisper,
     "juntar": cmd_juntar, "cam": cmd_cam}[a.cmd](a)


if __name__ == "__main__":
    main()
