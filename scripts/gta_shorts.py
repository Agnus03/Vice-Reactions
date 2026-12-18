#!/usr/bin/env python3
"""gta-shorts: convierte un clip/VOD horizontal en un short 9:16 (facecam arriba, gameplay abajo).

Subcomandos:
  calibrate  Saca un PNG con los rectángulos de recorte dibujados para comprobar coordenadas.
  render     Genera el short final (recorte + apilado + 60 fps + volumen a −16 LUFS + censura + hook + subtítulos).

Ejemplos:
  python scripts/gta_shorts.py calibrate input/vod.mp4 --streamer elrubius --at 00:12:30
  python scripts/gta_shorts.py render input/vod.mp4 --streamer elrubius --start 00:12:30 --end 00:13:05 \
      --hook "EL NPC MÁS RARO DE GTA VI" --censor 12-15 --beep --subs --nvenc --queue
  # variantes A/B sutiles + datos para aprender (cada render se anota en aprendizaje/shorts.jsonl)
  python scripts/gta_shorts.py render input/clip.mp4 --streamer elrubius --start 8.2 --end 63.55 \
      --cold-open 44-46 --punch-in 44.5-46.5 --progress-bar --hook-type curiosidad --first-shot cara
"""
from __future__ import annotations

import argparse
import atexit
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")

ROOT = Path(__file__).resolve().parent.parent
STREAMERS = ROOT / "streamers.json"
# Todo va separado por autor: creadores/<streamer>/{fuentes/<id>, shorts, cola, publicados}
CREATORS = ROOT / "creadores"
AUTHOR_SUBDIRS = ("fuentes", "shorts", "cola", "publicados")


def autor_key(streamer: str | None) -> str:
    return (streamer or "_otros").strip().lower() or "_otros"


def autor_dir(streamer: str | None, sub: str | None = None, create: bool = True) -> Path:
    """creadores/<autor>[/<sub>]. sub: fuentes | shorts | cola | publicados."""
    d = CREATORS / autor_key(streamer)
    if create:
        for s in AUTHOR_SUBDIRS:
            (d / s).mkdir(parents=True, exist_ok=True)
    return d / sub if sub else d


def all_dirs(sub: str) -> list[Path]:
    """La subcarpeta <sub> de todos los autores (p. ej. todas las colas)."""
    return sorted(p for p in CREATORS.glob(f"*/{sub}") if p.is_dir())

W, H = 1080, 1920
TOP_H = 640            # facecam
BOT_H = H - TOP_H      # gameplay (1280)
REF_W, REF_H = 1920, 1080  # resolución de referencia de las coordenadas en streamers.json
FONT = "C\\:/Windows/Fonts/impact.ttf"
# −16 LUFS y techo del limitador a −2 dB (14 dic 2026; antes −14 y −3): los virales de referencia salen a −17,5 LUFS
# con picos a −1,9 dB. Así caben los gritos sin recortarlos (23 clips: 1,25 subidas fuertes cada 10 s de 1,42 del
# original; con −14 y −3, 1,01). El AAC añade hasta ~1 dB de sobrepico en explosiones y disparos.
TARGET_LUFS, TARGET_TP, TARGET_LRA = -16.0, -2.0, 11.0
LIMITER = round(10 ** (TARGET_TP / 20), 3)  # 0,794 = −2 dBFS, con sobremuestreo x4
# Volumen: ganancia FIJA hasta TARGET_LUFS + el limitador final, en vez de loudnorm (14 dic 2026). Nuestras fuentes
# llegan a ~−23 LUFS con picos a −4 dB: loudnorm no puede subirlas sin pasarse de pico, cambia solo a modo dinámico
# y aplasta gritos y golpes (DaniRep: 1,4 subidas fuertes cada 10 s en el original, 0,2 montado). Con la ganancia
# fija quedan casi todas (23 clips, aprendizaje/shorts_publicados.md). Las redes igualan el volumen al reproducir.
MAX_GAIN_DB = 20.0
AUDIO_NORM = "ganancia_fija"
# Variantes A/B (sutiles) y registro de rasgos de cada short para aprender cuando haya métricas.
PUNCH_ZOOM, PUNCH_RAMP = 1.12, 0.2   # --punch-in: zoom de la facecam y duración de la entrada/salida (s)
BAR_H, BAR_COLOR = 8, "0xFFD400"     # --progress-bar
LEARN_LOG = ROOT / "aprendizaje" / "shorts.jsonl"
HOOK_TYPES = ["pregunta", "curiosidad", "resultado", "pov", "llamada", "esto-pasa", "cita", "otro"]
FIRST_SHOTS = ["accion", "cara", "texto", "otro"]


# ---------------------------------------------------------------- utilidades
def need(tool: str) -> str:
    path = shutil.which(tool)
    if not path:
        sys.exit(f"[error] No encuentro '{tool}'. Instálalo (ver SKILLS_GTA6_SHORTS.md) y reabre la terminal.")
    return path


def run(cmd: list[str], cwd: Path | None = None, capture: bool = False) -> subprocess.CompletedProcess:
    print("» " + " ".join(cmd if len(" ".join(cmd)) < 400 else cmd[:6] + ["..."]))
    res = subprocess.run(cmd, cwd=cwd, text=True, encoding="utf-8", errors="replace",
                         capture_output=capture)
    if res.returncode != 0:
        if capture:
            sys.stderr.write(res.stderr[-3000:])
        sys.exit(f"[error] Falló: {cmd[0]} (código {res.returncode})")
    return res


_HWDEC: dict[str, list[str]] = {}
_NVENC: bool | None = None


def hw_in(ff: str, src: Path) -> list[str]:
    """Opciones de entrada para decodificar con la GPU (AV1/H.264 de YouTube en la RTX: libera la CPU).
    Se prueba una vez por fuente; si falla, se decodifica por CPU como siempre. GTA_NO_HWDEC=1 lo desactiva."""
    key = str(src)
    if key not in _HWDEC:
        _HWDEC[key] = []
        if os.environ.get("GTA_NO_HWDEC") != "1":
            for acc in ("cuda", "d3d11va"):
                r = subprocess.run([ff, "-v", "error", "-hwaccel", acc, "-t", "0.3", "-i", str(src),
                                    "-an", "-f", "null", "-"], capture_output=True, text=True, errors="replace")
                if r.returncode == 0 and "fail" not in r.stderr.lower():
                    _HWDEC[key] = ["-hwaccel", acc]
                    break
    return _HWDEC[key]


def nvenc_ok(ff: str) -> bool:
    """¿Funciona h264_nvenc? (comprobado con una codificación de prueba de 0,1 s)."""
    global _NVENC
    if _NVENC is None:
        r = subprocess.run([ff, "-v", "error", "-f", "lavfi", "-i", "color=s=256x256:d=0.1", "-c:v", "h264_nvenc",
                            "-f", "null", "-"], capture_output=True)
        _NVENC = r.returncode == 0
    return _NVENC


def cache_get(cache: Path | None, key: str):
    try:
        return json.loads(cache.read_text(encoding="utf-8")).get(key) if cache and cache.exists() else None
    except (OSError, ValueError):
        return None


def cache_put(cache: Path | None, key: str, value) -> None:
    if not cache:
        return
    try:
        data = json.loads(cache.read_text(encoding="utf-8")) if cache.exists() else {}
    except (OSError, ValueError):
        data = {}
    data[key] = value
    cache.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")


def tsec(value: str) -> float:
    """'90', '1:30', '00:01:30.5' -> segundos."""
    parts = [float(p) for p in str(value).split(":")]
    sec = 0.0
    for p in parts:
        sec = sec * 60 + p
    return sec


def probe(src: Path) -> dict:
    res = run([need("ffprobe"), "-v", "error", "-select_streams", "v:0",
               "-show_entries", "stream=width,height,r_frame_rate:format=duration",
               "-of", "json", str(src)], capture=True)
    data = json.loads(res.stdout)
    st = data["streams"][0]
    num, den = st["r_frame_rate"].split("/")
    return {"w": int(st["width"]), "h": int(st["height"]),
            "fps": float(num) / float(den or 1),
            "duration": float(data.get("format", {}).get("duration", 0) or 0)}


def check_audio(src: Path, hasta: float) -> None:
    """Para si el audio del tramo se acaba antes de lo que usa el short: yt-dlp a veces baja secciones con el audio
    cortado y el final salía mudo (tigre de Rubius, 9 dic; dani_infernus_p3_larga, 11 dic)."""
    res = run([need("ffprobe"), "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=duration",
               "-of", "csv=p=0", str(src)], capture=True)
    try:
        fin = float(res.stdout.strip().split()[0])
    except (ValueError, IndexError):
        return  # sin pista de audio o sin duración declarada: no se puede comprobar aquí
    if fin < hasta - 0.3:
        sys.exit(f"[error] El audio de {src.name} acaba en {fin:.1f} s y el short llega hasta {hasta:.1f} s: el final "
                 "saldría mudo. Vuelve a bajar el tramo o toma el audio de la previa (SKILLS_GTA6_SHORTS.md §3).")


def section_start(src: Path, nominal: float) -> float:
    """Segundo del vídeo original en el que empieza DE VERDAD una sección descargada.
    yt-dlp --download-sections corta en el fotograma clave anterior: con AV1/VP9 la sección empieza varios
    segundos antes de lo pedido (IlloJuan: −6,9 s y −9,9 s) y los subtítulos y los cortes elegidos con el VTT
    quedan desfasados. El final sí es exacto: si el archivo se llama sec_INICIO_FIN, inicio real = FIN − duración."""
    m = re.match(r"sec_(\d+)_(\d+)$", src.stem)
    if not m:
        return nominal
    real = int(m.group(2)) - probe(src)["duration"]
    if abs(real - nominal) > 0.3:
        print(f"[aviso] {src.name} empieza en {real:.2f} s, no en {nominal:g} s (fotograma clave): "
              f"uso {real:.2f} como --vtt-offset.")
        return real
    return nominal


