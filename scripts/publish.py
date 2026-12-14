#!/usr/bin/env python3
"""publish.py: publica los shorts aprobados en YouTube, TikTok, Instagram y Facebook (APIs oficiales).

Colas por autor:  creadores/<autor>/cola/<name>.mp4 + .json   (los crea gta_shorts.py --queue, en pending_review)
  publish.py review                              lista todas las colas
  publish.py approve <name>... | --autor X --todos   (solo el usuario, tras ver los vídeos) -> approved
  publish.py reject <name>...
  publish.py run [--dry-run] [--limit N] [--only youtube tiktok ...] [--log]
                                                 sube los aprobados (por orden de aprobación; las partes de una
                                                 serie, en orden) -> creadores/<autor>/publicados/
  publish.py tiktok-semana [--desde AAAA-MM-DD] [--abrir]
                                                 TikTok no publica solo (no aprueba apps privadas): prepara la
                                                 carpeta de la semana con los vídeos numerados, sus textos y la
                                                 hora (12:00 / 19:00) para programarlos en TikTok Studio

Backends (publish_config.json -> routes):
  youtube      YouTube Data API v3 (OAuth).           secrets/client_secret.json + secrets/youtube_token.json
  instagram    Graph API: Reels con subida resumable.  secrets/meta.json   (lo crea: python scripts/auth.py meta)
  facebook     Graph API: Reels de la página.          secrets/meta.json
  tiktok       Content Posting API (inbox o direct).   secrets/tiktok.json (lo crea: python scripts/auth.py tiktok)
  upload-post  alternativa de pago (UPLOAD_POST_API_KEY / UPLOAD_POST_USER en secrets/.env)
Conectar las cuentas: ver secrets/LEEME.md. Las claves y tokens solo viven en secrets/.
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import math
import os
import re
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECRETS = ROOT / "secrets"
CONFIG = ROOT / "publish_config.json"
LOGS = ROOT / "logs"
# upload: subir. readonly: confirmar el canal autorizado y si Google dejó el vídeo bloqueado en privado.
YT_SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube.readonly"]
UPLOAD_POST_URL = "https://api.upload-post.com/api/upload"
TIKTOK_API = "https://open.tiktokapis.com/v2"
PLATFORMS = ["youtube", "tiktok", "instagram", "facebook"]

_spec = importlib.util.spec_from_file_location("gta_shorts", Path(__file__).with_name("gta_shorts.py"))
gs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gs)

DEFAULT_CONFIG = {
    # TikTok va a null: no aprueba apps de uso privado, así que se programa a mano en TikTok Studio
    # con el pack semanal (publish.py tiktok-semana). "tiktok" = borradores por API; "upload-post" = de pago.
    "routes": {"youtube": "youtube", "tiktok": None, "instagram": "instagram", "facebook": "facebook"},
    # horas (locales): cada subida ocupa la siguiente hora libre y YouTube la publica solo (publishAt), con el PC
    # apagado o no. Sin "horas", o con run --ya, salen en el momento.
    "youtube": {"privacy": "public", "category_id": "20", "made_for_kids": False, "horas": ["12:00", "19:00"]},
    # inbox: el vídeo llega como borrador a la app de TikTok y se publica desde el móvil (sirve sin auditoría).
    # direct: publica directamente; sin auditoría de TikTok solo deja SELF_ONLY (privado).
    "tiktok": {"mode": "inbox", "privacy_level": "PUBLIC_TO_EVERYONE"},
    # Pack semanal para programar en TikTok Studio. La carpeta está fuera de OneDrive para no gastar espacio.
    "tiktok_studio": {"carpeta": "~/Videos/Vice Reactions TikTok", "horas": ["12:00", "19:00"], "dias": 7},
    "graph_version": "v23.0",
    "max_per_run": 1,
    # Al salir en todas sus redes, el mp4 se borra (el .json con los enlaces se queda en publicados/).
    "borrar_tras_publicar": True,
}


# ---------------------------------------------------------------- utilidades
def load_env() -> None:
    env = SECRETS / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"'))


def load_config() -> dict:
    if not CONFIG.exists():
        CONFIG.write_text(json.dumps(DEFAULT_CONFIG, indent=2), encoding="utf-8")
        print(f"[info] Creado {CONFIG.name} con valores por defecto.")
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    for k, v in DEFAULT_CONFIG.items():
        cfg.setdefault(k, v)
        if isinstance(v, dict):
            for kk, vv in v.items():
                cfg[k].setdefault(kk, vv)
    return cfg


def read_secret(name: str) -> dict:
    p = SECRETS / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def write_secret(name: str, data: dict) -> None:
    SECRETS.mkdir(exist_ok=True)
    (SECRETS / name).write_text(json.dumps(data, indent=2), encoding="utf-8")


def scrub(text: str, *secrets: str | None) -> str:
    """Quita tokens de los mensajes de error antes de imprimirlos o guardarlos."""
    for s in secrets:
        if s and len(s) > 8:
            text = text.replace(s, "***")
    return text


def now_iso() -> str:
    return dt.datetime.now().isoformat(timespec="seconds")


def items(status: str | None = None) -> list[tuple[Path, dict]]:
    out = []
    for q in gs.all_dirs("cola"):
        for p in sorted(q.glob("*.json")):
            meta = json.loads(p.read_text(encoding="utf-8"))
            if status is None or meta.get("status") == status:
                out.append((p, meta))
    return out


def save(p: Path, meta: dict) -> None:
    p.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")


def find(name: str) -> tuple[Path, dict]:
    stem = Path(name).stem
    hits = [q / f"{stem}.json" for q in gs.all_dirs("cola") if (q / f"{stem}.json").exists()]
    if not hits:
        sys.exit(f"[error] No existe {stem}.json en ninguna cola (creadores/*/cola/).")
    return hits[0], json.loads(hits[0].read_text(encoding="utf-8"))


def author_of(p: Path) -> str:
    return p.parent.parent.name


def video_for(p: Path, m: dict, platform: str, cfg: dict | None = None) -> Path:
    """Vídeo que se sube a esa red. Si el short tiene versión larga (`video_larga`, 61–75 s), va a las redes de
    `version_larga_en` (por defecto TikTok, Instagram y Facebook: TikTok solo paga vídeos de más de 1 min).
    YouTube usa la normal (≤45–60 s): allí los de más de 1 min rinden menos y arriesgan Content ID."""
    larga = m.get("video_larga")
    redes = (cfg or load_config()).get("version_larga_en", ["tiktok", "instagram", "facebook"])
    if larga and platform in redes and (p.parent / larga).exists():
        return p.parent / larga
    return p.parent / m["video"]


def all_videos(p: Path, m: dict) -> list[Path]:
    """Todos los archivos del short (normal y, si la hay, larga)."""
    return [p.parent / m[k] for k in ("video", "video_larga") if m.get(k)]


def caption(meta: dict, platform: str) -> tuple[str, str]:
    """(título, texto). El texto de la cola ya empieza por el título e incluye crédito, enlace y hashtags."""
    title = meta.get("title", "")
    desc = meta.get("description", "") or title
    override = meta.get("per_platform", {}).get(platform, {})
    title = override.get("title", title)
    desc = override.get("description", desc)
    if platform == "youtube":
        if "#shorts" not in (title + desc).lower():
            desc += "\n#Shorts"
    else:  # #shorts es de YouTube: en TikTok, Instagram y Facebook sobra
        desc = re.sub(r"[ \t]*#shorts\b", "", desc, flags=re.I)
        if not override.get("description"):
            # formato corto que usa el usuario en TikTok (10 dic): título + 1 frase + crédito + hashtags, en una línea
            lines = [x.strip() for x in desc.split("\n") if x.strip() and not x.startswith("Vídeo completo")]
            if len(lines) >= 3 and lines[1] != title and not lines[1].startswith("Créditos"):
                m = re.match(r"(.+?[.!?])(\s|$)", lines[1])
                lines[1] = m.group(1) if m else lines[1]
            desc = " ".join(lines)
    return title[:100], desc[:2200]


def http_json(r) -> dict:
    try:
        return r.json()
    except ValueError:
        return {"raw": r.text[:300]}


# ---------------------------------------------------------------- YouTube
class PermisoCaducado(RuntimeError):
    """El permiso de YouTube ya no vale: no es culpa del short, así que no cuenta como intento fallido."""


def yt_service(interactive: bool = False):
    try:
        from google.auth.exceptions import RefreshError
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
        from googleapiclient.discovery import build
    except ImportError:
        sys.exit("[error] pip install google-api-python-client google-auth-oauthlib")
    secret = SECRETS / "client_secret.json"
    token = SECRETS / "youtube_token.json"
    creds = None
    if token.exists():  # un token con menos permisos de los que pide el script obliga a autorizar de nuevo
        granted = set(json.loads(token.read_text(encoding="utf-8")).get("scopes") or [])
        if set(YT_SCOPES) <= granted:
            creds = Credentials.from_authorized_user_file(str(token), YT_SCOPES)
    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
            token.write_text(creds.to_json(), encoding="utf-8")
        except RefreshError:  # caducado (app de Google en "Prueba": 7 días) o retirado: hay que autorizar de nuevo
            creds = None
            if not interactive:
                raise PermisoCaducado(
                    "el permiso de YouTube ha caducado: ejecuta  python scripts/auth.py youtube  (si pasa cada 7 días, "
                    "la app sigue en 'Prueba': publícala en Google Cloud, ver secrets/LEEME.md)") from None
    if not creds or not creds.valid:
        if not interactive:
            raise RuntimeError("YouTube no está conectado: ejecuta  python scripts/auth.py youtube")
        if not secret.exists():
            raise RuntimeError("Falta secrets/client_secret.json (ver secrets/LEEME.md)")
        creds = InstalledAppFlow.from_client_secrets_file(str(secret), YT_SCOPES).run_local_server(port=0)
        token.write_text(creds.to_json(), encoding="utf-8")
    return build("youtube", "v3", credentials=creds)


def publish_youtube(video: Path, meta: dict, cfg: dict) -> dict:
    from googleapiclient.http import MediaFileUpload
    title, desc = caption(meta, "youtube")
    yc = cfg["youtube"]
    body = {
        "snippet": {"title": title, "description": desc,
                    "tags": [h.lstrip("#") for h in meta.get("hashtags", [])],
                    "categoryId": yc.get("category_id", "20")},
        "status": {"privacyStatus": yc.get("privacy", "public"),
                   "selfDeclaredMadeForKids": yc.get("made_for_kids", False)},
    }
    if meta.get("publish_at"):  # ISO 8601 UTC; YouTube exige private hasta esa hora
        body["status"].update(privacyStatus="private", publishAt=meta["publish_at"])
    req = yt_service().videos().insert(part="snippet,status", body=body,
                                       media_body=MediaFileUpload(str(video), chunksize=-1, resumable=True))
    resp = None
    while resp is None:
        _, resp = req.next_chunk()
    res = {"id": resp["id"], "url": f"https://youtube.com/shorts/{resp['id']}",
           "privacy": resp.get("status", {}).get("privacyStatus")}
    if body["status"]["privacyStatus"] == "public" and res["privacy"] != "public":
        res["aviso"] = ("Google lo dejó en privado (app sin auditar). Pásalo a público en YouTube Studio "
                        "hasta que aprueben la auditoría de la API.")
    if meta.get("publish_at"):
        res["publish_at"] = meta["publish_at"]
        if not resp.get("status", {}).get("publishAt"):
            res["aviso"] = "YouTube no ha confirmado la hora programada: compruébala en YouTube Studio."
    return res


# ---------------------------------------------------------------- Meta (Instagram + página de Facebook)
def meta_creds() -> dict:
    m = read_secret("meta.json")
    if not m.get("page_token"):
        raise RuntimeError("Instagram/Facebook no están conectados: ejecuta  python scripts/auth.py meta")
    return m


def graph(method: str, path: str, token: str, cfg: dict, **kw) -> dict:
    import requests
    url = path if path.startswith("http") else f"https://graph.facebook.com/{cfg['graph_version']}/{path.lstrip('/')}"
    headers = {"Authorization": f"Bearer {token}", **kw.pop("headers", {})}
    try:
        r = requests.request(method, url, headers=headers, timeout=kw.pop("timeout", 120), **kw)
    except requests.RequestException as e:
        raise RuntimeError(scrub(f"Graph {path}: {e}", token)) from None
    j = http_json(r)
    if r.status_code >= 300 or (isinstance(j, dict) and "error" in j):
        raise RuntimeError(scrub(f"Graph {path}: HTTP {r.status_code} {json.dumps(j)[:400]}", token))
    return j


def rupload(url: str, video: Path, token: str, cfg: dict) -> dict:
    size = video.stat().st_size
    with video.open("rb") as fh:
        return graph("POST", url, token, cfg, data=fh, timeout=1800,
                     headers={"Authorization": f"OAuth {token}", "offset": "0", "file_size": str(size),
                              "Content-Type": "application/octet-stream"})


def publish_instagram(video: Path, meta: dict, cfg: dict) -> dict:
    m = meta_creds()
    tok, ig = m["page_token"], m["ig_user_id"]
    _, text = caption(meta, "instagram")
    c = graph("POST", f"{ig}/media", tok, cfg,
              data={"media_type": "REELS", "upload_type": "resumable", "caption": text, "share_to_feed": "true"})
    cid = c["id"]
    up_url = c.get("uri") or f"https://rupload.facebook.com/ig-api-upload/{cfg['graph_version']}/{cid}"
    rupload(up_url, video, tok, cfg)
    for _ in range(90):  # Instagram procesa el vídeo antes de dejar publicarlo
        st = graph("GET", cid, tok, cfg, params={"fields": "status_code,status"})
        if st.get("status_code") == "FINISHED":
            break
        if st.get("status_code") in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Instagram rechazó el vídeo: {st}")
        time.sleep(10)
    else:
        raise RuntimeError("Instagram tardó más de 15 min en procesar el vídeo")
    pub = graph("POST", f"{ig}/media_publish", tok, cfg, data={"creation_id": cid})
    link = graph("GET", pub["id"], tok, cfg, params={"fields": "permalink"}).get("permalink", "")
    return {"id": pub["id"], "url": link}


def publish_facebook(video: Path, meta: dict, cfg: dict) -> dict:
    m = meta_creds()
    tok, page = m["page_token"], m["page_id"]
    _, text = caption(meta, "facebook")
    start = graph("POST", f"{page}/video_reels", tok, cfg, data={"upload_phase": "start"})
    vid = start["video_id"]
    rupload(start.get("upload_url") or f"https://rupload.facebook.com/video-upload/{cfg['graph_version']}/{vid}",
            video, tok, cfg)
    graph("POST", f"{page}/video_reels", tok, cfg,
          data={"upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED", "description": text})
    return {"id": vid, "url": f"https://www.facebook.com/reel/{vid}"}


# ---------------------------------------------------------------- TikTok
def tiktok_token() -> str:
    import requests
    t = read_secret("tiktok.json")
    if not t.get("access_token"):
        raise RuntimeError("TikTok no está conectado: ejecuta  python scripts/auth.py tiktok")
    if time.time() > t.get("expires_at", 0) - 300:  # el access token dura 24 h: se renueva con el refresh token
        key, secret = os.environ.get("TIKTOK_CLIENT_KEY"), os.environ.get("TIKTOK_CLIENT_SECRET")
        if not key or not secret:
            raise RuntimeError("Faltan TIKTOK_CLIENT_KEY / TIKTOK_CLIENT_SECRET en secrets/.env")
        r = requests.post(f"{TIKTOK_API}/oauth/token/", timeout=60,
                          headers={"Content-Type": "application/x-www-form-urlencoded"},
                          data={"client_key": key, "client_secret": secret, "grant_type": "refresh_token",
                                "refresh_token": t["refresh_token"]})
        j = http_json(r)
        if r.status_code >= 300 or "access_token" not in j:
            raise RuntimeError(scrub(f"TikTok no renovó el token: {json.dumps(j)[:300]}", t.get("refresh_token"), secret)
                               + "  → vuelve a ejecutar  python scripts/auth.py tiktok")
        t.update(access_token=j["access_token"], refresh_token=j.get("refresh_token", t["refresh_token"]),
                 expires_at=time.time() + j.get("expires_in", 86400),
                 refresh_expires_at=time.time() + j.get("refresh_expires_in", 0) if j.get("refresh_expires_in")
                 else t.get("refresh_expires_at"))
        write_secret("tiktok.json", t)
    return t["access_token"]


def tiktok_call(path: str, token: str, body: dict) -> dict:
    import requests
    r = requests.post(f"{TIKTOK_API}/{path.lstrip('/')}", json=body, timeout=60,
                      headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8"})
    j = http_json(r)
    err = (j.get("error") or {}) if isinstance(j, dict) else {}
    if r.status_code >= 300 or (err.get("code") not in (None, "ok")):
        raise RuntimeError(scrub(f"TikTok {path}: HTTP {r.status_code} {json.dumps(j)[:400]}", token))
    return j.get("data", {})


def publish_tiktok(video: Path, meta: dict, cfg: dict) -> dict:
    import requests
    tc = cfg["tiktok"]
    tok = tiktok_token()
    size = video.stat().st_size
    # Trozos de 10 MB (TikTok: 5–64 MB por trozo; el último absorbe el resto). Un solo trozo si cabe en 64 MB.
    chunk = size if size <= 64 * 1024 * 1024 else 10 * 1024 * 1024
    count = max(1, size // chunk)
    source = {"source": "FILE_UPLOAD", "video_size": size, "chunk_size": chunk, "total_chunk_count": count}
    if tc.get("mode") == "direct":
        _, text = caption(meta, "tiktok")
        opts = tiktok_call("post/publish/creator_info/query/", tok, {}).get("privacy_level_options", [])
        privacy = tc.get("privacy_level", "PUBLIC_TO_EVERYONE")
        if privacy not in opts:
            privacy = "SELF_ONLY" if "SELF_ONLY" in opts else (opts[0] if opts else "SELF_ONLY")
        data = tiktok_call("post/publish/video/init/", tok, {
            "post_info": {"title": text, "privacy_level": privacy, "disable_duet": False,
                          "disable_comment": False, "disable_stitch": False, "video_cover_timestamp_ms": 1000},
            "source_info": source})
    else:
        privacy = None
        data = tiktok_call("post/publish/inbox/video/init/", tok, {"source_info": source})
    pid, up = data["publish_id"], data["upload_url"]
    with video.open("rb") as fh:
        for i in range(count):
            a = i * chunk
            b = size - 1 if i == count - 1 else a + chunk - 1
            fh.seek(a)
            r = requests.put(up, data=fh.read(b - a + 1), timeout=900,
                             headers={"Content-Type": "video/mp4", "Content-Range": f"bytes {a}-{b}/{size}"})
            if r.status_code >= 300:
                raise RuntimeError(f"TikTok rechazó el trozo {i + 1}/{count}: HTTP {r.status_code} {r.text[:200]}")
    status = "?"
    for _ in range(30):
        status = tiktok_call("post/publish/status/fetch/", tok, {"publish_id": pid}).get("status", "?")
        if status in ("SEND_TO_USER_INBOX", "PUBLISH_COMPLETE", "FAILED"):
            break
        time.sleep(5)
    if status == "FAILED":
        raise RuntimeError("TikTok marcó la subida como FAILED")
    res = {"id": pid, "status": status}
    if tc.get("mode") != "direct":
        res["aviso"] = "Borrador en la bandeja de TikTok: ábrelo en la app, pega el texto y publícalo."
        res["texto"] = caption(meta, "tiktok")[1]
    elif privacy != "PUBLIC_TO_EVERYONE":
        res["aviso"] = f"Publicado como {privacy}: la app aún no está auditada por TikTok."
    return res


# ---------------------------------------------------------------- Upload-Post (alternativa de pago)
def publish_upload_post(video: Path, meta: dict, platforms: list[str]) -> dict:
    import requests
    key, user = os.environ.get("UPLOAD_POST_API_KEY"), os.environ.get("UPLOAD_POST_USER")
    if not key or not user:
        raise RuntimeError("Faltan UPLOAD_POST_API_KEY / UPLOAD_POST_USER en secrets/.env")
    title, desc = caption(meta, platforms[0])
    data = [("user", user), ("title", title), ("description", desc)]
    data += [("platform[]", p) for p in platforms]
    with video.open("rb") as fh:
        r = requests.post(UPLOAD_POST_URL, headers={"Authorization": f"Apikey {key}"},
                          data=data, files={"video": (video.name, fh, "video/mp4")}, timeout=900)
    if r.status_code >= 300:
        raise RuntimeError(scrub(f"Upload-Post HTTP {r.status_code}: {r.text[:300]}", key))
    return http_json(r)


BACKENDS = {"youtube": publish_youtube, "instagram": publish_instagram,
            "facebook": publish_facebook, "tiktok": publish_tiktok}


# ---------------------------------------------------------------- comandos
def cmd_review(_a) -> None:
    rows = items()
    if not rows:
        print("Cola vacía.")
        return
    for p, m in sorted(rows, key=lambda pm: (author_of(pm[0]), pm[0].stem)):
        done = [k for k, v in m.get("results", {}).items() if v.get("ok")]
        print(f"{m.get('status', '?'):15} {author_of(p):10} {p.stem:28} {m.get('title', '')[:55]}"
              + (f"  [publicado: {', '.join(done)}]" if done else ""))


def cmd_approve(a) -> None:
    if a.todos:
        targets = [(p, m) for p, m in items("pending_review") if not a.autor or author_of(p) == gs.autor_key(a.autor)]
        if not targets:
            print("No hay nada pendiente de revisión" + (f" de {a.autor}." if a.autor else "."))
            return
    elif a.names:
        targets = [find(n) for n in a.names]
    else:
        sys.exit("[error] Indica los nombres o usa --todos [--autor X].")
    base = now_iso()
    for i, (p, m) in enumerate(targets):
        if not (p.parent / m["video"]).exists():
            sys.exit(f"[error] Falta el vídeo {m['video']} en {gs.rel_path(p.parent)}")
        m["status"] = "approved"
        m["approved_at"] = f"{base}.{i:03d}"  # mismo segundo: el sufijo conserva el orden en que se aprobaron (run)
        m["attempts"] = 0
        if a.at:
            m["publish_at"] = a.at
        save(p, m)
        print(f"[ok] {author_of(p)}/{p.stem} -> approved")


def cmd_revisar(a) -> None:
    """Página local para ver los pendientes de revisión y decidir; genera la orden de aprobar/descartar."""
    import html as h
    rows = sorted(items("pending_review") + (items("approved") if a.aprobados else []), key=lambda pm: (author_of(pm[0]), pm[1].get("series") or pm[0].stem,
                                                          pm[1].get("part") or 0))
    if a.autor:
        rows = [(p, m) for p, m in rows if author_of(p) == gs.autor_key(a.autor)]
    if not rows:
        print("No hay nada pendiente de revisión.")
        return
    cards = []
    for p, m in rows:
        vids = [("YouTube" if m.get("video_larga") else "", (p.parent / m["video"]).resolve().as_uri())]
        if m.get("video_larga") and (p.parent / m["video_larga"]).exists():
            vids.append(("TikTok · Instagram (larga)", (p.parent / m["video_larga"]).resolve().as_uri()))
        videos_html = "".join(f'<figure><video src="{u}" controls preload="metadata" playsinline></video>'
                              + (f"<figcaption>{h.escape(lbl)} · <span class=\"dur\">…</span></figcaption>" if lbl else "")
                              + "</figure>" for lbl, u in vids)
        serie = f"Serie «{m['series']}» · parte {m['part']}/{m.get('parts', '?')}" if m.get("series") else "Short suelto"
        if m.get("status") == "approved":
            serie += " · ✅ ya aprobado"
        cards.append(f"""
