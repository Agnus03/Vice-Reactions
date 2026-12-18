#!/usr/bin/env python3
"""scout.py: encuentra los momentos con potencial viral de un vídeo largo SIN descargarlo.

Señales (por ventanas de 15 s):
  · comentarios top: menciones de minuto ponderadas por likes, y citas que coinciden con la transcripción
  · heatmap "lo más visto" de YouTube (si el vídeo lo tiene)
  · chat del directo que YouTube guarda (si el vídeo fue un directo en YouTube): picos de mensajes, risas y asombro
  · transcripción automática: palabras de reacción, [risas], repeticiones ("corre corre corre"),
    tacos (***), ritmo de habla; frases de planteamiento ("¿qué pasa si…?") para el inicio del arco
  · opcional, con secciones ya descargadas (--media): picos de volumen y planos del editor (zoom a la cara,
    rótulos, memes = el editor marcó ese momento)

Salida: input/<id>/momentos.md y momentos.json (candidatos ordenados, categoría, límites sugeridos y el
comando para descargar solo esos tramos).

Uso:
  python scripts/scout.py "https://www.youtube.com/watch?v=XXXX" [--top 15]
  python scripts/scout.py URL --media input/<id>/arc_taxi.mp4@478 --streamer elrubius
"""
from __future__ import annotations

import argparse
import glob
import importlib.util
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("gta_shorts", Path(__file__).with_name("gta_shorts.py"))
gs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gs)

WIN, STEP = 15.0, 5.0
INTRO_SECS = 45.0  # los vídeos editados suelen abrir con un avance de los mejores momentos

# Léxicos (normalizados: minúsculas y sin tildes). Se buscan como subcadenas del texto de la ventana.
REACTION = ["no puede ser", "madre mia", "que fuerte", "no me jodas", "lo hicimos", "que ha pasado", "que cojones",
            "que barbaridad", "que locura", "me muero", "literalmente", "increible", "dios mio", "dios", "ostia",
            "hostia", "fuck", "shit", "joder", "jaja", "no no no", "que pasada", "flipa", "flipo", "brutal",
            "injugable", "eliminad", "socorro", "corre", "cuidado", "que haces", "en serio", "imposible"]
SETUP = ["que pasa si", "vamos a intentar", "vamos a ver", "vamos a probar", "voy a intentar", "voy a robar",
         "voy a probar", "a ver si", "hoy vamos a", "pidete", "habra manera", "se podra", "supongo que",
         "tengo un plan", "dime que hay", "intentarlo de nuevo", "como si fuera", "mirad esto", "os enseno",
         "vamos a robar", "vamos a ir", "nos vamos", "que pasaria", "y si"]
CATEGORIES = {
    "npc": ["conductor", "agente", "guardia", "policia", "militar", "soldado", "me dice", "npc", "taxi", "uber",
            "senor", "senora", "chaval", "me ha dicho", "le ha dicho", "personaje"],
    "glitch": ["bug", "glitch", "fps", "injugable", "buguead", "se ha quedado", "atraviesa", "gigante", "volando",
               "que ha pasado", "lag", "crashe", "fallo", "frame", "se ha roto"],
    "radio": ["radio", "cancion", "musica", "soundtrack", "temazo", "emisora", "[musica]", "vice city"],
    "censurado": ["club", "bailarin", "striptease", "desnud", "vip", "privado", "sexy", "stripper", "bailar",
                  "discoteca"],
    "misiones": ["mision", "objetivo", "logro", "trofeo", "estrellas", "jefe", "lo hicimos", "conseguir",
                 "nivel de busqueda", "bad ending", "historia"],
    "primeras-impresiones": ["grafic", "que bonito", "modelad", "realista", "nunca", "detalle", "que pasada",
                             "iluminacion", "nubes", "fisicas", "mira esto", "que guapo", "barbaridad", "juego nuevo"],
}
# Opinión del streamer sobre el juego (estudio del 17 dic: es lo que más rinde de IlloJuan, Auron y DaniRep a 4 semanas
# del lanzamiento: GOTY, «¿13 años para esto?», GTA 5 vs GTA 6, FPS). Cada una cuenta una vez por ventana.
OPINION = ["rockstar", "gta 5", "gta v ", "gta cinco", "goty", "juego del ano", "game awards", "fps", "13 anos",
           "trece anos", "sobrevalorad", "decepcion", "me decepciona", "me parece", "injugable", "graficos", "fisicas",
           "conduccion", "red dead", "rdr", "en pc", "parche", "bug", "mejor juego", "peor juego", "obra maestra",
           "critica", "opinion", "lo mejor del juego", "lo peor", "no me gusta", "me encanta este juego", "realista"]

STOP = set("el la los las un una unos unas y o a de del en que es por con para no se me te le lo al mi tu su "
           "eso esto este esta ya muy mas pero como si yo tu".split())


# ---------------------------------------------------------------- utilidades
def norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def mmss(t: float) -> str:
    t = max(0, int(round(t)))
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60:02d}:{t % 60:02d}"


YTDLP_EXTRA: list[str] = []  # p. ej. --cookies-from-browser para vídeos con restricción de edad


def tool(name: str) -> str:
    p = shutil.which(name)
    if p:
        return p
    la = os.environ.get("LOCALAPPDATA", "")
    for pat in (f"{la}/Microsoft/WinGet/Links/{name}.exe", f"{la}/Microsoft/WinGet/Packages/*/{name}.exe",
                f"{la}/Microsoft/WinGet/Packages/*/*/bin/{name}.exe"):
        hits = sorted(glob.glob(pat))
        if hits:
            return hits[0]
    sys.exit(f"[error] No encuentro '{name}'.")


def ensure_ffmpeg_on_path() -> None:
    ff = tool("ffmpeg")
    os.environ["PATH"] = os.environ.get("PATH", "") + os.pathsep + str(Path(ff).parent)


def video_id(url: str) -> str:
    m = re.search(r"(?:v=|youtu\.be/|shorts/)([\w-]{11})", url)
    return m.group(1) if m else re.sub(r"\W+", "_", url)[-24:]


# ---------------------------------------------------------------- datos de YouTube
INFO_KEYS = ("id", "title", "channel", "channel_id", "uploader", "uploader_id", "duration", "view_count",
             "heatmap", "comments", "chapters", "live_status")