def load_layout(streamer: str | None) -> tuple[dict, dict, str, dict]:
    """Devuelve (facecam, gameplay, handle, entrada completa del streamer)."""
    cfg = json.loads(STREAMERS.read_text(encoding="utf-8"))
    default = cfg["default"]
    entry = cfg.get((streamer or "").lower(), {}) if streamer else {}
    if streamer and not entry:
        print(f"[aviso] '{streamer}' no está en streamers.json; uso 'default'.")
    face = entry.get("facecam") or default["facecam"]
    game = entry.get("gameplay") or default["gameplay"]
    handle = entry.get("handle", streamer or "")
    if (streamer and entry and entry.get("layout", "stack") == "stack"
            and (not entry.get("facecam") or not entry.get("gameplay"))):
        print(f"[aviso] '{streamer}' sin calibrar: uso coordenadas 'default'. Ejecuta 'calibrate'.")
    return face, game, handle, entry


def even(n: float) -> int:
    return int(round(n / 2)) * 2


def scale_rect(r: dict, src: dict) -> dict:
    sx, sy = src["w"] / REF_W, src["h"] / REF_H
    return {k: int(round(r[k] * (sx if k in ("x", "w") else sy))) for k in ("x", "y", "w", "h")}


def crop_expr(r: dict) -> str:
    return f"crop={r['w']}:{r['h']}:{r['x']}:{r['y']}"


def fill(w: int, h: int) -> str:
    """Escala cubriendo el área y recorta el sobrante (sin bandas negras)."""
    return f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},setsar=1"


def cam_band(src: str, rect: dict, esc: float, tag: str) -> str:
    """Franja de la facecam (W×TOP_H) a partir de la etiqueta src. Con esc < 1 (--cam-escala o cam_escala en streamers.json)
    la cam ocupa solo ese ancho, limpia y enfocada, centrada sobre su propia copia desenfocada: las cams muy
    pequeñas en origen (Auron, ~300 px de ancho) se pixelan al estirarlas 3,6 veces (14 dic 2026)."""
    if esc >= 1:
        return f"[{src}]{crop_expr(rect)},{fill(W, TOP_H)}"
    w, h = even(W * esc), even(TOP_H * esc)
    return (f"[{src}]{crop_expr(rect)},hqdn3d=3:2:4:4,split=2[{tag}a][{tag}b];"
            f"[{tag}a]scale={W // 4}:{TOP_H // 4}:flags=bilinear,boxblur=10:2,scale={W}:{TOP_H}:flags=bilinear,"
            f"eq=brightness=-0.15,setsar=1[{tag}bg];"
            f"[{tag}b]{fill(w, h)},cas=0.5[{tag}fg];"
            f"[{tag}bg][{tag}fg]overlay={(W - w) // 2}:{(TOP_H - h) // 2}")


def parse_ranges(items: list[str]) -> list[tuple[float, float]]:
    out = []
    for it in items or []:
        a, b = it.split("-", 1)
        out.append((tsec(a), tsec(b)))
    return out


def enable_expr(ranges: list[tuple[float, float]]) -> str:
    return "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in ranges)


def merge_ranges(ranges: list[tuple[float, float]]) -> list[tuple[float, float]]:
    out: list[tuple[float, float]] = []
    for a0, b0 in sorted(ranges):
        if out and a0 <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b0))
        else:
            out.append((a0, b0))
    return out


def cold_pieces(story: list[tuple[float, float]], cold: tuple[float, float]
                ) -> tuple[list[tuple[float, float, float]], list[tuple[float, float]]]:
    """La "historia" es la línea de tiempo de siempre (el clip, o el clip ya recortado con --keep); el cold
    open repite delante un tramo suyo. Devuelve (trozos, sin_cubrir): cada trozo (inicio, fin, desplazamiento)
    dice que el instante t de la historia en [inicio, fin) se ve también en t + desplazamiento del short;
    sin_cubrir son las partes del cold open (tiempos del clip) que no salen en la historia."""
    a, b = cold
    out, cum, todo = [], 0.0, [(a, b)]
    for a0, b0 in story:
        rest = []
        for u0, u1 in todo:
            c0, c1 = max(a0, u0), min(b0, u1)
            if c0 < c1:  # si la historia repite ese momento, se copia solo su primera aparición
                out.append((cum + c0 - a0, cum + c1 - a0, a0 - a - cum))
                rest += [r for r in ((u0, c0), (c1, u1)) if r[1] - r[0] > 1e-6]
            else:
                rest.append((u0, u1))
        todo = rest
        cum += b0 - a0
    return out, todo


def to_final(ranges: list[tuple[float, float]], lead: float,
             pieces: list[tuple[float, float, float]]) -> list[tuple[float, float]]:
    """Tramos de la historia -> línea de tiempo del short con cold open: se retrasan lo que dura el cold
    open (lead) y, si caen en el tramo que se repite delante, se copian también ahí."""
    if not lead:
        return ranges
    out = [(a0 + lead, b0 + lead) for a0, b0 in ranges]
    for a0, b0 in ranges:
        for s0, s1, off in pieces:
            o0, o1 = max(a0, s0), min(b0, s1)
            if o0 < o1:
                out.append((o0 + off, o1 + off))
    return merge_ranges(out)


def punch_expr(ranges: list[tuple[float, float]]) -> str:
    """Factor de zoom por fotograma: 1 fuera de los tramos y PUNCH_ZOOM dentro, con entrada y salida suaves
    (smoothstep) de PUNCH_RAMP s."""
    env = [f"clip(min((t-{a0:.3f})/{PUNCH_RAMP},({b0:.3f}-t)/{PUNCH_RAMP}),0,1)" for a0, b0 in ranges]
    e = env[0]
    for x in env[1:]:
        e = f"max({e},{x})"
    return f"st(0,{e});1+{PUNCH_ZOOM - 1:.3f}*ld(0)*ld(0)*(3-2*ld(0))"


def rel_path(p: str | Path) -> str:
    p = Path(p).resolve()
    try:
        return p.relative_to(ROOT).as_posix()
    except ValueError:
        return str(p)