<section class="card" data-name="{h.escape(p.stem)}" data-series="{h.escape(m.get('series') or '')}">
  <div class="vids">{videos_html}</div>
  <div class="info">
    <p class="meta">{h.escape(author_of(p))} · {h.escape(serie)}{"" if m.get("video_larga") else ' · <span class="dur">…</span>'}</p>
    <h2>{h.escape(m.get('title', p.stem))}</h2>
    <pre>{h.escape(caption(m, 'instagram')[1])}</pre>
    <code>{h.escape(p.stem)}</code>
    <div class="pick">
      <label><input type="radio" name="{h.escape(p.stem)}" value="ok"> ✅ Aprobar</label>
      <label><input type="radio" name="{h.escape(p.stem)}" value="no"> ❌ Descartar</label>
      <label><input type="radio" name="{h.escape(p.stem)}" value="" checked> Sin decidir</label>
    </div>
  </div>
</section>""")
    page = LOGS / "revisar.html"
    LOGS.mkdir(exist_ok=True)
    page.write_text(f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Revisar shorts</title>
<style>
:root{{--bg:#140a1f;--card:#22112f;--ink:#f6eefe;--mute:#b9a6cc;--acc:#ff3d7f;--ok:#2fd3c5;--line:#3a2250}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 system-ui,Segoe UI,sans-serif}}
main{{max-width:980px;margin:0 auto;padding:20px 16px 200px}} h1{{font-size:22px;margin:0 0 4px}} h2{{font-size:18px;margin:4px 0 8px}}
.lead{{color:var(--mute);margin:0 0 10px}}
.card{{display:flex;gap:16px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;margin:14px 0}}
.card.ok{{border-color:var(--ok)}} .card.no{{opacity:.5}}
video{{width:240px;aspect-ratio:9/16;background:#000;border-radius:8px;flex:none}}
.vids{{display:flex;gap:10px;flex:none}} figure{{margin:0}} figcaption{{color:var(--mute);font-size:12px;text-align:center;margin-top:4px}}
.info{{flex:1;min-width:0}} .meta{{color:var(--mute);margin:0;font-size:13px}}
pre{{white-space:pre-wrap;background:#0e0716;border:1px solid var(--line);border-radius:8px;padding:8px;font:13px/1.4 inherit;margin:0 0 8px}}
code{{color:var(--mute);font-size:12px}} .pick{{display:flex;gap:14px;flex-wrap:wrap;margin-top:10px}} .pick label{{cursor:pointer}}
footer{{position:fixed;left:0;right:0;bottom:0;background:#0e0716ee;border-top:1px solid var(--line);padding:10px 16px}}
footer div{{max-width:980px;margin:0 auto;display:flex;gap:10px;align-items:center}}
footer textarea{{flex:1;height:58px;background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:6px;font:13px monospace}}
button{{background:var(--acc);color:#fff;border:0;border-radius:8px;padding:10px 14px;font-weight:700;cursor:pointer}}
button.copied{{background:var(--ok);color:#0e0716}}
@media (max-width:640px){{.card{{flex-direction:column}} .vids{{flex-direction:column}} video{{width:100%}}}}
</style></head><body><main>
<h1>Revisar {len(rows)} shorts</h1>
<p class="lead">Mira cada uno, marca ✅ o ❌ y, al final, pulsa <b>Copiar</b> y pega el resultado en el chat con Claude.
En las series, aprueba todas las partes o ninguna: se publican en orden.</p>
{''.join(cards)}
</main>
<footer><div><textarea readonly id="out"></textarea><button type="button" id="copy">Copiar</button></div></footer>
<script>
const out = document.getElementById("out");
function update() {{
  const ok = [], no = [];
  document.querySelectorAll(".card").forEach(c => {{
    const v = (c.querySelector("input:checked") || {{}}).value || "";
    c.classList.toggle("ok", v === "ok"); c.classList.toggle("no", v === "no");
    if (v === "ok") ok.push(c.dataset.name); if (v === "no") no.push(c.dataset.name);
  }});
  out.value = "Aprobar: " + (ok.join(" ") || "—") + "\\nDescartar: " + (no.join(" ") || "—");
}}
document.querySelectorAll("input").forEach(i => i.addEventListener("change", update));
document.querySelectorAll("video").forEach(v => v.addEventListener("loadedmetadata", () => {{
  const d = (v.closest("figure") || v.closest(".card")).querySelector(".dur") || v.closest(".card").querySelector(".dur");
  if (d) d.textContent = Math.round(v.duration) + " s";
}}));
document.getElementById("copy").addEventListener("click", async e => {{
  try {{ await navigator.clipboard.writeText(out.value); }} catch (err) {{ out.select(); document.execCommand("copy"); }}
  e.target.textContent = "¡Copiado!"; e.target.classList.add("copied");
  setTimeout(() => {{ e.target.textContent = "Copiar"; e.target.classList.remove("copied"); }}, 1500);
}});
update();
</script></body></html>""", encoding="utf-8")
    print(f"[ok] {len(rows)} shorts para revisar → {gs.rel_path(page)}")
    if a.abrir:
        os.startfile(page)  # noqa: S606 (solo Windows)