def cached_info(vid: str) -> tuple[dict | None, Path | None]:
    for p in gs.CREATORS.glob(f"*/fuentes/{vid}/info.json"):
        try:
            return json.loads(p.read_text(encoding="utf-8")), p
        except ValueError:
            pass
    return None, None


def fetch_info(url: str, max_comments: int) -> dict:
    """Metadatos + comentarios top (sin escribir archivos)."""
    cmd = [tool("yt-dlp"), *YTDLP_EXTRA, "--no-warnings", "--skip-download", "--write-comments", "-j",
           "--extractor-args", f"youtube:max_comments={max_comments},all,0;comment_sort=top", url]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0 or not res.stdout.strip():
        sys.exit(f"[error] yt-dlp no pudo leer el vídeo: {res.stderr[-400:]}")
    return json.loads(res.stdout.splitlines()[-1])


def fetch_vtt(url: str, out: Path, lang: str) -> Path | None:
    for p in sorted(out.glob("subs*.vtt")):
        return p
    cmd = [tool("yt-dlp"), *YTDLP_EXTRA, "--no-warnings", "--skip-download", "--write-subs", "--write-auto-subs",
           "--sub-langs", f"{lang}.*,{lang}", "--sub-format", "vtt", "-o", str(out / "subs.%(ext)s"), url]
    subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    hits = sorted(out.glob("subs*.vtt"))
    return hits[0] if hits else None


# Chat del directo. Los mensajes llegan unos segundos después de lo que comentan: CHAT_LAG lo compensa.
CHAT_STEP, CHAT_LAG = 5.0, 10.0
CHAT_LAUGH = re.compile(r"(j[aeiou]){2,}|\bx+d+\b|jsjs|\blol\b|\blmao\b|\bkek|[😂🤣💀]")
CHAT_HYPE = re.compile(r"\b(que\b.{0,12}(locura|fuerte|guapo|miedo|susto)|no+ puede ser|madre mia|dios+|ostia|hostia|"
                       r"no+o+|wo+w+|wtf|omg|eh+|brutal|temazo|increible)|[😱🔥🤯😳]|[?¿!¡]{3,}")


def fetch_chat(url: str, out: Path, live_status: str | None, dur: float) -> dict | None:
    """Chat repetido de un directo de YouTube, resumido en chat.json (cuentas cada 5 s y mensajes más repetidos, sin
    nombres de usuario). El original pesa cientos de MB: se lee en una carpeta temporal y se borra. None si no hay."""
    dest = out / "chat.json"
    if dest.exists():
        return json.loads(dest.read_text(encoding="utf-8")) or None
    if live_status == "not_live" or "youtu" not in url:  # subido como vídeo: no hay chat
        return None
    print("[info] Buscando el chat del directo (si lo hay, ≈1,5 min por hora de vídeo; --sin-chat para saltarlo)…")
    with tempfile.TemporaryDirectory(prefix="scout_chat_") as tmp:
        cmd = [tool("yt-dlp"), *YTDLP_EXTRA, "--no-warnings", "-q", "--skip-download", "--write-subs", "--sub-langs",
               "live_chat", "-o", str(Path(tmp) / "c.%(ext)s"), url]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        files = sorted(Path(tmp).glob("c.live_chat.json*"))
        if not files:
            if res.returncode == 0:  # sin chat guardado: se anota para no volver a pedirlo
                dest.write_text("{}", encoding="utf-8")
            else:
                print(f"[aviso] No pude leer el chat: {res.stderr.strip()[-200:]}")
            return None
        chat = summarize_chat(files[0], dur)
    if res.returncode != 0:  # se cortó a medias: sirve lo leído, pero no se guarda para poder reintentarlo
        print(f"[aviso] El chat se cortó en {mmss(chat['end'])}; uso lo que hay.")
    else:
        dest.write_text(json.dumps(chat, ensure_ascii=False), encoding="utf-8")
    return chat if chat["messages"] else None


