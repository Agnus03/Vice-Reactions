#!/usr/bin/env python3
"""comparar.py: «mismo momento, varios streamers». Monta un short con 3 streamers viviendo la misma escena de GTA VI.

Dos tipos de plano:
  · solo: cam de uno arriba y su juego abajo (como el resto del canal), con su número y su @.
  · tri:  las 3 caras a la vez arriba y el juego de uno abajo. Para el momento clave, sincronizado.

Uso:  python scripts/comparar.py receta.json [--larga] [--queue]
La receta la escribe el receta.sh de creadores/varios/fuentes/<tema>/ (ver ritual_lucia como ejemplo):
  nombre, hook, titulo, descripcion, cierre (texto final), promesa,
  fuentes: {clave: {video, vtt, url, inicio (segundo nominal de la sección), handle, color, cam, panel, juego?}}
  orden: [claves, de izquierda a derecha = 1, 2, 3]
  normal / larga: [ {solo: clave, de, a, fix?}
                    {tri: {clave: segundo_inicio, …}, dura, voz: clave (subtítulos), juego: clave, mezcla?: {clave: ganancia},
                     gritos?: [[t0, t1, clave, texto]], cierre?: true, fix?} ]
Los segundos son del archivo de cada fuente. `fix` cambia palabras sueltas del subtítulo: {"***": "c*ño"}.
Para sincronizar: correlación del audio del juego entre fuentes (--sync A@s B@s).
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

_spec = importlib.util.spec_from_file_location("gta_shorts", Path(__file__).with_name("gta_shorts.py"))
gs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gs)
W, H, TOP_H, BOT_H, FONT = gs.W, gs.H, gs.TOP_H, gs.BOT_H, gs.FONT
AUTOR, FPS, HOOK_SECS = "varios", 60, 4.5
JUEGO = {"x": 504, "y": 0, "w": 911, "h": 1080}


def sync(ff: str, a: str, b: str, dur: float = 14.0) -> None:
    """Desfase entre dos fuentes que muestran la misma cinemática (correlación de fase del audio)."""
    import numpy as np  # type: ignore

    def load(spec: str):
        f, s = spec.rsplit("@", 1)
        r = subprocess.run([ff, "-v", "error", "-ss", s, "-t", str(dur), "-i", f, "-ac", "1", "-ar", "8000", "-f",
                            "s16le", "-"], capture_output=True, check=True)
        return float(s), np.frombuffer(r.stdout, np.int16).astype(float)
    (sa, xa), (sb, xb) = load(a), load(b)
    n = 2 ** 18
    x = np.fft.rfft(xa, n) * np.conj(np.fft.rfft(xb, n))
    g = np.fft.irfft(x / (np.abs(x) + 1e-3 * np.abs(x).max()))
    m = int(8000 * dur / 2)
    g = np.concatenate([g[-m:], g[:m]])
    d = (int(np.argmax(np.abs(g))) - m) / 8000
    q = float(np.abs(g).max() / np.abs(g).std())
    print(f"B {sb:.2f} = A {sa + d:.2f}  (nitidez {q:.0f}; por debajo de ~12 no es fiable)")


def gain_db(ff: str, key: str, f: dict, segs: list[dict]) -> float:
    """Ganancia para igualar las voces entre fuentes (−16 LUFS), medida en el trozo que se usa de cada una."""
    if "_gain" not in f:
        spans = [(s["de"], s["a"]) if s.get("solo") == key else (s["tri"][key], s["tri"][key] + s["dura"])
                 for s in segs if s.get("solo") == key or "tri" in s]
        t0, t1 = min(x for x, _ in spans), max(y for _, y in spans)
        m = gs.loudnorm_measure(ff, Path(f["video"]), t0, t1 - t0, "aformat=sample_rates=48000:channel_layouts=stereo")
        f["_gain"] = -16.0 - float(m["input_i"])
        print(f"[info] {f['handle']}: {f['_gain']:+.1f} dB para igualar volúmenes")
    return f["_gain"]


def build(r: dict, version: str, out: Path, ass_out: Path) -> float:
    ff = gs.need("ffmpeg")
    src, orden, segs = r["fuentes"], r["orden"], r[version]
    num = {k: i + 1 for i, k in enumerate(orden)}
    tmp = Path(tempfile.mkdtemp(prefix="comparar_"))
    inputs: list[str] = []
    v, a, words, cuts, extra = [], [], [], [], []
    n_in, t = 0, 0.0
    pw = W // len(orden)

    def add(key: str, start: float, dur: float) -> int:
        nonlocal n_in
        p = Path(src[key]["video"])
        inputs.extend([*gs.hw_in(ff, p), "-ss", f"{start:.3f}", "-t", f"{dur:.3f}", "-i", str(p.resolve())])
        n_in += 1
        return n_in - 1

    def subs(key: str, start: float, dur: float, fix: dict) -> None:
        f = src[key]
        off = gs.section_start(Path(f["video"]), f["inicio"])
        for s, e, w in gs.vtt_words(Path(f["vtt"]), off, start, dur):
            w = fix.get(w, w)
            if w:
                words.append((t + s, t + min(e, dur), w))

    names = []  # rótulos: (t0, t1, x, y, texto, color, tamaño)
    for i, s in enumerate(segs):
        fix = s.get("fix", {})
        if "solo" in s:
            k, dur = s["solo"], s["a"] - s["de"]
            j = add(k, s["de"], dur)
            v.append(f"[{j}:v]fps={FPS},format=yuv420p,split[a{i}][b{i}];[a{i}]{gs.crop_expr(src[k]['cam'])},"
                     f"{gs.fill(W, TOP_H)}[t{i}];[b{i}]{gs.crop_expr(s.get('juego') or src[k].get('juego') or JUEGO)},"
                     f"{gs.fill(W, BOT_H)}[g{i}];[t{i}][g{i}]vstack,trim=duration={dur:.3f},setpts=PTS-STARTPTS[v{i}]")
            a.append(f"[{j}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={gain_db(ff, k, src[k], segs):.2f}dB,"
                     f"atrim=duration={dur:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,"
                     f"afade=t=out:st={dur - 0.04:.3f}:d=0.04[a_{i}]")
            subs(k, s["de"], dur, fix)
            names.append((t, t + dur, "40", f"{TOP_H - 92}", f"{num[k]}  {src[k]['handle']}", src[k]["color"], 50))
        else:
            dur, voz, juego = s["dura"], s.get("voz"), s["juego"]
            ix = {k: add(k, s["tri"][k], dur) for k in orden}
            chain, achain, parts, mix = [], [], "", ""
            for k in orden:
                j = ix[k]
                if k == juego:
                    chain.append(f"[{j}:v]fps={FPS},format=yuv420p,split[c{i}{k}][gm{i}]")
                else:
                    chain.append(f"[{j}:v]fps={FPS},format=yuv420p[c{i}{k}]")
                chain.append(f"[c{i}{k}]{gs.crop_expr(src[k]['panel'])},{gs.fill(pw, TOP_H)},"
                             f"drawbox=x=0:y=0:w=iw:h=ih:color={src[k]['color']}:t=8[p{i}{k}]")
                parts += f"[p{i}{k}]"
                g = s.get("mezcla", {}).get(k, 1.0 if k == voz else 0.35)
                achain.append(f"[{j}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
                             f"volume={gain_db(ff, k, src[k], segs):.2f}dB,volume={g}[m{i}{k}]")
                mix += f"[m{i}{k}]"
                names.append((t, t + dur, f"{(num[k] - 1) * pw}+({pw}-tw)/2", f"{TOP_H - 74}",
                              f"{num[k]} {src[k]['handle']}", src[k]["color"], 40))
            chain.append(f"{parts}hstack=inputs={len(orden)}[tp{i}]")
            chain.append(f"[gm{i}]{gs.crop_expr(src[juego].get('juego') or JUEGO)},{gs.fill(W, BOT_H)}[g{i}]")
            chain.append(f"[tp{i}][g{i}]vstack,trim=duration={dur:.3f},setpts=PTS-STARTPTS[v{i}]")
            v.append(";".join(chain))
            a.append(";".join(achain) + f";{mix}amix=inputs={len(orden)}:duration=longest:normalize=0,atrim=duration={dur:.3f},"
                     f"asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={dur - 0.04:.3f}:d=0.04[a_{i}]")
            if voz:
                subs(voz, s["tri"][voz], dur, fix)
            for t0, t1, k, txt in s.get("gritos", []):
                extra.append((t + t0, t + t1, (num[k] - 1) * pw + pw // 2, 470, txt, src[k]["color"]))
            if s.get("cierre"):
                r["_cierre"] = (t, t + dur)
        t += dur
        cuts.append(t)
    total = t

    # rótulos, gancho y cierre
    n = len(segs)
    v.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[st0]")
    last, z = "st0", 0

    def text(txt: str, size: int, x: str, y: str, en: str, style: str) -> None:
        nonlocal last, z
        z += 1
        v.append(f"[{last}]drawtext=fontfile='{FONT}':text='{gs.ff_text(txt)}':fontsize={size}:{style}:x={x}:y={y}:"
                 f"enable='{en}'[st{z}]")
        last = f"st{z}"
    for t0, t1, x, y, txt, col, size in names:
        text(txt, size, x, y, f"between(t,{t0:.3f},{t1 - 0.008:.3f})",
             f"fontcolor=white:borderw=3:bordercolor=black:box=1:boxcolor={col}@0.92:boxborderw=10")
    for lines, en in [(gs.hook_lines(r["hook"]), f"lt(t,{HOOK_SECS})"),
                      (r["cierre"], f"gte(t,{r['_cierre'][0]:.3f})" if "_cierre" in r else "0")]:
        size = min(78, int(1000 / (max(len(x) for x in lines) * 0.43)))
        for k, ln in enumerate(lines):
            text(ln, size, "(w-tw)/2", str(TOP_H + 60 + k * (size + 26)), en,
                 "fontcolor=white:borderw=7:bordercolor=black:box=1:boxcolor=black@0.35:boxborderw=18")

    # subtítulos (editables: si ya existe el .ass corregido, se usa)
    if not ass_out.exists():
        words.sort(key=lambda x: x[0])
        gs.make_ass(words, ass_out, TOP_H + 420, True, cuts)

        def ts(x: float) -> str:
            return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
        with ass_out.open("a", encoding="utf-8") as fh:
            for t0, t1, x, y, txt, _ in extra:
                fh.write(f"Dialogue: 1,{ts(t0)},{ts(t1)},Cap,,0,0,0,,{{\\pos({x},{y})\\fs62\\fscx20\\fscy20"
                         f"\\t(0,120,\\fscx100\\fscy100)}}{txt}\n")
    shutil.copy2(ass_out, tmp / "subs.ass")
    v.append(f"[{last}]subtitles=subs.ass,format=yuv420p[vout]")

    # audio aparte: se mezcla, se mide y se normaliza a −14 LUFS
    mixwav = tmp / "mix.wav"
    ag = ";".join(a) + ";" + "".join(f"[a_{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[aout]"
    gs.run([ff, "-y", "-v", "error", *inputs, "-filter_complex", ag, "-map", "[aout]", str(mixwav)], cwd=tmp)
    m = gs.loudnorm_measure(ff, mixwav, 0, total, "")
    ln = (f"loudnorm=I={gs.TARGET_LUFS}:TP={gs.TARGET_TP}:LRA={gs.TARGET_LRA}:measured_I={m['input_i']}:"
          f"measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
          f"offset={m['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.71:level=disabled:latency=1,"
          "aresample=48000")
    venc = (["-c:v", "h264_nvenc", "-preset", "p6", "-tune", "hq", "-rc", "vbr", "-cq", "21", "-b:v", "0"]
            if gs.nvenc_ok(ff) else ["-c:v", "libx264", "-preset", "slow", "-crf", "21"])
    gs.run([ff, "-y", "-hide_banner", "-v", "error", *inputs, "-i", str(mixwav), "-filter_complex", ";".join(v),
            "-map", "[vout]", "-map", f"{n_in}:a", "-af", ln, *venc, "-maxrate", "10M", "-bufsize", "20M",
            "-profile:v", "high", "-r", str(FPS), "-g", str(FPS * 2), "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
            "-ac", "2", "-t", f"{total:.3f}", "-movflags", "+faststart", str(out)], cwd=tmp)
    shutil.rmtree(tmp, ignore_errors=True)
    return total


def main() -> None:
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("receta", nargs="?")
    ap.add_argument("--larga", action="store_true", help="versión de TikTok (61–75 s): <nombre>_larga.mp4")
    ap.add_argument("--queue", action="store_true", help="dejar en creadores/varios/cola como pending_review")
    ap.add_argument("--sync", nargs=2, metavar=("A@SEG", "B@SEG"), help="desfase entre dos fuentes")
    x = ap.parse_args()
    if x.sync:
        return sync(gs.need("ffmpeg"), *x.sync)
    r = json.loads(Path(x.receta).read_text(encoding="utf-8"))
    version, name = ("larga", r["nombre"] + "_larga") if x.larga else ("normal", r["nombre"])
    shorts, cola = gs.autor_dir(AUTOR, "shorts"), gs.autor_dir(AUTOR, "cola")
    out = (shorts / f"{name}.mp4").resolve()
    dur = build(r, version, out, shorts / f"{name}.ass")
    print(f"[ok] {out}  ({dur:.1f}s)")
    if x.larga and not 60 < dur <= 90:
        print(f"[aviso] La larga dura {dur:.0f}s: TikTok solo paga vídeos de más de 60 s.")
    if not x.larga and dur > 60:
        print(f"[aviso] La normal dura {dur:.0f}s: en YouTube, ≤60 s.")
    claves = r["orden"]
    if x.queue:
        shutil.move(str(out), cola / out.name)
        out, qj = cola / out.name, cola / f"{r['nombre']}.json"
        meta = json.loads(qj.read_text(encoding="utf-8")) if qj.exists() else {}
        if x.larga:
            if not meta:
                sys.exit("[error] Renderiza antes la versión normal con --queue.")
            meta |= {"video_larga": out.name, "duracion_larga": round(dur, 1), "promesa_larga": r.get("promesa_larga")}
        else:
            tags = ["#GTA6", "#GTAVI", "#GTA", "#shorts", "#gaming", "#viral",
                    *("#" + r["fuentes"][k]["handle"].lstrip("@").lower() for k in claves)]
            meta |= {"video": out.name, "title": r["titulo"][:95], "description": "\n".join(
                [r["titulo"], r["descripcion"], "Créditos: " + " · ".join(r["fuentes"][k]["handle"] for k in claves),
                 "Vídeo completo: " + " · ".join(r["fuentes"][k]["url"] for k in claves), " ".join(tags)]),
                "source_url": r["fuentes"][claves[0]]["url"], "series": None, "part": None, "parts": None,
                "hashtags": tags, "category": "momentos", "streamer": AUTOR, "duracion": round(dur, 1),
                "platforms": ["youtube", "tiktok", "instagram", "facebook"], "status": "pending_review"}
        qj.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[ok] En cola: {out} (pending_review)")
    gs.log_short({"name": name, "date": datetime.now().isoformat(timespec="seconds"), "streamer": AUTOR,
                  "streamers": claves, "formato": "comparativa", "category": "momentos", "duration": round(dur, 2),
                  "hook": r["hook"], "hook_type": "otro", "first_shot": "cara", "title": r["titulo"],
                  "promesa": r.get("promesa_larga" if x.larga else "promesa"), "version": version,
                  "output": gs.rel_path(out)})


if __name__ == "__main__":
    main()