def cmd_reject(a) -> None:
    for name in a.names:
        p, m = find(name)
        m["status"] = "rejected"
        save(p, m)
        print(f"[ok] {p.stem} -> rejected")


# ---------------------------------------------------------------- TikTok Studio (pack semanal)
DIAS = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]


def _tiktok_candidates(rehacer_pack: str | None) -> list[tuple[Path, dict]]:
    """Aprobados o ya publicados en otras redes que aún no están en TikTok ni en un pack
    (con --rehacer vuelven a entrar los del pack que se rehace)."""
    out = []
    for sub in ("publicados", "cola"):
        for d in gs.all_dirs(sub):
            for p in sorted(d.glob("*.json")):
                m = json.loads(p.read_text(encoding="utf-8"))
                if m.get("status") not in ("approved", "published") or "tiktok" not in m.get("platforms", PLATFORMS):
                    continue
                pack = (m.get("tiktok_studio") or {}).get("pack")
                if (m.get("results", {}).get("tiktok") or {}).get("ok") or (pack and pack != rehacer_pack):
                    continue
                if video_for(p, m, "tiktok").exists():
                    out.append((p, m))
    # primero lo ya publicado en las otras redes, luego la cola en el mismo orden que run (aprobación, serie, parte)
    return sorted(out, key=lambda pm: (pm[1].get("status") != "published", pm[1].get("published_at") or "",
                                       pm[1].get("approved_at") or "", pm[1].get("series") or "",
                                       pm[1].get("part") or 0, pm[0].stem))