def summarize_chat(path: Path, dur: float = 0) -> dict:
    """Con dur, se ignora lo escrito tras acabar el directo (el chat puede seguir abierto horas)."""
    msgs = []
    with path.open(encoding="utf-8") as fh:
        for ln in fh:
            try:
                a = json.loads(ln)["replayChatItemAction"]
            except (ValueError, KeyError):  # última línea a medias u otro tipo de evento
                continue
            t = int(a.get("videoOffsetTimeMsec") or 0) / 1000
            for x in a.get("actions", []):
                r = x.get("addChatItemAction", {}).get("item", {}).get("liveChatTextMessageRenderer")
                if r and 0 < t <= (dur or t):
                    s = "".join(q.get("text") or (q.get("emoji", {}).get("shortcuts") or [""])[0]
                                for q in r.get("message", {}).get("runs", []))
                    msgs.append((t, r.get("authorExternalChannelId"), norm(s).strip()))
    # Spam: el mismo texto durante todo el directo ("participo", "código", "tacón o me voy"…). Las risas no cuentan.
    def key(s: str) -> str:
        return re.sub(r"(.)\1+", r"\1", s)
    freq = Counter(key(s) for _, _, s in msgs)
    spam = {s for s, n in freq.items() if n > max(50, 0.004 * len(msgs)) and not CHAT_LAUGH.search(s)}
    end = max((m[0] for m in msgs), default=0.0)
    n = int(end // CHAT_STEP) + 1
    tot, laugh, hype = [0] * n, [0] * n, [0] * n
    seen, texts = set(), {}
    for t, user, s in msgs:
        i = int(t // CHAT_STEP)
        if not s or s.startswith("!") or key(s) in spam or (user, i // 3) in seen:  # cada usuario, 1 vez cada 15 s
            continue
        seen.add((user, i // 3))
        tot[i] += 1
        laugh[i] += bool(CHAT_LAUGH.search(s))
        hype[i] += bool(CHAT_HYPE.search(s))
        texts.setdefault(i // 3, Counter())[s[:60]] += 1
    return {"step": CHAT_STEP, "messages": len(msgs), "end": end, "total": tot, "laugh": laugh, "hype": hype,
            "spam": sorted(spam), "top": {str(k): [s for s, _ in c.most_common(4)] for k, c in texts.items()}}


def chat_signal(chat: dict) -> list[tuple[float, float]]:
    """[(segundo, 0–1)]: cuánto se dispara el chat respecto a lo normal en esos 15 min, ya corregido el retraso."""
    import numpy as np  # type: ignore

    def z(x: list[int]):
        w = np.convolve(np.array(x, float), np.ones(3), "same")
        med = np.array([np.median(w[max(0, i - 90):i + 91]) for i in range(len(w))])
        return (w - med) / np.sqrt(np.maximum(med, 1) + 1)
    s = np.maximum(0, z(chat["hype"]) + 0.5 * z(chat["total"]) + 0.5 * z(chat["laugh"]))
    top = float(np.percentile(s, 99.8)) if len(s) else 0.0
    if top <= 0:
        return []
    return [(i * chat["step"] - CHAT_LAG, min(1.0, float(v) / top)) for i, v in enumerate(s)]


def chat_top(chat: dict, t: float) -> list[str]:
    """Lo que más se escribió en el chat justo después del segundo t."""
    k = int((t + CHAT_LAG) // (3 * chat["step"]))
    return chat["top"].get(str(k), [])


def chat_peaks(sig: list[tuple[float, float]], cands: list[dict], top: int = 8) -> list[tuple[float, float]]:
    """Picos fuertes del chat que no están entre los candidatos: momentos que nadie citó en los comentarios."""
    out: list[tuple[float, float]] = []
    for t, v in sorted(sig, key=lambda x: -x[1]):
        if v < 0.4 or len(out) >= top:
            break
        if t >= INTRO_SECS and all(abs(t - q) > 60 for q, _ in out) \
                and not any(c["start"] - 20 <= t <= c["end"] + 20 for c in cands):
            out.append((t, v))
    return out


def vtt_tags(vtt: Path) -> list[tuple[float, str]]:
    """[risas], [música], [aplausos]… con su tiempo (los subtítulos automáticos repiten líneas: se deduplica)."""
    txt = vtt.read_text(encoding="utf-8")
    seen, out = set(), []
    for block in re.split(r"\n\n+", txt):
        m = re.search(r"(\d+):(\d+):(\d+\.\d+) --> ", block)
        if not m:
            continue
        t = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
        for tag in re.findall(r"\[([^\]_]+)\]", block):
            key = (norm(tag), round(t))
            if key not in seen:
                seen.add(key)
                out.append((t, norm(tag)))
    return out


# ---------------------------------------------------------------- señales
TS_RE = re.compile(r"(?<![\d:])(?:(\d{1,2}):)?(\d{1,2}):([0-5]\d)(?![\d:])")


def comment_signals(comments: list[dict], dur: float, words_by_trigram: dict) -> list[dict]:
    """Menciones de minuto y citas: [{t, w, likes, text, kind}]."""
    out = []
    for c in comments:
        text = c.get("text") or ""
        likes = int(c.get("like_count") or 0)
        w = 1 + math.log1p(likes)
        found = False
        ms = [m for m in TS_RE.finditer(text)]
        # Comentarios-lista («Momentos antes de la tragedia: 47:12 … 1:18:30 … 3:12:28», IlloJuan #11, 17 dic): sus likes
        # no son de cada minuto, y el texto entero (con lo que dice de los otros) ensuciaba cada candidato (avisos de
        # TikTok de otros momentos). Cada minuto pesa w/√n y lleva solo su línea.
        n = len(ms)
        for m in ms:
            h, mi, s = int(m.group(1) or 0), int(m.group(2)), int(m.group(3))
            t = h * 3600 + mi * 60 + s
            if 0 < t <= dur - 5:  # «Doctor: te quedan 7:42:41 horas de vida» es la duración del vídeo, no un momento
                if n >= 2:
                    a = text.rfind("\n", 0, m.start()) + 1
                    b = text.find("\n", m.end())
                    line = text[a:b if b >= 0 else len(text)].strip()
                    head = text.strip().split("\n")[0].strip()
                    txt = f"{line}  [de una lista de {n} minutos: «{head[:60]}»]" if head and head not in line else line
                    out.append({"t": t, "w": w / math.sqrt(n), "likes": likes, "text": txt, "kind": "lista"})
                else:
                    out.append({"t": t, "w": w, "likes": likes, "text": text.strip(), "kind": "minuto"})
                found = True
        if found or likes < 2:
            continue
        # Cita sin minuto: el comentario repite una frase del streamer. Se exige una coincidencia de 4+ palabras
        # seguidas (2 trigramas consecutivos) con alguna palabra larga, para no confundir frases hechas.
        toks = re.findall(r"\w+", norm(text))
        hits = {}
        for i in range(len(toks) - 3):
            t1, t2 = tuple(toks[i:i + 3]), tuple(toks[i + 1:i + 4])
            if not any(len(x) >= 4 and x not in STOP for x in toks[i:i + 4]):
                continue
            for ta in words_by_trigram.get(t1, []):
                if any(0 <= tb - ta <= 2.5 for tb in words_by_trigram.get(t2, [])):
                    hits[round(ta)] = hits.get(round(ta), 0) + 1
        if 0 < len(hits) <= 2:  # una cita que aparece en muchos sitios no localiza nada
            for t in hits:
                # likes de un comentario general no son likes "al momento": peso limitado
                out.append({"t": t, "w": 0.4 * min(w, 4.0), "likes": likes, "text": text.strip(), "kind": "cita"})
    return out


def window_text(words: list, a: float, b: float) -> str:
    return " ".join(w for s, e, w in words if a <= s < b)


def score_windows(dur: float, words: list, tags: list, csig: list, heat: list,
                  extra: dict[str, list[float]], chat: list[tuple[float, float]] | None = None) -> list[dict]:
    starts = [i * STEP for i in range(int(max(0.0, dur - WIN) // STEP) + 1)]
    counts = [sum(1 for s, _, _ in words if a <= s < a + WIN) for a in starts]
    nz = [c for c in counts if c]
    mean = sum(nz) / len(nz) if nz else 0
    std = (sum((c - mean) ** 2 for c in nz) / len(nz)) ** 0.5 if nz else 1
    # ráfagas de repetición: misma palabra (≥3 letras) 3+ veces en 3 s
    bursts = []
    nw = [(s, norm(w).strip("¿?¡!.,")) for s, _, w in words]
    i = 0
    while i < len(nw):
        s0, w0 = nw[i]
        if len(w0) >= 3 and w0 not in STOP:
            n = sum(1 for s, w in nw[i:i + 12] if w == w0 and s - s0 <= 3.0)
            if n >= 3:
                bursts.append((s0, w0, n))
                i += n
                continue
        i += 1
    chat_at: dict[int, float] = {}  # máximo del chat por bloque de STEP segundos
    for t, v in chat or []:
        if t >= 0:
            chat_at[int(t // STEP)] = max(v, chat_at.get(int(t // STEP), 0.0))
    out = []
    for a, cnt in zip(starts, counts):
        b = a + WIN
        text = norm(window_text(words, a, b))
        r = sum(text.count(p) for p in REACTION)
        sw = text.count("***")
        laughs = sum(1 for t, g in tags if a <= t < b and g.startswith("risa"))
        rep = sum(1 for t, _, _ in bursts if a <= t < b)
        z = (cnt - mean) / std if std else 0.0
        c = sum(x["w"] for x in csig if a - 5 <= x["t"] < b + 5)
        h = max([v for (s, e, v) in heat if s < b and e > a] or [0.0])
        ed = sum(1 for t in extra.get("editor", []) if a <= t < b)
        lp = sum(1 for t in extra.get("loud", []) if a <= t < b)
        ch = max(chat_at.get(int(a // STEP) + k, 0.0) for k in range(int(WIN // STEP)))
        score = 3.0 * c + 6.0 * h + 8.0 * ch + 1.0 * r + 1.5 * laughs + 1.2 * rep + 0.6 * sw + 0.5 * max(0.0, z) \
            + 2.0 * min(ed, 2) + 0.8 * min(lp, 3)
        if a < INTRO_SECS:  # el avance del editor repite escenas que salen después
            score *= 0.5
        out.append({"a": a, "b": b, "score": round(score, 2), "C": round(c, 2), "H": round(h, 2), "R": r,
                    "L": laughs, "Rep": rep, "Sw": sw, "Z": round(z, 2), "Ed": ed, "Lp": lp, "Ch": round(ch, 2),
                    "bursts": [w for t, w, n in bursts if a <= t < b]})
    return out


def boundaries(words: list, center: float, dur: float, ctimes: list[float] | None = None) -> tuple[float, float, str]:
    """Inicio en la frase de planteamiento anterior (o tras la última pausa); fin tras la última reacción.
    Los minutos que cita la gente suelen marcar el inicio del remate: el final nunca queda antes de minuto + 8 s."""
    start, why = None, ""
    cand = []
    for i in range(len(words)):
        s = words[i][0]
        if center - 45 <= s <= center - 3:
            seq = norm(" ".join(w for _, _, w in words[i:i + 5]))
            for p in SETUP:
                if seq.startswith(p):
                    cand.append((s, p))
    if cand:
        start, why = cand[-1][0] - 0.4, f"planteamiento «{cand[-1][1]}»"
    else:
        prev = [w for w in words if w[0] <= center]
        start = max(0.0, center - 12)
        for j in range(len(prev) - 1, 0, -1):
            if prev[j][0] - prev[j - 1][1] >= 2.5 and prev[j][0] <= center - 8:
                start, why = prev[j][0] - 0.3, "tras una pausa"
                break
        if not why:
            why = "12 s antes del pico"
    near = [t for t in (ctimes or []) if center - 15 <= t <= center + 25]
    end_min = max([center + 7.5] + [t + 8.0 for t in near])
    end = min(dur, end_min + 2)
    after = [w for w in words if w[0] >= center]
    for j in range(len(after) - 1):
        if after[j][1] >= end_min and after[j + 1][0] - after[j][1] >= 2.0:
            end = after[j][1] + 0.4
            break
        if after[j][0] > end_min + 25:
            end = after[j][1] + 0.4
            break
    return max(0.0, start), min(dur, max(end, end_min)), why


def category(text: str, ctexts: list[str], tags: list[str]) -> tuple[str, dict]:
    hits = {k: 0 for k in CATEGORIES}
    t = norm(text + " " + " ".join(ctexts))
    for k, words in CATEGORIES.items():
        hits[k] = sum(t.count(w) for w in words)
    # [música] también aparece cuando el editor pone fondo: solo cuenta si es abundante
    n_music = sum(1 for g in tags if g.startswith("music"))
    hits["radio"] += n_music // 3
    best = max(hits, key=hits.get)
    return (best if hits[best] > 0 else "momentos"), hits


# Normas de TikTok (Community Guidelines 2026H2, en vigor desde el 24 sep 2026): lo que deja un vídeo FUERA del
# Para Ti ("FYF ineligible") aunque sea ficción de un videojuego. 11 dic: el usuario ve que rubius_psicopata_yate,
# rubius_influencer_puente, il_inventor_rodilla y dj_mandy_fregadero no se recomiendan nada. Es una alerta para
# revisar el clip, no un veto: las reglas y el semáforo están en SKILLS_GTA6_SHORTS.md §1 «Normas de TikTok».
TIKTOK_RIESGOS = {
    "sexual/cuerpo": ["teta", "pechos", "culo", "culazo", "nalga", "tanga", "bikini", "bragas", "sujetador",
                      "lenceria", "calzoncillo", "en pelotas", "desnud", "porno", "sexo", "sexy", "follar", "polla",
                      "pene", "huevos", "cachond", "striptease", "stripper"],
    "insulto sexual": ["zorra", "putita", "guarra"],
    # tiros, caídas, choques y atropellos con cachondeo NO avisan: son la esencia de GTA (usuario, 11 dic)
    "violencia gráfica": ["sangre", "cadaver", "decapit", "tortura", "ejecut", "descuartiz", "quemar el cuerpo",
                          "sacrificio", "degoll"],
    "susto": ["[grito]", "susto", "me cago de miedo", "jumpscare", "que miedo"],
    "suspense de muerte": ["muerte segura", "colgando", "precipicio", "se va a caer"],
    "drogas": ["coca$", "cocaina", "droga", "porro", "marihuana", "setitas"],  # coca$: palabra entera («cocazo» = golpe en la cabeza)
}


def tiktok_riesgo(text: str) -> list[str]:
    """Temas del tramo que TikTok saca del Para Ti (sexual, cuerpo, violencia gráfica, sustos, caídas, drogas…)."""
    t = " " + norm(text) + " "
    out = []
    for k, ws in TIKTOK_RIESGOS.items():
        hit = sorted({w.rstrip("$") for w in ws
                      if re.search(r"(?<![a-z0-9])" + re.escape(norm(w.rstrip("$"))) + (r"(?![a-z])" if w.endswith("$") else ""), t)})
        if hit:
            out.append(f"{k} ({', '.join(hit[:3])})")
    return out


# ---------------------------------------------------------------- afinado con media descargada
def media_signals(spec: str, streamer: str | None) -> dict[str, list[float]]:
    path, _, off = spec.partition("@")
    off = float(off or 0)
    ff = tool("ffmpeg")
    res = subprocess.run([ff, "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=framelog=verbose",
                          "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    ms = [(float(m.group(1)), float(m.group(2)))
          for m in re.finditer(r"t:\s*([\d.]+).*?M:\s*(-?[\d.]+)", res.stderr)]
    integ = re.findall(r"I:\s*(-?[\d.]+) LUFS", res.stderr)
    loud = []
    if ms and integ:
        thr = float(integ[-1]) + 6.0
        last = -9.0
        for t, m in ms:
            if m > thr and t - last > 1.5:
                loud.append(off + t)
                last = t
    editor = []
    if streamer:
        info = gs.probe(Path(path))
        face, _, _, _ = gs.load_layout(streamer)
        f = gs.scale_rect(face, info)
        for s, e in gs.detect_nocam(ff, Path(path), 0.0, info["duration"], f, 10):
            editor.append(off + (s + e) / 2)
    print(f"[info] {Path(path).name}: {len(loud)} picos de volumen, {len(editor)} planos del editor.")
    return {"loud": loud, "editor": editor}


# ---------------------------------------------------------------- informe
def merge_ranges(ranges: list[tuple[float, float]], pad: float, dur: float) -> list[tuple[float, float]]:
    rs = sorted((max(0.0, a - pad), min(dur, b + pad)) for a, b in ranges)
    out = []
    for a, b in rs:
        if out and a <= out[-1][1] + 5:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def main() -> None:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Momentos con potencial viral de un vídeo largo.")
    ap.add_argument("url", nargs="?")
    ap.add_argument("--pendientes", action="store_true",
                    help="analizar los enlaces '- [ ] URL' de ENLACES.md y marcarlos como '- [x]'")
    ap.add_argument("--top", type=int, default=8, help="máximo de candidatos (mejor pocos y buenos)")
    ap.add_argument("--min-score", type=float,
                    help="fracción de la puntuación del mejor que hay que superar (por defecto 0.4)")
    ap.add_argument("--refrescar", action="store_true", help="volver a pedir metadatos y comentarios a YouTube")
    ap.add_argument("--cookies-from-browser", help="p. ej. \"opera:C:/Users/<tú>/AppData/Roaming/Opera Software/Opera GX Stable\" "
                                                  "para vídeos con restricción de edad (solo con permiso del usuario)")
    ap.add_argument("--sin-chat", action="store_true", help="no leer el chat del directo (tarda ≈1,5 min por hora)")
    ap.add_argument("--comments", type=int, default=600, help="comentarios top a analizar")
    ap.add_argument("--lang", default="es")
    ap.add_argument("--out", help="carpeta de salida (por defecto creadores/<autor>/fuentes/<id>)")
    ap.add_argument("--media", action="append", default=[],
                    help="sección descargada ARCHIVO@SEGUNDO_INICIO para afinar con volumen y planos del editor")
    ap.add_argument("--streamer", help="autor (clave de streamers.json). Por defecto se detecta por el canal")
    a = ap.parse_args()
    if a.cookies_from_browser:  # vídeos con restricción de edad: la sesión de YouTube del navegador del usuario
        YTDLP_EXTRA[:] = ["--cookies-from-browser", a.cookies_from_browser]
    ensure_ffmpeg_on_path()
    if a.pendientes:
        run_pending(a)
    elif a.url:
        scout_one(a.url, a)
    else:
        ap.error("falta la URL (o usa --pendientes)")


# ---------------------------------------------------------------- autor y bandeja de enlaces
ENLACES = ROOT / "ENLACES.md"
PENDING_RE = re.compile(r"^(\s*[-*]\s*)\[ \]\s*(https?://\S+)")


def _alnum(s: str | None) -> str:
    return re.sub(r"[^a-z0-9]", "", norm(s or ""))


def detect_author(info: dict, explicit: str | None, hint: str | None = None) -> str:
    """--streamer > canal del vídeo (canales/handle de streamers.json) > título de sección de ENLACES.md > _otros."""
    if explicit:
        return gs.autor_key(explicit)
    try:
        data = json.loads(gs.STREAMERS.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        data = {}
    known = {k: {_alnum(x) for x in [k, e.get("handle", ""), *e.get("canales", [])] if _alnum(x)}
             for k, e in data.items() if isinstance(e, dict) and not k.startswith("_") and k != "default"}
    seen = {_alnum(info.get(k)) for k in ("channel", "uploader", "uploader_id", "channel_id")} - {""}
    for key, names in known.items():
        if seen & names:
            return key
    if hint:
        h = _alnum(hint)
        for key, names in known.items():
            if h in names:
                return key
    print(f"[aviso] No reconozco el canal ({info.get('channel')} / {info.get('uploader_id')}): va a creadores/_otros. "
          "Añádelo a 'canales' en streamers.json o usa --streamer.")
    return "_otros"


def run_pending(a: argparse.Namespace) -> None:
    if not ENLACES.exists():
        sys.exit(f"[error] No existe {ENLACES.name}")
    lines = ENLACES.read_text(encoding="utf-8").splitlines()
    done, section = 0, None
    for i, ln in enumerate(lines):
        if ln.startswith("## "):
            section = ln[3:].strip()
            continue
        m = PENDING_RE.match(ln)
        if not m:
            continue
        url = m.group(2)
        try:
            _, out = scout_one(url, a, hint=section)
        except (Exception, SystemExit) as e:  # noqa: BLE001  (un enlace roto no para los demás)
            print(f"[error] {url}: {e}")
            continue
        lines[i] = f"{m.group(1)}[x] {url} → `{gs.rel_path(out / 'momentos.md')}`"
        ENLACES.write_text("\n".join(lines) + "\n", encoding="utf-8")  # se guarda tras cada enlace
        done += 1
    print(f"[ok] {done} enlace(s) analizados" if done else "No hay enlaces pendientes en ENLACES.md.")


def scout_one(url: str, a: argparse.Namespace, hint: str | None = None) -> tuple[str, Path]:
    """Analiza un vídeo → creadores/<autor>/fuentes/<id>/momentos.{md,json}. Devuelve (autor, carpeta)."""
    vid = video_id(url)
    info, cached = (None, None) if a.refrescar else cached_info(vid)
    if info:
        print(f"[info] {url}: uso los metadatos y comentarios guardados ({gs.rel_path(cached)}; --refrescar para volver a pedirlos)")
    else:
        print(f"[info] {url}: leyendo metadatos y comentarios…")
        info = fetch_info(url, a.comments)
    author = detect_author(info, a.streamer, hint)
    out = Path(a.out) if a.out else gs.autor_dir(author, "fuentes") / vid
    out.mkdir(parents=True, exist_ok=True)
    if not cached:  # solo lo que usa el scout (el JSON completo de yt-dlp pesa megas)
        (out / "info.json").write_text(json.dumps({k: info.get(k) for k in INFO_KEYS}, ensure_ascii=False),
                                       encoding="utf-8")
    print(f"[info] Autor: {author} → {gs.rel_path(out)}")
    dur = float(info.get("duration") or 0)
    vtt = fetch_vtt(url, out, a.lang)
    words = gs.vtt_words(vtt, 0.0, 0.0, dur) if vtt else []
    tags = vtt_tags(vtt) if vtt else []
    if not words:
        print("[aviso] Sin transcripción: solo cuentan comentarios y heatmap (para Twitch/Kick ver PENDIENTES.md).")
    tri = {}
    nws = [(s, re.sub(r"\W+", "", norm(w))) for s, _, w in words]
    for i in range(len(nws) - 2):
        tri.setdefault((nws[i][1], nws[i + 1][1], nws[i + 2][1]), []).append(nws[i][0])
    comments = info.get("comments") or []
    csig = comment_signals(comments, dur, tri)
    heat = [(h["start_time"], h["end_time"], float(h["value"])) for h in (info.get("heatmap") or [])]
    extra: dict[str, list[float]] = {"loud": [], "editor": []}
    for spec in a.media:
        for k, v in media_signals(spec, author).items():
            extra[k] += v
    chat = None if a.sin_chat else fetch_chat(url, out, info.get("live_status"), dur)
    if chat:
        print(f"[info] Chat: {chat['messages']:,} mensajes hasta {mmss(chat['end'])}")

    sig_chat = chat_signal(chat) if chat else []
    wins = score_windows(dur, words, tags, csig, heat, extra, sig_chat)
    best = max((w["score"] for w in wins), default=0)
    # Calidad antes que cantidad: solo momentos con al menos un % de la fuerza del mejor (por defecto 40 %).
    thr = best * (a.min_score if a.min_score is not None else 0.4)
    picked = []
    for w in sorted(wins, key=lambda x: -x["score"]):
        c = (w["a"] + w["b"]) / 2
        if w["score"] <= 0 or w["score"] < thr or any(abs(c - (p["a"] + p["b"]) / 2) < 30 for p in picked):
            continue
        picked.append(w)
        if len(picked) >= a.top * 2:  # margen: algunos se descartan por solaparse
            break

    cands = []
    for w in picked:
        c = (w["a"] + w["b"]) / 2
        s, e, why = boundaries(words, c, dur, [x["t"] for x in csig if x["kind"] in ("minuto", "lista")])
        if s < INTRO_SECS:
            why += " · avance del editor (suele repetirse más adelante)"
        # arcos que se pisan más de la mitad con uno mejor puntuado: es el mismo momento
        if any(min(e, k["end"]) - max(s, k["start"]) > 0.5 * min(e - s, k["end"] - k["start"]) for k in cands):
            continue
        seen_c, cs = set(), []
        for x in sorted([x for x in csig if s - 5 <= x["t"] <= e + 5], key=lambda x: -x["likes"]):
            if x["text"] not in seen_c:
                seen_c.add(x["text"])
                cs.append(x)
        if len(cands) >= a.top:
            break
        rank = len(cands) + 1
        cat, hits = category(window_text(words, s, e), [x["text"] for x in cs[:5]],
                             [g for t, g in tags if s <= t <= e])
        length = e - s
        promesa = (w["a"] + w["b"]) / 2  # lo que el título tiene que describir: tiene que verse aquí
        if length <= 60:
            tipo, sugerencia, parts = "suelta", "historia suelta: 1 short", 1
        else:
            # Partes SOLO si hay varios remates propios (picos separados ≥20 s); si no, recortar a ≤60 s.
            picos = []
            for x in sorted((x for x in wins if s <= (x["a"] + x["b"]) / 2 <= e and x["score"] >= 0.5 * w["score"]),
                            key=lambda x: -x["score"]):
                cx = (x["a"] + x["b"]) / 2
                if all(abs(cx - q) >= 20 for q in picos):
                    picos.append(cx)
            if len(picos) >= 2 and length > 75:
                parts = min(3, len(picos), math.ceil(length / 59))
                tipo = "larga"
                sugerencia = (f"{parts} partes: remates en " + ", ".join(mmss(q) for q in sorted(picos)[:parts]))
            else:
                parts = 1
                t0 = max(s, min(promesa - 40, e - 60))
                tipo, sugerencia = "larga", f"recortar a ≤60 s ({mmss(t0)}–{mmss(min(e, t0 + 60))}); sobra el resto"
        cands.append({
            "rank": rank, "start": round(s, 1), "end": round(e, 1), "dur": round(length, 1),
            "peak": [w["a"], w["b"]], "score": w["score"], "category": cat, "category_hits": hits,
            "start_reason": why, "parts": parts, "tipo": tipo, "sugerencia": sugerencia,
            "promesa": round(promesa, 1),
            "signals": {k: w[k] for k in ("C", "H", "Ch", "R", "L", "Rep", "Sw", "Z", "Ed", "Lp")},
            "chat": chat_top(chat, max(((t, v) for t, v in sig_chat if w["a"] <= t < w["b"]), key=lambda x: x[1],
                                       default=(w["a"], 0))[0]) if chat and w["Ch"] >= 0.3 else [],
            "bursts": w["bursts"], "top_likes": cs[0]["likes"] if cs else 0,
            "comments": [{"likes": x["likes"], "kind": x["kind"], "text": x["text"][:220]} for x in cs[:3]],
            "transcript": window_text(words, w["a"], w["b"])[:240],
            "tiktok": tiktok_riesgo(window_text(words, s, e) + " " + " ".join(x["text"] for x in cs[:3])),
        })

    meta = {"id": vid, "url": url, "author": author, "title": info.get("title"), "channel": info.get("channel"),
            "uploader_id": info.get("uploader_id"), "duration": dur, "views": info.get("view_count"),
            "comments_analyzed": len(comments), "heatmap": bool(heat), "has_transcript": bool(words),
            "chat_messages": chat["messages"] if chat else 0,
            "media": a.media}
    (out / "momentos.json").write_text(json.dumps({"meta": meta, "candidates": cands}, ensure_ascii=False, indent=2),
                                       encoding="utf-8")

    L = [f"# Momentos virales — {meta['title']}", "",
         f"{meta['channel']} ({meta['uploader_id']}) · {mmss(dur)} · {meta['views'] or 0:,} vistas · "
         f"{len(comments)} comentarios analizados · heatmap: {'sí' if heat else 'no'} · "
         f"chat: {format(chat['messages'], ',') + ' mensajes' if chat else 'no'} · "
         f"transcripción: {'sí' if words else 'no'}", "",
         "Puntuación = 3·C (comentarios) + 6·H (heatmap) + 8·Ch (chat del directo, 0–1) + R (reacciones) + 1,5·L (risas) + 1,2·Rep (repeticiones) "
         "+ 0,6·Sw (tacos) + 0,5·Z (ritmo) + 2·Ed (planos del editor) + 0,8·Lp (picos de volumen).", "",
         f"Solo momentos con ≥{(a.min_score if a.min_score is not None else 0.4):.0%} de la fuerza del mejor (calidad antes que cantidad). "
         "**suelta** = cabe entera en ≤60 s (lo que mejor funciona); **larga** = ver la sugerencia: partes solo si hay "
         "varios remates propios. **Promesa** = el segundo que el título tiene que describir (clickbait real: lo que se insinúa pasa). "
         "**TikTok ⚠** = el tramo toca temas que TikTok saca del Para Ti aunque sea un juego (sexual, cuerpo, violencia "
         "gráfica, sustos, caídas, drogas): mirar el semáforo de SKILLS_GTA6_SHORTS.md §1 antes de elegirlo.", "",
         "| # | Arco sugerido | Dur. | Tipo | Punt. | Categoría | Promesa | Señales | TikTok | Por qué |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for c in cands:
        sg = c["signals"]
        sig = " ".join(f"{k}{v}" for k, v in sg.items() if v)
        why = (f"💬 {c['top_likes']} likes" if c["top_likes"] else "") + \
              (f" · repite «{', '.join(c['bursts'][:2])}»" if c["bursts"] else "")
        tt = ("⚠ " + "; ".join(c["tiktok"])) if c["tiktok"] else "—"
        L.append(f"| {c['rank']} | {mmss(c['start'])}–{mmss(c['end'])} | {c['dur']:.0f}s | {c['tipo']} | {c['score']} | "
                 f"{c['category']} | {mmss(c['promesa'])} | {sig} | {tt} | {why.strip(' ·')} |")
    L += ["", "## Detalle", ""]
    for c in cands:
        L.append(f"**{c['rank']}. {mmss(c['start'])}–{mmss(c['end'])}** · {c['category']} · {c['sugerencia']} · "
                 f"promesa en {mmss(c['promesa'])} · inicio: {c['start_reason']}")
        for x in c["comments"]:
            L.append(f"- 💬 ({x['likes']} likes, {x['kind']}) {x['text'][:160]}")
        if c["chat"]:
            L.append(f"- 📢 chat: {' | '.join(x[:60] for x in c['chat'])}")
        if c["transcript"]:
            L.append(f"- 🎙️ «{c['transcript'][:200]}»")
        if c["tiktok"]:
            L.append(f"- ⚠️ TikTok (Para Ti): {'; '.join(c['tiktok'])} → cuidar el montaje (semáforo); si es cuerpo o sexo, solo YouTube "
                     "o recortar lo que lo provoca")
        L.append("")
    extra_peaks = chat_peaks(sig_chat, cands)
    if extra_peaks:
        L += ["## Picos del chat que no están arriba", "",
              "El chat se disparó, pero casi nadie citó el minuto en los comentarios: suelen ser clips que aún no ha "
              "subido nadie. Mira 20–30 s antes del pico para ver qué los provocó.", ""]
        for t, v in extra_peaks:
            L.append(f"- **{mmss(t)}** ({v:.0%} del pico máximo) · 📢 {' | '.join(chat_top(chat, t))} · "
                     f"🎙️ «{window_text(words, t - 20, t + 5)[:200]}»")
        L.append("")
    # Comentarios más votados (con y sin minuto): dicen qué recuerda la gente y a veces describen el momento
    # sin citar el minuto («qué tremendo troleo el de Juan», 151 likes → 39:42).
    tops = sorted(comments, key=lambda c: -(c.get("like_count") or 0))[:8]
    if tops:
        L += ["## Comentarios más votados", ""]
        for c in tops:
            L.append(f"- ({c.get('like_count') or 0} likes) {(c.get('text') or '').replace(chr(10), ' ')[:180]}")
        L.append("")
    # Picos del heatmap que el scout no ha elegido: en Auron #9 y #10 (14 dic) el momento del título y el máximo
    # del heatmap no salían arriba y fueron dos de los mejores shorts. Se miran SIEMPRE con una hoja de fotogramas.
    hpeaks = []
    for i, (hs, he, hv) in enumerate(heat):
        prev_v = heat[i - 1][2] if i else -1
        next_v = heat[i + 1][2] if i + 1 < len(heat) else -1
        mid = (hs + he) / 2
        if hv >= 0.5 and hv >= prev_v and hv >= next_v and mid > INTRO_SECS \
                and not any(c["start"] - 10 <= mid <= c["end"] + 10 for c in cands):
            hpeaks.append((mid, hv))
    hpeaks = sorted(hpeaks, key=lambda x: -x[1])[:6]
    if hpeaks:
        L += ["## Picos del heatmap que no están arriba", "",
              "La gente rebobina aquí, pero no hay comentarios ni gritos que lo delaten: suele ser algo visual (un easter "
              "egg, un atropello, una cinemática). Mirar con `python scripts/clip.py hoja` antes de descartarlo.", ""]
        for t, v in sorted(hpeaks):
            L.append(f"- **{mmss(t)}** (heatmap {v:.2f}) · 🎙️ «{window_text(words, t - 20, t + 8)[:220]}»")
        L.append("")
    # Opiniones sobre el juego: ventanas de 30 s con varias palabras de OPINION (distintas)
    ops = []
    if words:
        for a0 in range(0, int(dur), 10):
            tx = " " + norm(window_text(words, a0, a0 + 30)) + " "
            hit = [k for k in OPINION if k in tx]
            if len(hit) >= 3:
                ops.append((len(hit), a0, hit))
        chosen = []
        for n, a0, hit in sorted(ops, key=lambda x: -x[0]):
            if all(abs(a0 - b0) >= 60 for _, b0, _ in chosen):
                chosen.append((n, a0, hit))
            if len(chosen) >= 5:
                break
        ops = sorted(chosen, key=lambda x: x[1])
    if ops:
        L += ["## Opiniones sobre el juego", "",
              "El streamer habla del juego (Rockstar, GTA 5, FPS, GOTY…). Es lo que más rinde ahora en Shorts "
              "(`aprendizaje/estudio_streamers.md` §1): una frase polémica con algo de juego detrás → `--category opinion`.", ""]
        for n, a0, hit in ops:
            L.append(f"- **{mmss(a0)}–{mmss(a0 + 30)}** ({', '.join(hit[:5])}) · 🎙️ «{window_text(words, a0, a0 + 30)[:240]}»")
        L.append("")
    # Transcripción entera en bloques de 10 s: la regla es leerla toda (el scout no ve lo visual)
    if words:
        blk, cur, t0 = [], [], None
        for s0, _, w0 in words:
            if t0 is None or s0 - t0 >= 10:
                if cur:
                    blk.append(f"{mmss(t0)}  {' '.join(cur)}")
                cur, t0 = [], s0
            cur.append(w0)
        if cur:
            blk.append(f"{mmss(t0)}  {' '.join(cur)}")
        (out / "transcripcion.txt").write_text("\n".join(blk) + "\n", encoding="utf-8")
    # un tramo por candidato elegido (±8 s), fusionando los que se solapan: nada de bajar de más
    top = merge_ranges([(c["start"], c["end"]) for c in cands], 8, dur)
    secs = " ".join(f'--download-sections "*{mmss(x)}-{mmss(y)}"' for x, y in top)
    L += ["## Descargar solo los mejores tramos", "", "```bash",
          f'yt-dlp {" ".join(chr(34) + x + chr(34) if " " in x else x for x in YTDLP_EXTRA)} '
          f'-f "bv*[height<=1080][fps>50]+ba/bv*[height<=1080]+ba" --merge-output-format mp4 {secs} '
          # INICIO_FIN en el nombre: yt-dlp empieza en el fotograma clave anterior (con AV1/VP9, varios segundos
          # antes) y gta_shorts.py calcula el inicio real como FIN − duración (section_start).
          f'-o "{gs.rel_path(out)}/sec_%(section_start)05d_%(section_end)05d.%(ext)s" "{url}"', "```", ""]
    rev = merge_ranges([(t - 35, t + 20) for t, _ in hpeaks] + [(a0 - 5, a0 + 40) for _, a0, _ in ops], 0, dur)
    if rev:
        secs2 = " ".join(f'--download-sections "*{mmss(x)}-{mmss(y)}"' for x, y in rev)
        L += ["Para revisar también los picos del heatmap y las opiniones:", "", "```bash",
              f'yt-dlp {" ".join(chr(34) + x + chr(34) if " " in x else x for x in YTDLP_EXTRA)} '
              f'-f "bv*[height<=1080][fps>50]+ba/bv*[height<=1080]+ba" --merge-output-format mp4 {secs2} '
              f'-o "{gs.rel_path(out)}/sec_%(section_start)05d_%(section_end)05d.%(ext)s" "{url}"', "```", ""]
    L += [f"Transcripción entera: `{gs.rel_path(out)}/transcripcion.txt` (bloques de 10 s). "
          "Siguiente paso: la guía `aprendizaje/de_enlace_a_clips.md` y la skill `enganche` antes de renderizar."]
    (out / "momentos.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"[ok] {out / 'momentos.md'}  ({len(cands)} candidatos)")
    for c in cands[:10]:
        print(f"  {c['rank']:>2}. {mmss(c['start'])}–{mmss(c['end'])}  {c['tipo']:<6} {c['score']:>6}  {c['category']:<20} "
              f"{('💬' + str(c['top_likes'])) if c['top_likes'] else ''}"
              f"{('  ⚠TikTok: ' + ', '.join(x.split(' (')[0] for x in c['tiktok'])) if c['tiktok'] else ''}")
    for t, v in extra_peaks:
        print(f"   + {mmss(t)}  pico del chat {v:.0%}: {' | '.join(chat_top(chat, t)[:3])}")
    for t, v in sorted(hpeaks):
        print(f"   + {mmss(t)}  pico del heatmap {v:.2f} sin candidato (mirar la imagen)")
    for n, a0, hit in ops:
        print(f"   + {mmss(a0)}  opinión sobre el juego ({', '.join(hit[:3])})")
    return author, out


if __name__ == "__main__":
    main()