def hook_lines(s: str, max_one_line: int = 28) -> list[str]:
    """Parte el gancho en 2 líneas (por el espacio más cercano al centro) si es largo."""
    s = " ".join(s.split())
    if len(s) <= max_one_line or " " not in s:
        return [s]
    # "PLANTEAMIENTO… Y REMATE": se parte tras los puntos suspensivos si las dos mitades caben (no "… Y" / "VIAJA…")
    k = s.find("… ")
    if k > 0 and k + 1 <= max_one_line and len(s) - k - 2 <= max_one_line:
        return [s[:k + 1], s[k + 2:]]
    spaces = [i for i, c in enumerate(s) if c == " "]
    i = min(spaces, key=lambda i: abs(i - len(s) // 2))
    return [s[:i], s[i + 1:]]


def ff_text(s: str) -> str:
    """Escapa texto para drawtext."""
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


# ---------------------------------------------------------------- facecam / layouts
def blur_branch(inp: str, out: str, info: dict, zoom: float, blur_en: str | None,
                tag: str) -> tuple[list[str], int, int]:
    """Gameplay centrado (recorte central según zoom) sobre fondo desenfocado. Devuelve (filtros, y0, alto)."""
    cw = min(info["w"], even(info["w"] / zoom))
    ch = info["h"]
    gh = min(H, even(W * ch / cw))
    y0 = (H - gh) // 2
    fl = [f"[{inp}]split=2[{tag}a][{tag}b]",
          f"[{tag}a]scale=-2:{H // 4},crop={W // 4}:{H // 4},boxblur=12:2,"
          f"scale={W}:{H}:flags=bilinear,eq=brightness=-0.15:saturation=1.2,setsar=1[{tag}bg]",
          f"[{tag}b]crop={cw}:{ch}:{(info['w'] - cw) // 2}:0,scale={W}:{gh}:flags=lanczos,setsar=1"
          + (f",boxblur=40:5:enable='{blur_en}'" if blur_en else "") + f"[{tag}fg]",
          f"[{tag}bg][{tag}fg]overlay=0:{y0}[{out}]"]
    return fl, y0, gh


def detect_nocam(ff: str, src: Path, ss: float, dur: float, f: dict, fps: int,
                 cache: Path | None = None, key: str = "", ref_src: Path | None = None,
                 umbral: float | None = None) -> list[tuple[float, float]]:
    """Tramos (relativos al clip) en los que la facecam NO está en su sitio: planos del editor sin cam,
    cam ampliada, notificaciones a pantalla completa... Compara cada fotograma de la zona de la cam
    con la mediana (el fondo de la habitación del streamer es casi fijo). Con ref_src, la mediana sale del
    archivo de origen entero: en las recopilaciones editadas la cam ampliada puede ocupar medio clip y la
    mediana del clip solo ya no es la cam en su sitio (Paconi Ediciones, 10 dic)."""
    import numpy as np  # type: ignore
    if key and (hit := cache_get(cache, key)) is not None:
        print("[info] Planos sin facecam: reutilizo el análisis guardado (cache.json).")
        return [tuple(x) for x in hit]
    fps = min(fps, 20)  # 50 ms de precisión basta para marcar planos; 3× menos fotogramas que analizar

    def frames(path: Path, rate: float, a0: float | None = None, d0: float | None = None):
        vf = f"fps={rate},{crop_expr(f)},scale=32:20:flags=area,format=rgb24"
        win = ["-ss", f"{a0:.3f}", "-t", f"{d0:.3f}"] if a0 is not None else []
        res = subprocess.run([ff, "-v", "error", *hw_in(ff, path), *win, "-i", str(path),
                              "-vf", vf, "-f", "rawvideo", "-"], capture_output=True)
        if res.returncode != 0 or not res.stdout:
            return None
        return np.frombuffer(res.stdout, np.uint8).reshape(-1, 20, 32, 3).astype(np.float32)

    d = frames(src, fps, ss, dur)
    if d is None:
        print("[aviso] No pude analizar la facecam; sigo sin detección.")
        return []
    ref, thr = np.median(d, axis=0), None
    if ref_src is not None:
        r = frames(ref_src, 4)
        if r is not None and len(r) > len(d) // fps:  # el origen es más largo que el clip: mediana más fiable
            ref = np.median(r, axis=0)
            thr = max(25.0, 4 * float(np.median(np.abs(r - ref).mean(axis=(1, 2, 3)))))
    err = np.abs(d - ref).mean(axis=(1, 2, 3))
    if umbral:  # --cam-umbral: cam ampliada con colores parecidos a la normal (Paconi: 30)
        thr = umbral
    bad = err > (thr if thr is not None else max(25.0, 4 * float(np.median(err))))
    if thr is None and bad.mean() > 0.6:  # con la referencia del origen entero, un clip casi todo sin cam es válido
        print("[aviso] La facecam casi nunca coincide con la calibración: revisa streamers.json. Sin detección.")
        return []
    # tramos de fotogramas consecutivos; se unen huecos cortos y se ignoran destellos
    min_len, gap = int(0.15 * fps), int(0.15 * fps)
    segs, i, n = [], 0, len(bad)
    while i < n:
        if bad[i]:
            j = i
            while j + 1 < n and bad[j + 1]:
                j += 1
            if segs and i - segs[-1][1] <= gap:
                segs[-1][1] = j
            else:
                segs.append([i, j])
            i = j + 1
        else:
            i += 1
    half = 0.5 / fps
    out = [(max(0.0, s / fps - half), (e + 1) / fps - half) for s, e in segs if e - s + 1 >= min_len]
    if key:
        cache_put(cache, key, out)
    if out:
        print("[info] Planos sin facecam (se muestran completos sobre fondo desenfocado): "
              + ", ".join(f"{s:.2f}–{e:.2f}s" for s, e in out))
    return out


# ---------------------------------------------------------------- subtítulos
SWEAR_ROOTS = ("jod", "jód", "cojon", "cojón", "puta", "puto", "mierd", "hostia", "ostia", "coño", "gilipoll",
               "cabron", "cabrón", "polla", "follar", "follan", "verga", "pendej", "chinga", "culero", "maric")
VOWELS = "aeiouáéíóúAEIOUÁÉÍÓÚ"


def mask_word(word: str) -> str:
    """'joder' -> 'j*der'. Los tacos escritos en pantalla penalizan el alcance y la monetización."""
    core = word.lstrip("¿¡\"'(")
    if not core.lower().startswith(SWEAR_ROOTS):
        return word
    pre = word[: len(word) - len(core)]
    for i, ch in enumerate(core[1:], start=1):
        if ch in VOWELS:
            return pre + core[:i] + "*" + core[i + 1:]
    return word


Word = tuple  # (inicio, fin, texto) en segundos relativos al clip final


def whisper_words(clip: Path, model: str, lang: str, prompt: str | None = None) -> list[Word] | None:
    try:
        from faster_whisper import WhisperModel  # type: ignore
    except ImportError:
        print("[aviso] faster-whisper no instalado (pip install faster-whisper). Sigo sin subtítulos.")
        return None
    # Leer el WAV (16 kHz mono s16) a mano: el decodificador de faster-whisper (PyAV) choca con PyAV ≥19.
    import wave
    import numpy as np  # type: ignore
    with wave.open(str(clip), "rb") as wf:
        audio = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0

    words = None
    # GPU primero; si faltan las DLL de CUDA (cuBLAS/cuDNN) el fallo llega al transcribir, así que se reintenta en CPU.
    for device, ctype in (("cuda", "float16"), ("cpu", "int8")):
        try:
            wm = WhisperModel(model, device=device, compute_type=ctype)
            segments, _ = wm.transcribe(audio, language=lang, word_timestamps=True, vad_filter=True,
                                        initial_prompt=prompt or None)
            words = [w for seg in segments for w in (seg.words or [])]
            print(f"[info] Transcripción con {device}.")
            break
        except Exception as e:  # noqa: BLE001
            print(f"[aviso] Whisper en {device} falló ({str(e)[:120]}).")
    if words is None:
        return None
    return [(w.start, w.end, w.word.strip()) for w in words if w.word.strip()]


def vtt_words(vtt: Path, file_offset: float, clip_start: float, clip_dur: float,
              keep: list[tuple[float, float]] | None = None) -> list[Word]:
    """Palabras con tiempo de los subtítulos automáticos de YouTube (.vtt con etiquetas <c>).
    file_offset = segundo del vídeo original en el que empieza el archivo de entrada (sección descargada).
    Con --keep, los tiempos se reasignan a la línea de tiempo ya recortada."""
    txt = vtt.read_text(encoding="utf-8")

    def sec(s: str) -> float:
        h, m, r = s.split(":")
        return int(h) * 3600 + int(m) * 60 + float(r)

    raw: list[tuple[float, str]] = []
    for block in re.split(r"\n\n+", txt):
        m = re.search(r"(\d+:\d+:\d+\.\d+) --> ", block)
        if not m:
            continue
        for ln in block.split("\n")[1:]:
            if "<c>" not in ln and not re.search(r"<\d+:\d+:\d+\.\d+>", ln):
                continue  # las líneas sin etiquetas son repeticiones del rótulo anterior
            cur = sec(m.group(1))
            for p in re.split(r"(<\d+:\d+:\d+\.\d+>)", ln):
                mm = re.match(r"<(\d+:\d+:\d+\.\d+)>", p)
                if mm:
                    cur = sec(mm.group(1))
                    continue
                for w in re.sub(r"</?c[^>]*>", "", p).replace("&nbsp;", " ").replace("[ __ ]", "***").split():
                    if w.startswith("[") and w.endswith("]"):
                        continue  # [música], [risas], [aplausos]
                    raw.append((cur, w))
    segs = keep or [(0.0, clip_dur)]
    pts = [(t - file_offset - clip_start, w) for t, w in raw]
    out: list[Word] = []
    cum = 0.0
    # Tramo a tramo y en el orden dado (pueden ir desordenados): una palabra que cae en varios tramos
    # (tramos repetidos) sale una vez en cada uno, y la lista queda en el orden del short final.
    for a0, b0 in segs:
        for i, (r, w) in enumerate(pts):
            if a0 <= r < b0:
                nxt = pts[i + 1][0] if i + 1 < len(pts) else r + 0.5
                s = cum + (r - a0)
                e = cum + (min(nxt, r + 0.8, b0) - a0)
                out.append((s, max(e, s + 0.12), w))
        cum += b0 - a0
    return out


def make_ass(words: list[Word], ass_path: Path, sub_y: int, mask: bool = True,
             cuts: list[float] | None = None) -> bool:
    def ts(t: float) -> str:
        h, m = int(t // 3600), int(t % 3600 // 60)
        return f"{h}:{m:02d}:{t % 60:05.2f}"

    # Líneas de hasta 3 palabras; se corta también en signos de puntuación, en pausas de más de 0,6 s y en
    # los saltos de --keep (cuts): una línea nunca junta palabras de dos momentos distintos del clip.
    lines, chunk = [], []
    for i, w in enumerate(words):
        chunk.append(w)
        gap = words[i + 1][0] - w[1] if i + 1 < len(words) else 9
        jump = i + 1 < len(words) and any(w[0] < c <= words[i + 1][0] for c in cuts or [])
        if len(chunk) >= 3 or w[2].endswith((".", "?", "!", ",")) or gap > 0.6 or jump:
            lines.append(chunk)
            chunk = []
    if chunk:
        lines.append(chunk)

    # Subtítulo grande con borde grueso y la palabra activa en amarillo; la altura (sub_y) la decide el layout.
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Impact,88,&H00FFFFFF,&H0000FFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,7,3,5,60,60,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    for li, ln in enumerate(lines):
        start, end = ln[0][0], ln[-1][1]
        if li + 1 < len(lines):  # nunca dos líneas a la vez en pantalla
            end = min(end, lines[li + 1][0][0] - 0.01)
        if end - start < 0.08:
            end = start + 0.08
        text = ""
        for s, e, w in ln:
            dur = max(1, int((e - s) * 100))
            word = mask_word(w) if mask else w
            text += f"{{\\k{dur}}}{word.upper()} "
        events.append(f"Dialogue: 0,{ts(start)},{ts(end)},Cap,,0,0,0,,{{\\pos({W // 2},{sub_y})}}{text.strip()}")
    ass_path.write_text(header + "\n".join(events) + "\n", encoding="utf-8-sig")
    return bool(events)


def ass_to_final(src: Path, dst: Path, lead: float, pieces: list[tuple[float, float, float]]) -> None:
    """Pasa un .ass de la historia a la línea de tiempo del short con cold open: todo se retrasa `lead` s y
    las líneas que caen en el tramo repetido se copian también delante (cortadas por palabras según el
    karaoke). Así el mismo .ass corregido sirve con y sin cold open."""
    def sec(s: str) -> float:
        h, m, r = s.strip().split(":")
        return int(h) * 3600 + int(m) * 60 + float(r)

    def ts(t: float) -> str:
        h, m = int(t // 3600), int(t % 3600 // 60)
        return f"{h}:{m:02d}:{t % 60:05.2f}"

    dia = re.compile(r"(Dialogue:[^,]*),([^,]*),([^,]*),((?:[^,]*,){6})(.*)$")
    tok = re.compile(r"\{\\k(\d+)\}([^{]*)")
    lines = src.read_text(encoding="utf-8-sig").split("\n")
    first: list[str] = []
    for ln in lines:
        m = dia.match(ln)
        if not m:
            continue
        pre, s, e, mid, text = m.group(1), sec(m.group(2)), sec(m.group(3)), m.group(4), m.group(5)
        for s0, s1, off in pieces:
            if e <= s0 or s >= s1:
                continue
            cut = text.find("{\\k")
            if cut < 0:  # línea sin karaoke: entera, recortada al tramo
                a0, body = max(s, s0), text
            else:
                t, kept = s, []
                for k, w in tok.findall(text[cut:]):
                    if s0 <= t < s1:
                        kept.append((t, k, w))
                    t += int(k) / 100
                if not kept:
                    continue
                a0 = kept[0][0]
                body = text[:cut] + "".join(f"{{\\k{k}}}{w}" for _, k, w in kept).rstrip()
            b0 = min(e, s1)
            if b0 - a0 >= 0.05:
                first.append(f"{pre},{ts(a0 + off)},{ts(b0 + off)},{mid}{body}")
    out, done = [], False
    for ln in lines:
        m = dia.match(ln)
        if m:
            if not done:
                out += first
                done = True
            ln = f"{m.group(1)},{ts(sec(m.group(2)) + lead)},{ts(sec(m.group(3)) + lead)},{m.group(4)}{m.group(5)}"
        out.append(ln)
    dst.write_text("\n".join(out), encoding="utf-8-sig")


STICKER = 380  # px del recorte redondo (con el borde blanco) de --imagen


def make_sticker(ff: str, src: Path, out: Path) -> Path:
    """Foto → "pegatina" de meme: recorte cuadrado al centro, círculo, borde blanco y un poco girada."""
    r, ph = STICKER // 2, STICKER - 36
    g = (f"[0:v]crop='min(iw,ih)':'min(iw,ih)',scale={ph}:{ph}:flags=lanczos,format=rgba,"
         f"geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*lt(hypot(X-{ph / 2},Y-{ph / 2}),{ph / 2 - 1})'[ph];"
         f"color=white:s={STICKER}x{STICKER},format=rgba,"
         f"geq=r=255:g=255:b=255:a='255*lt(hypot(X-{r},Y-{r}),{r - 1})'[ring];"
         f"[ring][ph]overlay=18:18,rotate=-0.08:c=none:ow=rotw(0.08):oh=roth(0.08)")
    run([ff, "-y", "-v", "error", "-i", str(src), "-filter_complex", g, "-frames:v", "1", str(out)])
    return out


def build_keep(ff: str, src: Path, ss: float, keep: list[tuple[float, float]], tmp: Path, nvenc: bool) -> Path:
    """Cortes en salto: une los tramos de --keep (relativos al inicio del clip) EN EL ORDEN DADO en un
    intermedio de alta calidad, que pasa a ser la fuente del render. Cada tramo es una entrada propia
    (-ss/-t), así que pueden ir desordenados o repetirse (cold open) sin que ffmpeg tenga que guardar en
    memoria los fotogramas de los tramos que aún no tocan."""
    n = len(keep)
    ins: list[str] = []
    for a0, b0 in keep:
        ins += [*hw_in(ff, src), "-ss", f"{ss + a0:.3f}", "-t", f"{b0 - a0:.3f}", "-i", str(src)]
    # 40 ms de fundido de audio en cada borde: el corte en salto no da "clic" y suena natural.
    fd = 0.04
    graph = ";".join(f"[{i}:v]setpts=PTS-STARTPTS[v{i}];[{i}:a]asetpts=PTS-STARTPTS,"
                     f"afade=t=in:st=0:d={fd},afade=t=out:st={max(0.0, b0 - a0 - fd):.3f}:d={fd}[a{i}]"
                     for i, (a0, b0) in enumerate(keep)) \
        + ";" + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
    # intermedio: calidad alta pero no casi sin pérdida (cq 12 eran ~38 Mbps en %TEMP%)
    venc = (["-c:v", "h264_nvenc", "-preset", "p5", "-rc", "vbr", "-cq", "16", "-b:v", "0"] if nvenc
            else ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16"])
    out = tmp / "keep.mkv"
    run([ff, "-y", "-v", "error", *ins,
         "-filter_complex", graph, "-map", "[v]", "-map", "[a]", *venc, "-c:a", "pcm_s16le", str(out)])
    print(f"[info] Montaje: {n} tramos en este orden ({', '.join(f'{a0:g}–{b0:g}' for a0, b0 in keep)}), "
          f"{sum(b - a0 for a0, b in keep):.1f}s en total.")
    return out


# ---------------------------------------------------------------- comandos
def cmd_fix_subs(a: argparse.Namespace) -> None:
    """Corrige frases en un .ass generado: "TEXTO MAL=TEXTO BIEN". Busca la secuencia de palabras aunque
    esté repartida entre varias líneas y reparte los tiempos del karaoke entre las palabras nuevas."""
    p = Path(a.ass)
    lines = p.read_text(encoding="utf-8-sig").split("\n")
    tok = re.compile(r"\{\\k(\d+)\}([^{]*)")
    events = {}  # índice de línea -> (prefijo hasta {\pos..}, [[k, palabra], ...])
    flat = []    # (índice de línea, posición en la lista)
    for i, ln in enumerate(lines):
        if not ln.startswith("Dialogue:") or "{\\k" not in ln:
            continue
        cut = ln.index("{\\k")
        words = [[int(k), w.strip()] for k, w in tok.findall(ln[cut:]) if w.strip()]
        events[i] = (ln[:cut], words)
        flat += [(i, j) for j in range(len(words))]
    norm = lambda s: s.upper().strip()
    for pair in a.fixes:
        if "=" not in pair:
            sys.exit(f"[error] Formato: \"TEXTO MAL=TEXTO BIEN\" (recibido: {pair})")
        old, new = (s.split() for s in pair.split("=", 1))
        olds = [norm(w) for w in old]
        found = False
        for s in range(len(flat) - len(olds) + 1):
            seg = flat[s:s + len(olds)]
            if [norm(events[i][1][j][1]) for i, j in seg] != olds:
                continue
            total = sum(events[i][1][j][0] for i, j in seg)
            # cada palabra nueva va a la línea de la palabra vieja "equivalente"; tiempos repartidos
            slots = {}
            for n_i, w in enumerate(new):
                i, j = seg[min(n_i * len(seg) // max(1, len(new)), len(seg) - 1)]
                slots.setdefault((i, j), []).append(w.upper())
            for i, j in sorted(seg, reverse=True):
                ws = slots.get((i, j), [])
                k = max(1, total // max(1, len(new)))
                events[i][1][j:j + 1] = [[k, w] for w in ws]
            found = True
            print(f"[ok] {' '.join(old)} -> {' '.join(new)}")
            break
        if not found:
            print(f"[aviso] No encontré: {' '.join(old)}")
        flat = [(i, j) for i in sorted(events) for j in range(len(events[i][1]))]
    out = []
    for i, ln in enumerate(lines):
        if i in events:
            prefix, words = events[i]
            if not words:
                continue  # línea vacía tras la corrección
            ln = prefix + " ".join(f"{{\\k{k}}}{w}" for k, w in words)
        out.append(ln)
    p.write_text("\n".join(out), encoding="utf-8-sig")


def cmd_calibrate(a: argparse.Namespace) -> None:
    src = Path(a.input)
    info = probe(src)
    face, game, _, _ = load_layout(a.streamer)
    f, g = scale_rect(face, info), scale_rect(game, info)
    out = autor_dir(a.streamer) / f"calibrate_{a.streamer or 'default'}.png"
    vf = (f"drawbox=x={f['x']}:y={f['y']}:w={f['w']}:h={f['h']}:color=red@0.9:t=6,"
          f"drawbox=x={g['x']}:y={g['y']}:w={g['w']}:h={g['h']}:color=lime@0.9:t=6,"
          f"drawtext=fontfile='{FONT}':text='ROJO=facecam  VERDE=gameplay  ({info['w']}x{info['h']})':"
          f"x=20:y=20:fontsize=40:fontcolor=white:borderw=3")
    run([need("ffmpeg"), "-y", "-v", "error", "-ss", str(tsec(a.at)), "-i", str(src),
         "-frames:v", "1", "-vf", vf, str(out)])
    print(f"[ok] {out}\n  Ajusta 'facecam'/'gameplay' de '{a.streamer or 'default'}' en streamers.json "
          f"(coordenadas sobre {REF_W}x{REF_H}) y repite hasta que encajen.")
    print(f"  Proporción ideal: facecam {W}:{TOP_H} (≈1.69), gameplay {W}:{BOT_H} (≈0.84).")


def gain_to_target(meas: dict) -> float:
    """dB que faltan hasta TARGET_LUFS según la medida de loudnorm (0 si es silencio o no se pudo medir)."""
    try:
        i = float(meas["input_i"])
    except (KeyError, TypeError, ValueError):
        return 0.0
    if not math.isfinite(i) or i < -70:
        return 0.0
    return max(-MAX_GAIN_DB, min(MAX_GAIN_DB, TARGET_LUFS - i))


def loudnorm_measure(ff: str, src: Path, ss: float, dur: float, af_pre: str,
                     cache: Path | None = None, key: str = "") -> dict:
    af = (af_pre + "," if af_pre else "") + \
        f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA={TARGET_LRA}:print_format=json"
    ck = f"{key}|{af}" if key else ""
    if ck and (hit := cache_get(cache, ck)) is not None:
        return hit
    res = run([ff, "-hide_banner", "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", str(src),
               "-vn", "-af", af, "-f", "null", "-"], capture=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", res.stderr, re.S)
    if not m:
        sys.exit("[error] No pude medir la sonoridad.")
    meas = json.loads(m.group(0))
    if ck:
        cache_put(cache, ck, meas)
    return meas


def log_short(rec: dict) -> None:
    """Upsert por 'name' en aprendizaje/shorts.jsonl: una línea JSON por short y nunca dos con el mismo
    nombre. Si la línea ya existía se conservan los campos que se le hayan añadido después (p. ej. métricas)."""
    LEARN_LOG.parent.mkdir(parents=True, exist_ok=True)
    lock = LEARN_LOG.with_name(LEARN_LOG.name + ".lock")
    got = False
    for _ in range(100):  # otro render puede estar escribiendo a la vez: espera hasta ~10 s
        try:
            os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            got = True
            break
        except FileExistsError:
            try:
                if time.time() - lock.stat().st_mtime > 60:  # cerrojo huérfano de un proceso que murió
                    lock.unlink()
                    continue
            except OSError:
                pass
            time.sleep(0.1)
    try:
        rows: list = []
        if LEARN_LOG.exists():
            for ln in LEARN_LOG.read_text(encoding="utf-8-sig").splitlines():
                if ln.strip():
                    try:
                        rows.append(json.loads(ln))
                    except json.JSONDecodeError:
                        rows.append(ln)  # línea rota: se conserva tal cual
        same = [i for i, r in enumerate(rows) if isinstance(r, dict) and r.get("name") == rec["name"]]
        if same:
            merged: dict = {}
            for i in same:
                merged.update(rows[i])
            merged.update(rec)
            rows[same[0]] = merged
            rows = [r for i, r in enumerate(rows) if i not in same[1:]]
        else:
            rows.append(rec)
        tmpf = LEARN_LOG.with_name(LEARN_LOG.name + ".tmp")
        tmpf.write_text("".join((json.dumps(r, ensure_ascii=False) if isinstance(r, dict) else r) + "\n"
                                for r in rows), encoding="utf-8")
        for k in range(20):  # OneDrive puede tener el archivo abierto un instante
            try:
                os.replace(tmpf, LEARN_LOG)
                break
            except PermissionError:
                if k == 19:
                    raise
                time.sleep(0.25)
    finally:
        if got:
            lock.unlink(missing_ok=True)


def cmd_render(a: argparse.Namespace) -> None:
    ff = need("ffmpeg")
    src = Path(a.input)
    info = probe(src)
    # GPU por defecto (NVENC); --cpu fuerza libx264. --nvenc se mantiene por compatibilidad con las recetas.
    a.nvenc = not a.cpu and nvenc_ok(ff)
    if not a.cpu and not a.nvenc:
        print("[aviso] NVENC no disponible: codifico con la CPU (libx264).")
    # Caché de análisis por fuente (planos sin cam, sonoridad): un re-render no vuelve a decodificarlo.
    st = Path(a.input).stat()
    cache_file = Path(a.input).resolve().parent / "cache.json"
    src_key = f"{Path(a.input).name}|{st.st_size}|{int(st.st_mtime)}"
    ss = ss0 = tsec(a.start)
    dur = tsec(a.end) - ss if a.end else tsec(a.duration)
    if dur <= 0:
        sys.exit("[error] Duración no válida.")
    clip_dur = dur
    keep = parse_ranges(a.keep)
    # Cold open: el short arranca con el remate (un tramo del clip que también sale en la historia) y luego
    # sigue la línea de tiempo normal. --censor/--mute/--music/--punch-in y el .ass se siguen dando en la
    # línea de tiempo de la historia (sin el cold open): se retrasan y se repiten en el cold open solos.
    cold, pieces, lead = None, [], 0.0
    if a.cold_open:
        try:
            (cold,) = parse_ranges([a.cold_open])
        except ValueError:
            sys.exit(f"[error] --cold-open: usa INICIO-FIN en segundos del clip (p.ej. 44.5-46.5), no '{a.cold_open}'.")
        pieces, missing = cold_pieces(keep or [(0.0, clip_dur)], cold)
        if cold[0] < 0 or cold[1] <= cold[0] or sum(u1 - u0 for u0, u1 in missing) > 0.05:
            sys.exit(f"[error] --cold-open {a.cold_open}: tiene que ser un tramo que también salga en la historia "
                     "(dentro del clip y, con --keep, dentro de los tramos conservados).")
        lead = cold[1] - cold[0]
        if not 1.0 <= lead <= 3.0:
            print(f"[aviso] Cold open de {lead:.1f}s: lo recomendable es 1–3 s (solo el remate).")
    tmp = Path(tempfile.mkdtemp(prefix="gtashorts_"))
    atexit.register(shutil.rmtree, tmp, True)  # también si el render falla (antes quedaba el keep.mkv)
    segs = [cold] + (keep or [(0.0, clip_dur)]) if cold else keep
    ana_key = hashlib.sha1(f"{src_key}|{ss0:.3f}|{clip_dur:.3f}|{segs}".encode()).hexdigest()[:16]
    check_audio(src, ss0 + (max(b for _, b in segs) if segs else clip_dur))
    src_orig = src  # archivo de origen entero: referencia de la cam en su sitio (detect_nocam)
    if segs:
        src = build_keep(ff, src, ss, segs, tmp, a.nvenc)
        info = probe(src)
        ss, dur = 0.0, sum(b - a0 for a0, b in segs)
    # No hay duración "ideal": manda la historia. Límites de las plataformas:
    if dur > 180:
        sys.exit("[error] Más de 3 min: YouTube Shorts no lo acepta e Instagram no lo recomienda a no seguidores. "
                 "Divide la historia en partes (--part/--parts).")
    if a.larga:  # versión para TikTok: solo paga vídeos de más de 1 min (Creator Rewards)
        if dur <= 60:
            print(f"[aviso] Versión larga de {dur:.0f}s: TikTok solo paga vídeos de MÁS de 60 s. Alarga sin relleno o "
                  "no hagas versión larga.")
        elif dur > 90:
            print(f"[aviso] Versión larga de {dur:.0f}s: en TikTok los de 61–90 s rinden igual que los cortos; "
                  "por encima, sin datos. Mejor 61–75 s.")
    elif dur > 60:
        print(f"[aviso] {dur:.0f}s: en YouTube, un Short de más de 1 min con una reclamación de Content ID se "
              "bloquea en todo el mundo, y los de 61–90 s rinden 0,3 veces la mediana de su canal (estudio 9 dic). "
              "Deja esta en ≤45–60 s y haz la de TikTok con --larga.")
    elif dur > 45:
        print(f"[info] {dur:.0f}s: en YouTube rinden más los de ≤45 s (mejor 10–35 s).")

    face, game, handle, entry = load_layout(a.streamer)
    if a.facecam:  # la cam cambia de sitio en algunos directos (p. ej. arriba en las cinemáticas)
        if "," in a.facecam:
            face = dict(zip("xywh", (int(v) for v in a.facecam.split(","))))
        elif a.facecam in entry.get("facecams", {}):
            face = entry["facecams"][a.facecam]
        else:
            sys.exit(f"[error] --facecam {a.facecam}: usa X,Y,W,H o un nombre de 'facecams' en streamers.json "
                     f"({', '.join(entry.get('facecams', {})) or 'ninguno'}).")
    if a.game:
        game = dict(zip("xywh", (int(v) for v in a.game.split(","))))
    f, g = scale_rect(face, info), scale_rect(game, info)
    layout = a.layout or entry.get("layout") or "stack"
    zoom = a.zoom or entry.get("zoom") or 1.0

    # FPS: 60 si la fuente lo tiene (o si se pide interpolar); si no, se respeta la nativa.
    if info["fps"] >= 59:
        fps_f, out_fps = "fps=60", 60
    elif a.interp:
        fps_f, out_fps = "minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:vsbmc=1", 60
    else:
        out_fps = round(info["fps"]) or 30
        fps_f = f"fps={out_fps}"
        print(f"[aviso] Fuente a {info['fps']:.2f} fps: salida a {out_fps} fps (usa --interp para forzar 60).")
    # Con -hwaccel los fotogramas llegan en NV12 (croma intercalado) y boxblur lo trata como planar:
    # media imagen verde en los fondos desenfocados y en la censura. Se pasa a yuv420p nada más decodificar.
    fps_f += ",format=yuv420p"

    censor = to_final(parse_ranges(a.censor), lead, pieces)
    mute = to_final(parse_ranges(a.mute), lead, pieces)
    punch_story = parse_ranges(a.punch_in)
    if any(b0 <= a0 for a0, b0 in punch_story):
        sys.exit("[error] --punch-in: cada tramo es INICIO-FIN con FIN mayor que INICIO (p.ej. 44.5-46.5).")
    if punch_story and layout != "stack":
        print("[aviso] --punch-in solo se aplica al layout stack (zoom a la facecam); lo ignoro.")
        punch_story = []
    punch = to_final(punch_story, lead, pieces)

    # --------- vídeo
    blur_en = enable_expr(censor) if (censor and a.censor_area == "gameplay") else None
    if layout == "stack":
        # facecam arriba (1080x640) + gameplay abajo (1080x1280)
        game_y0, game_h = TOP_H, BOT_H
        hook_y, sub_y = TOP_H + 60, TOP_H + 420
        nocam = detect_nocam(ff, src, ss, dur, f, out_fps, cache_file,
                             f"nocam2|{ana_key}|{f}|{a.cam_umbral}", ref_src=src_orig,
                             umbral=a.cam_umbral) if a.auto_cam else []
        # --cam-tramo: en esos tramos la cam está en otro sitio (el streamer la movió); no son planos sin cam.
        alt = []
        for spec in a.cam_tramo:
            if "=" not in spec:
                sys.exit(f"[error] --cam-tramo {spec}: usa NOMBRE=INICIO-FIN[,INICIO-FIN] (o X,Y,W,H=…)")
            pos, rng = spec.split("=", 1)
            rect = (dict(zip("xywh", (int(v) for v in pos.split(",")))) if "," in pos
                    else entry.get("facecams", {}).get(pos))
            if not rect:
                sys.exit(f"[error] --cam-tramo: no hay facecam '{pos}' en streamers.json")
            alt.append((scale_rect(rect, info), to_final(parse_ranges(rng.split(",")), lead, pieces)))
        if alt and nocam:
            cut = [r for _, rs in alt for r in rs]
            nocam = [(x0, x1) for x0, x1 in nocam if not any(min(x1, b1) - max(x0, a1) > 0 for a1, b1 in cut)]
        # --completo: planos que la detección no ve (cam ampliada por el editor con colores parecidos a la normal)
        nocam = sorted(nocam + to_final(parse_ranges(a.completo), lead, pieces))
        cam_esc = float(a.cam_escala or entry.get("cam_escala") or 1)
        top = cam_band("a", f, cam_esc, "cb")
        if punch:
            # Punch-in: zoom por fotograma a la facecam (escala a 1080·z y recorta el centro a 1080x640).
            # x/y se calculan con t: crop no actualiza iw/ih cuando el tamaño cambia de un fotograma a otro.
            z = punch_expr(punch)
            top += (f",scale=w='2*trunc({W // 2}*({z}))':h=-2:eval=frame:flags=lanczos,"
                    f"crop={W}:{TOP_H}:x='trunc({W // 2}*({z}))-{W // 2}':"
                    f"y='trunc({TOP_H // 2}*({z}))-{TOP_H // 2}',setsar=1")
        n_alt = len(alt)
        vchain = [f"[0:v]{fps_f},split={(3 if nocam else 2) + n_alt}[a][b]" + ("[c]" if nocam else "")
                  + "".join(f"[alt{i}]" for i in range(n_alt)),
                  top + ("[top0]" if alt else "[top]")]
        last_top = "top0"
        for i, (ra, rs) in enumerate(alt):
            # las posiciones con nombre (cam ampliada por el editor) ya tienen resolución: franja completa
            vchain += [f"[alt{i}]{crop_expr(ra)},{fill(W, TOP_H)}[altc{i}]",
                       f"[{last_top}][altc{i}]overlay=0:0:enable='{enable_expr(rs)}'"
                       + ("[top]" if i == n_alt - 1 else f"[top{i + 1}]")]
            last_top = f"top{i + 1}"
        blur_f = f",boxblur=40:5:enable='{blur_en}'" if blur_en else ""
        if a.game_fit:
            # --game-fit: la pantalla entera (menús, textos de la consola) cabe a lo ancho sobre su propio
            # fondo desenfocado. Gancho arriba, sobre el desenfoque; subtítulos debajo del juego.
            fh = min(BOT_H, even(W * g["h"] / g["w"]))
            fy = min(BOT_H - fh, 240)
            vchain += [f"[b]{crop_expr(g)},split=2[gfa][gfb]",
                       f"[gfa]scale={W // 4}:{BOT_H // 4}:force_original_aspect_ratio=increase,"
                       f"crop={W // 4}:{BOT_H // 4},boxblur=12:2,scale={W}:{BOT_H}:flags=bilinear,"
                       f"eq=brightness=-0.15:saturation=1.2,setsar=1[gfbg]",
                       f"[gfb]scale={W}:{fh}:flags=lanczos,setsar=1{blur_f}[gffg]",
                       f"[gfbg][gffg]overlay=0:{fy}[bot]"]
            sub_y = min(H - 330, TOP_H + fy + fh + 90)
        else:
            vchain += [f"[b]{crop_expr(g)},{fill(W, BOT_H)}{blur_f}[bot]"]
        vchain.append("[top][bot]vstack=inputs=2[stk]")
        if nocam:
            # En los planos sin facecam se muestra el fotograma completo (como lo montó el editor).
            fl, _, _ = blur_branch("c", "full", info, 1.0, blur_en, "fb")
            vchain += fl + [f"[stk][full]overlay=0:0:enable='{enable_expr(nocam)}'[st0]"]
        else:
            vchain.append("[stk]null[st0]")
    else:
        # blur: vídeo sin facecam. Gameplay centrado (recorte central según --zoom) sobre fondo desenfocado.
        fl, game_y0, game_h = blur_branch("v0", "st0", info, zoom, blur_en, "bl")
        vchain = [f"[0:v]{fps_f}[v0]"] + fl
        hook_y = max(90, game_y0 - 210)
        sub_y = min(H - 330, game_y0 + game_h + 150)
    last = "st0"
    if censor and a.censor_area == "all":
        vchain.append(f"[{last}]boxblur=40:5:enable='{enable_expr(censor)}'[st1]")
        last = "st1"
    if censor:
        vchain.append(f"[{last}]drawtext=fontfile='{FONT}':text='CENSURADO':fontsize=120:fontcolor=white:"
                      f"borderw=8:bordercolor=black:x=(w-tw)/2:y={game_y0}+({game_h}-th)/2:"
                      f"enable='{enable_expr(censor)}'[st2]")
        last = "st2"
    if a.progress_bar:
        # Barra de progreso fina que crece con t/dur, sobre el borde inferior del panel: en stack, en la costura
        # cam/gameplay; en blur, al pie del gameplay (deja 8 px libres hasta la caja de "PARTE n/m").
        by = (TOP_H if layout == "stack" else game_y0 + game_h) - BAR_H
        vchain += [f"color=c={BAR_COLOR}:s={W}x{BAR_H}:r={out_fps}:d={dur + 1:.3f}[pbar]",
                   f"[{last}][pbar]overlay=x='{W}*t/{dur:.3f}-{W}':y={by}:eval=frame:shortest=1[pb]"]
        last = "pb"
    # --imagen RUTA@INICIO-FIN[@TEXTO]: foto "editada" (pegatina redonda con borde blanco) cuando se menciona
    # a alguien. Va arriba a la derecha del gameplay, sin tapar los subtítulos, con entrada y salida suaves.
    img_inputs: list[str] = []
    for k, spec in enumerate(a.imagen):
        bits = spec.split("@")
        if len(bits) < 2 or not Path(bits[0]).is_file():
            sys.exit(f"[error] --imagen {spec}: usa RUTA@INICIO-FIN[@TEXTO] con una imagen que exista")
        (t0, t1), = to_final(parse_ranges([bits[1]]), lead, pieces)
        png = make_sticker(ff, Path(bits[0]), tmp / f"sticker{k}.png")
        img_inputs += ["-loop", "1", "-framerate", str(out_fps), "-t", f"{dur:.3f}", "-i", str(png)]
        vchain += [f"[{k + 1}:v]format=rgba,fade=in:st={t0:.2f}:d=0.15:alpha=1,"
                   f"fade=out:st={max(t0, t1 - 0.15):.2f}:d=0.15:alpha=1[sk{k}]",
                   f"[{last}][sk{k}]overlay=x=W-w-30:y={game_y0 + 10}:eof_action=pass[ov{k}]"]
        last = f"ov{k}"
        if len(bits) > 2 and bits[2]:
            vchain.append(f"[{last}]drawtext=fontfile='{FONT}':text='{ff_text(bits[2].upper())}':fontsize=62:"
                          f"fontcolor=0xFFD400:borderw=7:bordercolor=black:x=w-{STICKER // 2 + 30}-tw/2:"
                          f"y={game_y0 + STICKER - 60}:enable='between(t,{t0:.2f},{t1:.2f})'[ovt{k}]")
            last = f"ovt{k}"
    if a.hook:
        # Impact en mayúsculas ≈ 0,43 em por carácter: más de ~28 caracteres no caben en 1080 px -> 2 líneas.
        lines = hook_lines(a.hook)
        fs = min(78, int(1000 / (max(len(s) for s in lines) * 0.43)))
        for k, line in enumerate(lines):
            vchain.append(f"[{last}]drawtext=fontfile='{FONT}':text='{ff_text(line)}':fontsize={fs}:"
                          f"fontcolor=white:borderw=7:bordercolor=black:box=1:boxcolor=black@0.35:boxborderw=18:"
                          f"x=(w-tw)/2:y={hook_y + k * (fs + 26)}:enable='lt(t,{a.hook_secs})'[hk{k}]")
            last = f"hk{k}"
    if a.credit and handle:
        # Dentro de la zona segura: TikTok/Reels/Shorts tapan ~150 px arriba y ~400 px abajo con su interfaz.
        cx, cy = ("40", f"{TOP_H - 80}") if layout == "stack" else ("40", f"{game_y0 + game_h + 24}")
        vchain.append(f"[{last}]drawtext=fontfile='{FONT}':text='{ff_text(handle)}':fontsize=44:"
                      f"fontcolor=white@0.9:borderw=4:bordercolor=black:x={cx}:y={cy}[st4]")
        last = "st4"
    if a.part and a.parts:
        # Serie por partes: etiqueta fija "PARTE n/m" y, salvo en la última, aviso final "SIGUE EN LA PARTE n+1".
        by = f"{TOP_H - 88}" if layout == "stack" else f"{game_y0 + game_h + 20}"
        vchain.append(f"[{last}]drawtext=fontfile='{FONT}':text='PARTE {a.part}/{a.parts}':fontsize=46:"
                      f"fontcolor=black:box=1:boxcolor=0xFFD400@0.95:boxborderw=12:x=w-tw-40:y={by}[pt]")
        last = "pt"
        if a.part < a.parts:
            t0 = max(0.0, dur - a.end_secs)
            vchain.append(f"[{last}]drawtext=fontfile='{FONT}':text='SIGUE EN LA PARTE {a.part + 1} »':fontsize=74:"
                          f"fontcolor=black:box=1:boxcolor=0xFFD400@0.97:boxborderw=22:x=(w-tw)/2:y={hook_y}:"
                          f"enable='gte(t,{t0:.2f})'[pe]")
            last = "pe"

    # --------- audio
    # Pasar a estéreo 48 kHz ANTES de medir: si no, una fuente mono duplicada sube ~3 LU tras loudnorm.
    apre = ["aformat=sample_rates=48000:channel_layouts=stereo"]
    if a.duck_db:
        # Baja todo el audio fuera de los tramos de voz no es posible sin pistas separadas;
        # --duck-db aplica una ganancia fija a los tramos --music (p.ej. radio con Content ID).
        for r0, r1 in to_final(parse_ranges(a.music), lead, pieces):
            apre.append(f"volume={a.duck_db}dB:enable='between(t,{r0:.3f},{r1:.3f})'")
    for r0, r1 in mute + (censor if a.beep else []):
        apre.append(f"volume=0:enable='between(t,{r0:.3f},{r1:.3f})'")
    apre_s = ",".join(apre)

    meas = loudnorm_measure(ff, src, ss, dur, apre_s, cache_file, f"loud|{ana_key}")
    gain = gain_to_target(meas)  # ganancia fija, sin comprimir (ver AUDIO_NORM)
    ln = f"volume={gain:.2f}dB"
    print(f"[info] Volumen: {meas['input_i']} LUFS → {gain:+.1f} dB fijos (pico original {meas['input_tp']} dB)")
    achain = [f"[0:a]{apre_s + ',' if apre_s else ''}{ln},aresample=48000[an]"]
    alast = "an"
    if a.beep and censor:
        beeps = []
        for i, (r0, r1) in enumerate(censor):
            d = max(0.05, r1 - r0)
            beeps.append(f"sine=f=1000:sample_rate=48000:d={d:.3f},volume=0.25,"
                         f"adelay={int(r0 * 1000)}:all=1[bp{i}]")
        achain += beeps
        ins = "".join(f"[bp{i}]" for i in range(len(censor)))
        achain.append(f"[{alast}]{ins}amix=inputs={len(censor) + 1}:duration=first:normalize=0[amx]")
        alast = "amx"
    # Fundidos muy cortos para que el corte de entrada/salida no haga "clic". Limitador de pico real:
    # sobremuestreo x4 antes de limitar a LIMITER (explosiones + AAC pueden pasar de 0 dBTP si no).
    achain.append(f"[{alast}]afade=t=in:st=0:d=0.04,afade=t=out:st={max(0.0, dur - 0.15):.3f}:d=0.15,"
                  f"aresample=192000,alimiter=limit={LIMITER}:level=disabled:latency=1,aresample=48000[afin]")
    alast = "afin"

    out_dir = autor_dir(a.streamer, "shorts")
    name = a.name or f"{(a.streamer or 'clip')}_{int(ss)}"
    base_name = name
    if a.larga:  # versión larga (TikTok): <name>_larga.mp4 y su propio .ass (<name>_larga.ass)
        name = f"{name}_larga"
    out = (out_dir / f"{name}.mp4").resolve()

    # --------- subtítulos (se queman al final)
    # Fuentes: --subs-file (un .ass ya corregido), --subs-vtt (subtítulos automáticos de YouTube, suelen
    # acertar más que Whisper "small") o --subs (Whisper). El .ass se guarda en creadores/<autor>/shorts/<name>.ass para
    # corregirlo a mano y volver a renderizar con --subs-file.
    # Con --cold-open el .ass va en la línea de tiempo de la historia (sin el cold open): al quemarlo se
    # retrasa y se repite delante, así que el mismo .ass corregido vale con y sin cold open.
    have_subs, subs_src = False, "none"
    story_ass = tmp / ("story.ass" if lead else "subs.ass")
    if a.subs_file:
        shutil.copy2(a.subs_file, story_ass)
        have_subs, subs_src = True, "file"
    else:
        words = None
        if a.subs_vtt:
            words = vtt_words(Path(a.subs_vtt), section_start(Path(a.input), a.vtt_offset), ss0, clip_dur,
                              keep or None)
            subs_src = "vtt"
            print(f"[info] Subtítulos desde {Path(a.subs_vtt).name}: {len(words)} palabras.")
        elif a.subs:
            wav = tmp / "voice.wav"
            run([ff, "-y", "-v", "error", "-ss", f"{ss + lead:.3f}", "-t", f"{dur - lead:.3f}", "-i", str(src),
                 "-vn", "-ac", "1", "-ar", "16000", str(wav)])
            words = whisper_words(wav, a.whisper_model, a.lang, a.subs_prompt)
            subs_src = "whisper"
        if words:
            story, cuts, cum = keep or [(0.0, clip_dur)], [], 0.0
            for k, (a0, b0) in enumerate(story):
                if k and abs(a0 - story[k - 1][1]) > 1e-3:  # salto real (no dos tramos seguidos)
                    cuts.append(cum)
                cum += b0 - a0
            have_subs = make_ass(words, story_ass, sub_y, a.mask, cuts)
        if have_subs:
            shutil.copy2(story_ass, out_dir / f"{name}.ass")
            print(f"[info] Subtítulos editables: {out_dir / (name + '.ass')}"
                  + (" (sin el cold open: se repite solo)" if lead else ""))
    if have_subs:
        if lead:
            ass_to_final(story_ass, tmp / "subs.ass", lead, pieces)
        vchain.append(f"[{last}]subtitles=subs.ass[vsub]")
        last = "vsub"

    vchain.append(f"[{last}]format=yuv420p[vout]")
    graph = ";".join(vchain + achain)

    # 10 Mbps de techo: las fuentes de YouTube son ~2,5 Mbps reescaladas y las 4 redes recodifican; más bits
    # solo engordan el archivo (antes 13–19 Mbps). cq/crf 21 mantiene el texto y los subtítulos nítidos.
    if a.nvenc:
        venc = ["-c:v", "h264_nvenc", "-preset", "p6", "-tune", "hq", "-rc", "vbr",
                "-cq", str(a.cq), "-b:v", "0", "-maxrate", "10M", "-bufsize", "20M", "-profile:v", "high"]
    else:
        venc = ["-c:v", "libx264", "-preset", "slow", "-crf", str(a.cq), "-profile:v", "high",
                "-maxrate", "10M", "-bufsize", "20M"]
    cmd = [ff, "-y", "-hide_banner", "-v", "error", "-stats", *hw_in(ff, src),
           "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", str(src.resolve()), *img_inputs,
           "-filter_complex", graph, "-map", "[vout]", "-map", f"[{alast}]",
           *venc, "-r", str(out_fps), "-g", str(out_fps * 2),
           "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
           "-movflags", "+faststart", str(out)]
    run(cmd, cwd=tmp)  # cwd=tmp para que 'subtitles=subs.ass' no necesite rutas con ':'
    shutil.rmtree(tmp, ignore_errors=True)

    print(f"[ok] {out}  ({W}x{H}, {out_fps} fps, {dur:.1f}s, ~{TARGET_LUFS} LUFS)")

    if a.promesa is not None and not 0 <= a.promesa <= dur:
        print(f"[error] --promesa {a.promesa}s está fuera del short (0–{dur:.1f}s): el título promete algo que no sale.")
    elif a.promesa is None and a.queue:
        print("[aviso] Sin --promesa: anota en qué segundo se ve lo que promete el título (prueba del título honesto).")
    series = a.series or (re.sub(r"_p\d+$", "", name) if a.part else None)
    rec = {
        "name": name,
        "date": datetime.now().isoformat(timespec="seconds"),
        "source_file": rel_path(a.input),
        "source_url": a.source,
        "start": round(ss0, 3),
        "end": round(ss0 + clip_dur, 3),
        "streamer": a.streamer,
        "category": a.category,
        "series": series,
        "part": a.part,
        "parts": a.parts,
        "duration": round(dur, 2),
        "layout": layout,
        "subs_source": subs_src if have_subs else "none",
        "hook": a.hook,
        "hook_type": a.hook_type,
        "first_shot": a.first_shot,
        "keep_segments": len(keep),
        "variants": {"punch_in": [[round(a0, 3), round(b0, 3)] for a0, b0 in punch_story],
                     "progress_bar": bool(a.progress_bar),
                     "cold_open": [round(cold[0], 3), round(cold[1], 3)] if cold else None,
                     "hook_secs": a.hook_secs},
        "scout_score": a.scout_score,
        "comment_likes": a.comment_likes,
        "title": a.title,
        "promesa": a.promesa,
        "version": "larga" if a.larga else "normal",
        "audio": AUDIO_NORM,
        "output": rel_path(out),
    }
    try:
        log_short(rec)
        print(f"[ok] Registrado en {rel_path(LEARN_LOG)} ({name})")
    except Exception as e:  # noqa: BLE001  (el vídeo ya está hecho: no se pierde por esto)
        print(f"[error] El short está bien, pero no pude actualizar {rel_path(LEARN_LOG)}: {e}")

    if a.queue and a.larga:
        queue_dir = autor_dir(a.streamer, "cola")
        qj = queue_dir / f"{base_name}.json"
        if not qj.exists():
            print(f"[error] La versión larga se engancha al short normal, y no existe {rel_path(qj)}. "
                  f"Renderiza antes '{base_name}' con --queue. El vídeo se queda en {rel_path(out)}.")
            return
        qv = queue_dir / out.name
        shutil.move(str(out), qv)
        rec["output"] = rel_path(qv)
        try:
            log_short(rec)
        except Exception:  # noqa: BLE001
            pass
        meta = json.loads(qj.read_text(encoding="utf-8"))
        meta["video_larga"] = qv.name
        meta["duracion_larga"] = round(dur, 1)
        if a.promesa is not None:
            meta["promesa_larga"] = a.promesa
        qj.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[ok] Versión larga en cola: {qv} → enlazada en {qj.name} (TikTok/Instagram/Facebook; YouTube usa la normal)")
        return

    if a.queue:
        queue_dir = autor_dir(a.streamer, "cola")
        qv = queue_dir / out.name
        shutil.move(str(out), qv)  # mover, no copiar: el .ass editable se queda en shorts/
        rec["output"] = rel_path(qv)
        try:
            log_short(rec)
        except Exception:  # noqa: BLE001
            pass
        title = a.title or a.hook or name
        if a.part and a.parts and "parte" not in title.lower():
            title = f"{title} (Parte {a.part}/{a.parts})"
        credit = f"Créditos: {handle}" if handle else ""
        tags = ["#GTA6", "#GTAVI", "#GTA", "#shorts", "#gaming", "#viral"] + \
               ([f"#{a.streamer}"] if a.streamer else [])
        meta = {
            "video": qv.name,
            "title": title[:95],
            "description": "\n".join(x for x in (title, a.descripcion or "", credit,
                                                 f"Vídeo completo: {a.source}" if a.source else "",
                                                 " ".join(tags)) if x),
            "source_url": a.source,
            "series": series,
            "part": a.part,
            "parts": a.parts,
            "hashtags": tags,
            "category": a.category,
            "streamer": a.streamer,
            "platforms": ["youtube", "tiktok", "instagram", "facebook"],
            "status": "pending_review",
        }
        qj = queue_dir / f"{out.stem}.json"
        if qj.exists():  # re-render de la normal: se conserva la versión larga ya enlazada
            old = json.loads(qj.read_text(encoding="utf-8"))
            for k in ("video_larga", "duracion_larga", "promesa_larga"):
                if k in old and (queue_dir / str(old.get("video_larga", ""))).is_file():
                    meta[k] = old[k]
        qj.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[ok] En cola: {qv} (+ .json, estado pending_review)")


MEDIA_EXT = {".mp4", ".mkv", ".webm", ".m4a", ".opus", ".wav", ".mov"}


def cmd_limpiar(a: argparse.Namespace) -> None:
    """Libera disco sin perder nada que haga falta:
    - shorts/*.mp4 que ya están en la cola o publicados (el .ass editable se queda) y shorts/_pruebas/;
    - la media de fuentes/<id>/ cuando ya no queda ningún short suyo pendiente de revisión
      (se quedan momentos.md/json, subtítulos, receta.sh y cache.json: se puede volver a bajar el tramo)."""
    borrar: list[Path] = []
    autores = [autor_dir(a.autor, create=False)] if a.autor else sorted(p for p in CREATORS.iterdir() if p.is_dir())
    for d in autores:
        metas = []
        for sub in ("cola", "publicados"):
            for q in (d / sub).glob("*.json"):
                try:
                    metas.append(json.loads(q.read_text(encoding="utf-8")) | {"_stem": q.stem, "_json": q})
                except ValueError:
                    pass
        # un render de shorts/ solo sobra si su short ya existe en la cola (o ya se publicó en todo)
        a_salvo = {m["_stem"] for m in metas
                   if m.get("status") == "published" or (m["_json"].parent / m.get("video", "")).is_file()}
        a_salvo |= {f"{m['_stem']}_larga" for m in metas
                    if m.get("status") == "published" or (m["_json"].parent / str(m.get("video_larga", ""))).is_file()}
        for v in (d / "shorts").glob("*.mp4"):
            if v.stem in a_salvo:
                borrar.append(v)
        pruebas = d / "shorts" / "_pruebas"
        if pruebas.exists():
            borrar += [x for x in pruebas.rglob("*") if x.is_file()]
        for fdir in (d / "fuentes").glob("*"):
            if not fdir.is_dir():
                continue
            suyos = [m for m in metas if fdir.name in (m.get("source_url") or "")]
            if suyos and not any(m.get("status") == "pending_review" for m in suyos):
                borrar += [x for x in fdir.iterdir() if x.is_file() and x.suffix.lower() in MEDIA_EXT]
    total = sum(x.stat().st_size for x in borrar)
    for x in borrar:
        print(f"  {'borro' if a.si else 'borraría'}  {rel_path(x)}  ({x.stat().st_size / 1e6:.0f} MB)")
        if a.si:
            x.unlink()
    print(f"[{'ok' if a.si else 'simulación'}] {len(borrar)} archivos, {total / 1e9:.2f} GB"
          + ("" if a.si else ". Repite con --si para borrarlos."))


# ---------------------------------------------------------------- CLI
def main() -> None:
    for stream in (sys.stdout, sys.stderr):  # consola de Windows (cp1252) no imprime ≈, », emojis
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    p =argparse.ArgumentParser(description="Shorts 9:16 de GTA VI: facecam arriba, gameplay abajo.")
    sub = p.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("calibrate", help="PNG con los recortes dibujados")
    c.add_argument("input")
    c.add_argument("--streamer")
    c.add_argument("--at", default="10", help="instante del fotograma (s o hh:mm:ss)")
    c.set_defaults(func=cmd_calibrate)

    fx = sub.add_parser("fix-subs", help="corregir frases de un .ass: \"TEXTO MAL=TEXTO BIEN\"")
    fx.add_argument("ass")
    fx.add_argument("fixes", nargs="+")
    fx.set_defaults(func=cmd_fix_subs)

    r = sub.add_parser("render", help="generar el short")
    r.add_argument("input")
    r.add_argument("--streamer")
    r.add_argument("--start", required=True)
    g = r.add_mutually_exclusive_group(required=True)
    g.add_argument("--end")
    g.add_argument("--duration")
    r.add_argument("--name", help="nombre del archivo de salida (sin .mp4)")
    r.add_argument("--layout", choices=["stack", "blur"],
                   help="stack = facecam arriba/gameplay abajo; blur = sin facecam, gameplay sobre fondo desenfocado "
                        "(por defecto: el 'layout' del streamer en streamers.json, o stack)")
    r.add_argument("--zoom", type=float, help="layout blur: recorte central (1.0 = 16:9 completo, 1.33 = 4:3, 1.6 más cerca)")
    r.add_argument("--game-fit", action="store_true",
                   help="layout stack: el gameplay (o --game X,Y,W,H) entero a lo ancho bajo la cam, sobre fondo "
                        "desenfocado, en vez de recortarlo. Para menús o textos de consola que hay que leer")
    r.add_argument("--game", help="recorte del gameplay X,Y,W,H sobre 1920x1080 (por defecto, el de streamers.json)")
    r.add_argument("--hook", help="texto gancho de los primeros segundos")
    r.add_argument("--hook-secs", type=float, default=4.5,
                   help="segundos del gancho de texto (referencias GTA VI: mediana 4,5 s)")
    r.add_argument("--keep", nargs="*", default=[],
                   help="cortes en salto: tramos a conservar, relativos a --start, que se montan en el orden dado "
                        "(pueden ir desordenados o repetirse; p.ej. 0-12.5 18-61). --censor/--mute/--music/--punch-in "
                        "se dan entonces en la línea de tiempo ya recortada")
    r.add_argument("--cold-open", metavar="A-B",
                   help="A/B: el short arranca con este tramo del clip (el remate, 1–3 s; relativo a --start, como "
                        "--keep) y luego sigue la historia normal. --censor/--mute/--music/--punch-in y el .ass se "
                        "siguen dando sin contar el cold open: se retrasan y se repiten en él solos")
    r.add_argument("--punch-in", nargs="*", default=[], metavar="A-B",
                   help="A/B: zoom suave a la facecam (1→1.12, entrada y salida de 0,2 s) en esos tramos, en la misma "
                        "línea de tiempo que --censor (p.ej. 44.5-46.5). Solo layout stack")
    r.add_argument("--progress-bar", action="store_true",
                   help="A/B: barra de progreso amarilla de 8 px que crece con el vídeo (en stack, en la costura "
                        "cam/gameplay; en blur, bajo el gameplay)")
    r.add_argument("--hook-type", choices=HOOK_TYPES,
                   help="registro: arquetipo del gancho (ver skill enganche)")
    r.add_argument("--first-shot", choices=FIRST_SHOTS, help="registro: qué se ve en el primer fotograma")
    r.add_argument("--scout-score", type=float, help="registro: puntuación del momento en scout.py")
    r.add_argument("--comment-likes", type=int, help="registro: likes del comentario que citaba el momento")
    r.add_argument("--part", type=int, help="número de parte de una serie (muestra PARTE n/m)")
    r.add_argument("--parts", type=int, help="total de partes de la serie")
    r.add_argument("--series", help="id de la serie en la cola (por defecto, el nombre sin _pN)")
    r.add_argument("--end-secs", type=float, default=2.5, help="segundos finales con 'SIGUE EN LA PARTE n'")
    r.add_argument("--subs-vtt", help="subtítulos automáticos de YouTube (.vtt) en vez de Whisper")
    r.add_argument("--vtt-offset", type=float, default=0.0,
                   help="segundo del vídeo original en el que empieza el archivo de entrada (p.ej. 1200 si se "
                        "descargó la sección desde 20:00)")
    r.add_argument("--censor", nargs="*", default=[], help="tramos relativos al clip, p.ej. 12-15 20.5-22")
    r.add_argument("--censor-area", choices=["gameplay", "all"], default="gameplay")
    r.add_argument("--beep", action="store_true", help="pitido y silencio en los tramos censurados")
    r.add_argument("--mute", nargs="*", default=[], help="tramos a silenciar (p.ej. canción con copyright)")
    r.add_argument("--music", nargs="*", default=[], help="tramos con música de radio a bajar")
    r.add_argument("--duck-db", type=float, default=0, help="ganancia (negativa) para --music, p.ej. -18")
    r.add_argument("--subs", action="store_true", help="subtítulos automáticos (faster-whisper)")
    r.add_argument("--lang", default="es")
    r.add_argument("--whisper-model", default="small",
                   help="small (rápido) | medium | large-v3-turbo (más preciso, ~1,6 GB la primera vez)")
    r.add_argument("--subs-prompt", default="Gameplay de GTA 6 en español. Lucía, Jason, Vice City, Leonida, "
                                            "RydeMe, North Terminal, gente, chat, rey, estrellas.",
                   help="vocabulario/contexto para que Whisper escriba bien nombres propios")
    r.add_argument("--no-mask", dest="mask", action="store_false", help="no censurar tacos en los subtítulos")
    r.add_argument("--subs-file", help="usar un .ass ya corregido (creadores/<autor>/shorts/<name>.ass) en vez de transcribir")
    r.add_argument("--no-auto-cam", dest="auto_cam", action="store_false",
                   help="layout stack: no detectar planos sin facecam")
    r.add_argument("--cam-umbral", type=float,
                   help="layout stack: umbral fijo de la detección de planos sin cam (por defecto 4× la mediana, "
                        "mín. 25). Bájalo (p. ej. 30) si el editor amplía la cam y no lo detecta")
    r.add_argument("--cam-escala", type=float, default=None,
                   help="layout stack: ancho de la cam en la franja (0.65 = 65 %%, centrada sobre su copia desenfocada, "
                        "limpia y enfocada). Para cams muy pequeñas en origen que se pixelan al estirarlas. "
                        "Por defecto, cam_escala del streamer o 1")
    r.add_argument("--completo", nargs="*", default=[],
                   help="layout stack: tramos (línea final, como --censor) con el fotograma completo sobre fondo "
                        "desenfocado, para planos del editor que la detección no ve (cam ampliada en recopilaciones)")
    r.add_argument("--interp", action="store_true", help="interpolar a 60 fps si la fuente es de 30")
    r.add_argument("--nvenc", action="store_true", help="(por defecto ya se usa la GPU si hay NVENC)")
    r.add_argument("--cpu", action="store_true", help="codificar con la CPU (libx264) aunque haya NVENC")
    r.add_argument("--imagen", action="append", default=[],
                   help="foto editada (pegatina redonda) cuando se menciona a alguien: RUTA@INICIO-FIN[@TEXTO], "
                        "tiempos de la línea final (como --censor)")
    r.add_argument("--descripcion", help="1–2 frases para la descripción (lo que pasa, con gracia; sin clickbait)")
    r.add_argument("--cam-tramo", action="append", default=[],
                   help="la cam cambia de sitio en un tramo: NOMBRE=INICIO-FIN[,INICIO-FIN] (línea de tiempo final, "
                        "como --censor). NOMBRE de 'facecams' en streamers.json o X,Y,W,H")
    r.add_argument("--facecam", help="otra posición de la cam: X,Y,W,H sobre 1920x1080 o un nombre de "
                                      "'facecams' del streamer en streamers.json (p. ej. arriba)")
    r.add_argument("--cq", type=int, default=21, help="calidad (más bajo = mejor y más pesado). Por defecto 21")
    r.add_argument("--promesa", type=float,
                   help="segundo del short en el que se ve lo que promete el título (prueba del título honesto)")
    r.add_argument("--no-credit", dest="credit", action="store_false", help="no mostrar el @ del streamer")
    r.add_argument("--larga", action="store_true",
                   help="versión larga para TikTok (61–75 s; TikTok solo paga vídeos de más de 1 min): se guarda como "
                        "<name>_larga y se enlaza al .json de <name> en la cola. YouTube sigue usando la normal")
    r.add_argument("--queue", action="store_true", help="mover a creadores/<autor>/cola/ con metadatos (pending_review)")
    r.add_argument("--title")
    r.add_argument("--source", help="URL del vídeo original (se añade a la descripción como crédito)")
    r.add_argument("--category", default="momentos",
                   choices=["npc", "momentos", "radio", "censurado", "misiones", "glitch", "glitches",
                            "primeras-impresiones", "opinion", "fallo", "recopilacion"],
                   help="mismas categorías que scripts/scout.py ('glitches' se mantiene por compatibilidad)")
    r.set_defaults(func=cmd_render)

    lp = sub.add_parser("limpiar", help="liberar disco: renders ya en cola y fuentes ya revisadas")
    lp.add_argument("--autor", help="solo este autor (elrubius, westcol…)")
    lp.add_argument("--si", action="store_true", help="borrar de verdad (sin esto solo lo muestra)")
    lp.set_defaults(func=cmd_limpiar)

    a = p.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