def _slots(desde: dt.date, dias: int, horas: list[str]) -> list[dt.datetime]:
    out, limite = [], dt.datetime.now() + dt.timedelta(minutes=30)  # TikTok pide al menos 15 min de margen
    for i in range(dias):
        for h in sorted(horas):
            hh, mm = map(int, h.split(":"))
            t = dt.datetime.combine(desde + dt.timedelta(days=i), dt.time(hh, mm))
            if t >= limite:
                out.append(t)
    return out


def huecos_youtube(cfg: dict):
    """Horas libres para YouTube (hora local), de la más próxima en adelante: como mucho len(horas) Shorts al día,
    contando los que ya salieron ese día y los que están programados."""
    horas = cfg["youtube"].get("horas") or []
    usadas: set[dt.datetime] = set()
    por_dia: dict[dt.date, int] = {}
    for sub in ("cola", "publicados"):
        for d in gs.all_dirs(sub):
            for q in d.glob("*.json"):
                r = json.loads(q.read_text(encoding="utf-8")).get("results", {}).get("youtube") or {}
                if not r.get("ok"):
                    continue
                resp = r.get("response") if isinstance(r.get("response"), dict) else {}
                if resp.get("publish_at"):
                    t = dt.datetime.fromisoformat(resp["publish_at"].replace("Z", "+00:00"))
                    t = t.astimezone().replace(tzinfo=None)
                    usadas.add(t)
                else:
                    t = dt.datetime.fromisoformat(r["at"])
                por_dia[t.date()] = por_dia.get(t.date(), 0) + 1
    dia = dt.date.today()
    while horas:
        for t in _slots(dia, 1, horas):
            if t not in usadas and por_dia.get(dia, 0) < len(horas):
                por_dia[dia] = por_dia.get(dia, 0) + 1
                yield t
        dia += dt.timedelta(days=1)


def _etiqueta(t: dt.datetime) -> str:
    return f"{DIAS[t.weekday()]} {t.day} {MESES[t.month - 1]} · {t:%H:%M}"


def _pack_html(rows: list[dict], carpeta: Path, modo: str = "programar") -> str:
    import html as h
    hecho = "Programado" if modo == "programar" else "Subido"
    cards = []
    for r in rows:
        cards.append(f"""
<section class="card" data-id="{h.escape(r['archivo'])}">
  <header><span class="n">{r['n']:02d}</span><span class="when">{h.escape(r['cuando'])}</span>
    <label class="done"><input type="checkbox"> {hecho}</label></header>
  <p class="file">📁 <code>{h.escape(r['archivo'])}</code> <small>({h.escape(r['autor'])}{h.escape(r['serie'])})</small></p>
  <textarea readonly rows="5">{h.escape(r['texto'])}</textarea>
  <button type="button">Copiar descripción</button>
</section>""")
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Programar TikTok</title>
<style>
:root{{--bg:#140a1f;--card:#22112f;--ink:#f6eefe;--mute:#b9a6cc;--acc:#ff3d7f;--ok:#2fd3c5;--line:#3a2250}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 system-ui,Segoe UI,sans-serif}}
main{{max-width:760px;margin:0 auto;padding:20px 16px 60px}} h1{{font-size:22px;margin:0 0 6px}}
ol{{color:var(--mute);padding-left:20px}} a{{color:var(--acc)}} code{{font-size:13px;word-break:break-all}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;margin:14px 0}}
.card.is-done{{opacity:.45}} header{{display:flex;gap:10px;align-items:center;flex-wrap:wrap}}
.n{{background:var(--acc);color:#fff;border-radius:8px;padding:2px 8px;font-weight:700}}
.when{{font-weight:700;font-size:17px}} .done{{margin-left:auto;color:var(--mute);cursor:pointer}}
.file{{margin:8px 0;color:var(--mute)}} textarea{{width:100%;background:#0e0716;color:var(--ink);border:1px solid var(--line);
border-radius:8px;padding:8px;font:inherit;resize:vertical}}
button{{margin-top:8px;background:var(--acc);color:#fff;border:0;border-radius:8px;padding:8px 14px;font-weight:700;cursor:pointer}}
button.copied{{background:var(--ok);color:#0e0716}}
</style></head><body><main>
<h1>{"Programar" if modo == "programar" else "Subir"} {len(rows)} shorts{" en TikTok" if modo == "programar" else ""}</h1>
<p style="color:var(--mute)">Carpeta de los vídeos: <code>{h.escape(str(carpeta))}</code></p>
<ol>
  <li>Abre <a href="https://www.tiktok.com/tiktokstudio/upload" target="_blank" rel="noopener">TikTok Studio → Subir</a> con la cuenta <b>vicereactionsco</b>.</li>
  <li>Elige el vídeo con el número de la tarjeta (están en orden en la carpeta; las series, parte 1 antes que la 2).</li>
  <li>Pulsa <b>Copiar descripción</b> y pégala en la descripción.</li>
  {"<li>En <b>Cuándo publicar → Programar</b> pon el día y la hora de la tarjeta, y pulsa <b>Programar</b>.</li>" if modo == "programar" else "<li>Para YouTube no hace falta nada: <code>publish.py run</code> los sube en este orden.</li>"}
  <li>Marca <b>{hecho}</b> para no repetirlo.</li>
</ol>
{''.join(cards)}
</main>
<script>
const KEY = "vr-tiktok-" + {json.dumps(carpeta.name)};
let done = {{}};
try {{ done = JSON.parse(localStorage.getItem(KEY) || "{{}}"); }} catch (e) {{}}
document.querySelectorAll(".card").forEach(card => {{
  const id = card.dataset.id, box = card.querySelector("input"), ta = card.querySelector("textarea"),
        btn = card.querySelector("button");
  box.checked = !!done[id]; card.classList.toggle("is-done", box.checked);
  box.addEventListener("change", () => {{
    done[id] = box.checked; card.classList.toggle("is-done", box.checked);
    try {{ localStorage.setItem(KEY, JSON.stringify(done)); }} catch (e) {{}}
  }});
  btn.addEventListener("click", async () => {{
    try {{ await navigator.clipboard.writeText(ta.value); }}
    catch (e) {{ ta.select(); document.execCommand("copy"); }}
    btn.textContent = "¡Copiada!"; btn.classList.add("copied");
    setTimeout(() => {{ btn.textContent = "Copiar descripción"; btn.classList.remove("copied"); }}, 1500);
  }});
}});
</script></body></html>"""


def cmd_carpeta(a) -> None:
    """Deja los aprobados de un autor en una carpeta para subirlos luego (fuera de OneDrive): vídeos numerados
    en el orden de subida, textos.txt y SUBIR.html (copiar descripción). Los .json apuntan a la nueva ruta,
    así que publish.py run los sigue encontrando."""
    cfg = load_config()
    base = Path(os.path.expanduser(cfg.get("carpeta_subir", "~/Videos/Vice Reactions/para_subir")))
    cands = [(p, m) for p, m in items("approved") if not a.autor or author_of(p) == gs.autor_key(a.autor)]
    if a.names:
        orden = {Path(n).stem: i for i, n in enumerate(a.names)}
        cands = sorted((pm for pm in cands if pm[0].stem in orden), key=lambda pm: orden[pm[0].stem])
    else:
        cands.sort(key=lambda pm: (pm[1].get("approved_at") or "", pm[1].get("series") or "", pm[1].get("part") or 0))
    if not cands:
        sys.exit("[error] No hay shorts aprobados para esa carpeta.")
    carpeta = base / f"{gs.autor_key(a.autor) if a.autor else 'varios'}_{dt.date.today():%Y-%m-%d}"
    carpeta.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, (p, m) in enumerate(cands, 1):
        nombre = f"{i:02d}_{p.stem}.mp4"
        manual = video_for(p, m, "tiktok", cfg).resolve()  # la que se sube a mano (TikTok/Instagram): la larga si la hay
        for key in ("video", "video_larga"):
            if not m.get(key):
                continue
            v = (p.parent / m[key]).resolve()
            dest = carpeta / nombre if v == manual else carpeta / "youtube_auto" / nombre  # la normal la sube run
            dest.parent.mkdir(exist_ok=True)
            if v.exists() and v != dest.resolve():
                shutil.move(str(v), dest)  # mover: sale de OneDrive y no ocupa el doble
                m[key] = str(dest)
        save(p, m)
        serie = f" · {m['series']} parte {m['part']}/{m.get('parts')}" if m.get("series") else ""
        rows.append({"n": i, "cuando": m.get("title", p.stem), "archivo": nombre, "autor": author_of(p),
                     "serie": serie, "texto": caption(m, "tiktok")[1]})
        print(f"  {i:02d}  {p.stem:28} {m.get('title', '')[:60]}")
    (carpeta / "textos.txt").write_text("\n\n".join(f"{r['n']:02d} · {r['archivo']}\n{r['texto']}" for r in rows)
                                        + "\n", encoding="utf-8")
    page = carpeta / "SUBIR.html"
    page.write_text(_pack_html(rows, carpeta, modo="subir"), encoding="utf-8")
    print(f"[ok] {len(rows)} shorts en {carpeta}")
    if a.abrir:
        os.startfile(carpeta)  # noqa: S606 (solo Windows)
        os.startfile(page)


def cmd_tiktok_semana(a) -> None:
    cfg = load_config()
    ts = cfg["tiktok_studio"]
    base = Path(os.path.expanduser(ts["carpeta"]))
    desde = dt.date.fromisoformat(a.desde) if a.desde else dt.date.today() + dt.timedelta(days=1)
    carpeta = base / f"semana_{desde:%Y-%m-%d}"
    info = carpeta / "pack.json"
    # sin --rehacer se amplía el pack de esa semana (si ya existe) con las horas que queden libres
    previos = [] if a.rehacer or not info.exists() else json.loads(info.read_text(encoding="utf-8"))["shorts"]
    usadas = {r["hora"] for r in previos}
    slots = [t for t in _slots(desde, a.dias or ts["dias"], ts["horas"])
             if t.isoformat(timespec="minutes") not in usadas]
    cands = _tiktok_candidates(carpeta.name if a.rehacer else None)
    if not cands:
        print("No hay shorts aprobados pendientes de TikTok. Aprueba más con:  publish.py approve ...")
        return
    if not slots:
        sys.exit("[error] No quedan horas libres en esa semana (usa --desde o --rehacer).")

    # series: una parte solo entra si la anterior ya está en TikTok o va antes en este pack
    en_tiktok = set()
    for sub in ("cola", "publicados"):
        for d in gs.all_dirs(sub):
            for q in d.glob("*.json"):
                mm = json.loads(q.read_text(encoding="utf-8"))
                pk = (mm.get("tiktok_studio") or {}).get("pack")
                if mm.get("series") and ((mm.get("results", {}).get("tiktok") or {}).get("ok")
                                         or (pk and not (a.rehacer and pk == carpeta.name))):
                    en_tiktok.add((mm["series"], mm.get("part")))
    elegidos = []
    for p, m in cands:
        if len(elegidos) >= len(slots):
            break
        s, n = m.get("series"), m.get("part")
        if s and n and n > 1 and (s, n - 1) not in en_tiktok:
            print(f"[espera] {p.stem}: antes tiene que ir la parte {n - 1} de '{s}'.")
            continue
        elegidos.append((p, m))
        if s:
            en_tiktok.add((s, n))

    if a.dry_run:
        for i, ((p, m), t) in enumerate(zip(elegidos, slots), len(previos) + 1):
            print(f"  {i:02d}  {_etiqueta(t):22}  {author_of(p)}/{p.stem}")
        print(f"[simulación] {len(elegidos)} shorts nuevos; no se ha creado nada.")
        return

    # borrar packs viejos (solo los que creó este comando y que ya pasaron)
    if base.exists():
        ayer = (dt.datetime.now() - dt.timedelta(days=1)).isoformat()
        for old in base.glob("semana_*"):
            oi = old / "pack.json"
            if old != carpeta and oi.exists() and json.loads(oi.read_text(encoding="utf-8")).get("ultimo", "") < ayer:
                shutil.rmtree(old, ignore_errors=True)
                print(f"[limpieza] Borrado el pack viejo {old.name}")
    if a.rehacer and carpeta.exists():
        shutil.rmtree(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)

    rows = list(previos)
    for i, ((p, m), t) in enumerate(zip(elegidos, slots), len(previos) + 1):
        video = video_for(p, m, "tiktok", cfg)  # la versión larga si la hay
        nombre = f"{i:02d}_{DIAS[t.weekday()]}{t.day:02d}_{t:%Hh%M}_{p.stem}.mp4"
        serie = f" · {m['series']} parte {m['part']}" if m.get("series") else ""
        row = {"n": i, "cuando": _etiqueta(t), "hora": t.isoformat(timespec="minutes"), "archivo": nombre,
               "autor": author_of(p), "serie": serie, "texto": caption(m, "tiktok")[1], "json": gs.rel_path(p)}
        rows.append(row)
        print(f"  {i:02d}  {row['cuando']:22}  {author_of(p)}/{p.stem}")
        try:
            os.link(video, carpeta / nombre)  # mismo disco: no ocupa espacio extra
        except OSError:
            shutil.copy2(video, carpeta / nombre)
        m["tiktok_studio"] = {"pack": carpeta.name, "programar_para": row["hora"], "creado": now_iso()}
        save(p, m)
    rows.sort(key=lambda r: r["hora"])
    info.write_text(json.dumps({"creado": now_iso(), "ultimo": rows[-1]["hora"], "shorts": rows},
                               ensure_ascii=False, indent=2), encoding="utf-8")
    (carpeta / "textos.txt").write_text("\n\n".join(f"{r['n']:02d} · {r['cuando']} · {r['archivo']}\n{r['texto']}"
                                                    for r in rows) + "\n", encoding="utf-8")
    page = carpeta / "PROGRAMAR.html"
    page.write_text(_pack_html(rows, carpeta), encoding="utf-8")
    print(f"[ok] {len(elegidos)} shorts nuevos; el pack tiene {len(rows)} en {carpeta}")
    libres = len(slots) - len(elegidos)
    if libres:
        print(f"[info] Quedan {libres} horas libres esa semana: aprueba más shorts y vuelve a ejecutar este comando.")
    if a.abrir:
        os.startfile(carpeta)  # noqa: S606 (solo Windows)
        os.startfile(page)


class Tee:
    def __init__(self, *streams):
        self.streams = [s for s in streams if s is not None]  # pythonw.exe no tiene consola

    def write(self, s):
        for st in self.streams:
            st.write(s)
            st.flush()

    def flush(self):
        for st in self.streams:
            st.flush()


def cmd_run(a) -> None:
    if a.log:
        LOGS.mkdir(exist_ok=True)
        fh = (LOGS / "publicar.log").open("a", encoding="utf-8")
        sys.stdout = Tee(sys.stdout, fh)
        sys.stderr = Tee(sys.stderr, fh)
        print(f"\n===== {now_iso()} =====")
    load_env()
    cfg = load_config()
    lock = LOGS / ".publicar.lock"
    LOGS.mkdir(exist_ok=True)
    if not a.dry_run:
        if lock.exists() and time.time() - lock.stat().st_mtime < 2 * 3600:
            print("[espera] Ya hay otra publicación en marcha (logs/.publicar.lock).")
            return
        lock.write_text(now_iso(), encoding="utf-8")
    try:
        _run(a, cfg)
    finally:
        if not a.dry_run:
            lock.unlink(missing_ok=True)


def is_quota_error(e: Exception) -> bool:
    t = str(e)
    return any(k in t for k in ("quotaExceeded", "uploadLimitExceeded", "exceeded your quota", "rateLimitExceeded"))


def connected(pl: str, cfg: dict) -> bool:
    """¿Está conectada la red? Las que no lo estén se saltan sin contar como fallo (no gastan los 3 intentos)."""
    backend = cfg["routes"].get(pl)
    if backend == "youtube":
        return (SECRETS / "youtube_token.json").exists()
    if backend == "instagram":
        return bool(read_secret("meta.json").get("ig_user_id"))
    if backend == "facebook":
        return bool(read_secret("meta.json").get("page_id"))
    if backend == "tiktok":
        return (SECRETS / "tiktok.json").exists()
    if backend == "upload-post":
        return bool(os.environ.get("UPLOAD_POST_API_KEY") and os.environ.get("UPLOAD_POST_USER"))
    return True


def parts_done() -> dict[tuple[str, int], set[str]]:
    """(serie, parte) -> redes donde ya salió ("*" = ya en publicados, todas)."""
    out: dict[tuple[str, int], set[str]] = {}
    for sub in ("cola", "publicados"):
        for d in gs.all_dirs(sub):
            for q in d.glob("*.json"):
                mm = json.loads(q.read_text(encoding="utf-8"))
                if mm.get("series"):
                    got = out.setdefault((mm["series"], mm.get("part")), set())
                    got |= {k for k, v in mm.get("results", {}).items() if v.get("ok")}
                    if sub == "publicados":
                        got.add("*")
    return out


def _to_published(p: Path, m: dict, cfg: dict | None = None) -> None:
    """Salió en todas sus redes: el .json va a publicados/ y el vídeo se borra (borrar_tras_publicar, por
    defecto) o se mueve con él. Los enlaces y resultados quedan en el .json para aprender de las métricas."""
    m["status"] = "published"
    m["published_at"] = now_iso()
    dest = p.parent.parent / "publicados"
    dest.mkdir(exist_ok=True)
    borrados = []
    for key in ("video", "video_larga"):
        if not m.get(key):
            continue
        video = p.parent / m[key]
        if (cfg or {}).get("borrar_tras_publicar", True):
            if video.exists():
                borrados.append(video.stat().st_size / 1e6)
                video.unlink()
        elif video.exists():
            shutil.move(str(video), dest / video.name)
            m[key] = video.name
    if borrados:
        m["video_borrado"] = f"{now_iso()} ({sum(borrados):.0f} MB)"
    save(p, m)
    shutil.move(str(p), dest / p.name)
    print(f"  [ok] {p.stem}: publicado en todo → {gs.rel_path(dest)}/"
          + (" (vídeo borrado)" if m.get("video_borrado") else ""))


def _run(a, cfg: dict) -> None:
    done_parts = parts_done()
    order = sorted(items("approved"), key=lambda pm: (pm[1].get("approved_at") or "", pm[1].get("series") or "",
                                                      pm[1].get("part") or 0, pm[0].stem))
    if a.autor:  # p. ej. una tarea que solo debe terminar lo de un autor
        order = [(p, m) for p, m in order if author_of(p) == gs.autor_key(a.autor)]
    limit = a.limit or cfg.get("max_per_run") or 1
    done = 0
    sin_conectar: set[str] = set()
    huecos = huecos_youtube(cfg) if not a.ya else iter(())
    cuota: set[str] = set()  # redes con la cuota del día agotada: no se vuelven a intentar en esta ejecución
    for p, m in order:
        if done >= limit:
            break
        s, n = m.get("series"), m.get("part")
        all_wanted = [pl for pl in m.get("platforms", PLATFORMS) if cfg["routes"].get(pl)]
        wanted = [pl for pl in all_wanted if not a.only or pl in a.only]
        results = m.setdefault("results", {})
        if all(results.get(pl, {}).get("ok") for pl in all_wanted):  # ya salió en todas (p. ej. se quitó una red)
            if not a.dry_run:
                _to_published(p, m, cfg)
            continue
        todo = [pl for pl in wanted if not results.get(pl, {}).get("ok")]  # reintenta solo lo que falló
        sin_conectar |= {pl for pl in todo if not connected(pl, cfg)}
        todo = [pl for pl in todo if connected(pl, cfg) and pl not in cuota]
        if s and n and n > 1:  # cada red publica las partes en orden
            prev = done_parts.get((s, n - 1), set())
            blocked = [pl for pl in todo if pl not in prev and "*" not in prev]
            if blocked:
                print(f"[espera] {p.stem} ({', '.join(blocked)}): antes tiene que salir la parte {n - 1} de '{s}'.")
            todo = [pl for pl in todo if pl not in blocked]
        pending = todo
        if not pending:
            continue  # nada que hacer ahora con este: no gasta el turno de esta ejecución
        print(f"\n== {author_of(p)}/{p.stem}: {', '.join(pending)}")
        done += 1

        # YouTube: la siguiente hora libre, salvo --ya o que ya tenga hora propia (approve --at)
        m_yt, sale = m, None
        if cfg["routes"].get("youtube") == "youtube" and "youtube" in pending and not a.ya and not m.get("publish_at"):
            sale = next(huecos, None)
            if sale:
                m_yt = {**m, "publish_at": sale.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}

        groups: dict[str, list[str]] = {}
        for pl in pending:
            groups.setdefault(cfg["routes"][pl], []).append(pl)
        for backend, pls in groups.items():
            if a.dry_run:
                for pl in pls:
                    t, d = caption(m, pl)
                    print(f"  [simulación] {pl} vía {backend} · vídeo: {video_for(p, m, pl, cfg).name}\n"
                          f"    título: {t}\n    texto: {d!r}"
                          + (f"\n    sale: {_etiqueta(sale)}" if sale and pl == "youtube" else ""))
                continue
            if backend == "upload-post":  # una llamada por vídeo (la versión larga va a unas redes y la normal a otras)
                by_video: dict[Path, list[str]] = {}
                for pl in pls:
                    by_video.setdefault(video_for(p, m, pl, cfg), []).append(pl)
                calls = [(tg, lambda v=v, tg=tg: publish_upload_post(v, m, tg)) for v, tg in by_video.items()]
            else:
                calls = [([pl], lambda pl=pl: BACKENDS[pl](video_for(p, m, pl, cfg),
                                                             m_yt if pl == "youtube" else m, cfg)) for pl in pls]
            for targets, call in calls:
                at = now_iso()
                try:
                    if backend not in ("upload-post", *BACKENDS):
                        raise RuntimeError(f"backend desconocido: {backend}")
                    res = call()
                    for pl in targets:
                        results[pl] = {"ok": True, "at": at, "backend": backend, "response": res}
                        if s:
                            done_parts.setdefault((s, n), set()).add(pl)
                    print(f"  [ok] {', '.join(targets)}: {res.get('url', '') if isinstance(res, dict) else ''}"
                          + (f" · sale: {_etiqueta(sale)}" if sale and "youtube" in targets else ""))
                    if isinstance(res, dict) and res.get("aviso"):
                        print(f"  [aviso] {res['aviso']}")
                except Exception as e:  # noqa: BLE001
                    for pl in targets:
                        results[pl] = {"ok": False, "at": at, "backend": backend, "error": str(e)[:400]}
                    if isinstance(e, PermisoCaducado):
                        cuota.update(targets)  # no se reintenta en esta ejecución ni gasta intentos
                        print(f"  [permiso] {', '.join(targets)}: {e}")
                    elif is_quota_error(e):
                        cuota.update(targets)
                        print(f"  [cuota] {', '.join(targets)}: cuota diaria agotada; sigue cuando se reinicie "
                              "(YouTube: 00:00 hora del Pacífico = 03:00 en Colombia). No cuenta como fallo.")
                    else:
                        print(f"  [error] {', '.join(targets)}: {e}")
                save(p, m)  # se guarda tras cada red: si algo se corta, no se vuelve a subir lo que ya salió

        if a.dry_run:
            continue
        if any(not results.get(pl, {}).get("ok") and pl not in cuota for pl in pending):
            # tras 3 intentos fallidos se aparta para no bloquear la cola de las tareas programadas
            m["attempts"] = m.get("attempts", 0) + 1
            if m["attempts"] >= 3:
                m["status"] = "error"
                print(f"  [error] {p.stem}: 3 intentos fallidos → status 'error' (revísalo y vuelve a aprobarlo)")
            save(p, m)
        # solo pasa a publicados cuando han salido TODAS sus redes (con --only o redes sin conectar queda a medias)
        if all(results.get(pl, {}).get("ok") for pl in all_wanted):
            _to_published(p, m, cfg)
    if sin_conectar:
        print(f"[info] Sin conectar (se publicarán cuando las conectes): {', '.join(sorted(sin_conectar))}")
    if not order:
        print("Nada aprobado listo para publicar.")
    elif not done:
        print("Nada que publicar ahora en las redes conectadas.")


def main() -> None:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Publicar los shorts aprobados en las 4 redes.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("review", help="listar las colas de todos los autores").set_defaults(func=cmd_review)
    s = sub.add_parser("revisar", help="página local para ver los pendientes y decidir (logs/revisar.html)")
    s.add_argument("--autor", help="solo los de este autor")
    s.add_argument("--aprobados", action="store_true", help="incluir también los aprobados sin publicar")
    s.add_argument("--abrir", action="store_true", help="abrir la página en el navegador")
    s.set_defaults(func=cmd_revisar)
    s = sub.add_parser("approve", help="aprobar tras revisar")
    s.add_argument("names", nargs="*")
    s.add_argument("--todos", action="store_true", help="todos los pending_review (de --autor, o de todos)")
    s.add_argument("--autor", help="clave del autor (elrubius, westcol…) para --todos")
    s.add_argument("--at", help="programar en YouTube (ISO UTC, p.ej. 2026-12-20T17:00:00Z)")
    s.set_defaults(func=cmd_approve)
    s = sub.add_parser("reject", help="descartar")
    s.add_argument("names", nargs="+")
    s.set_defaults(func=cmd_reject)
    s = sub.add_parser("run", help="publicar los aprobados")
    s.add_argument("--dry-run", action="store_true", help="no sube nada, muestra lo que haría")
    s.add_argument("--limit", type=int, help="máximo de shorts en esta ejecución")
    s.add_argument("--only", nargs="*", choices=PLATFORMS)
    s.add_argument("--ya", action="store_true", help="YouTube: publicar en el momento, sin repartir por horas")
    s.add_argument("--log", action="store_true", help="añadir la salida a logs/publicar.log")
    s.add_argument("--autor", help="solo los aprobados de este autor")
    s.set_defaults(func=cmd_run)
    s = sub.add_parser("carpeta", help="dejar los aprobados en una carpeta para subirlos luego (vídeos + textos)")
    s.add_argument("names", nargs="*", help="nombres en el orden de subida (por defecto, orden de aprobación)")
    s.add_argument("--autor")
    s.add_argument("--abrir", action="store_true")
    s.set_defaults(func=cmd_carpeta)
    s = sub.add_parser("tiktok-semana", help="pack para programar a mano en TikTok Studio (vídeos + textos + horas)")
    s.add_argument("--desde", help="primer día del pack, AAAA-MM-DD (por defecto, mañana)")
    s.add_argument("--dias", type=int, help="días que cubre (por defecto, tiktok_studio.dias = 7)")
    s.add_argument("--rehacer", action="store_true", help="vuelve a montar el pack de esa semana desde cero")
    s.add_argument("--dry-run", action="store_true", help="solo muestra el reparto, no crea nada")
    s.add_argument("--abrir", action="store_true", help="abre la carpeta y la página PROGRAMAR.html")
    s.set_defaults(func=cmd_tiktok_semana)
    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
