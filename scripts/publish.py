#!/usr/bin/env python3
"""publish.py: publica los shorts aprobados en YouTube, TikTok, Instagram y Facebook (APIs oficiales).

Colas por autor:  creadores/<autor>/cola/<name>.mp4 + .json   (los crea gta_shorts.py --queue, en pending_review)
  publish.py review                              lista todas las colas
  publish.py approve <name>... | --autor X --todos   (solo el usuario, tras ver los vídeos) -> approved
  publish.py reject <name>...
  publish.py run [--dry-run] [--limit N] [--only youtube tiktok ...] [--log]
                                                 sube los aprobados (por orden de aprobación; las partes de una
                                                 serie, en orden) -> creadores/<autor>/publicados/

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
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECRETS = ROOT / "secrets"
CONFIG = ROOT / "publish_config.json"
LOGS = ROOT / "logs"
YT_SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
UPLOAD_POST_URL = "https://api.upload-post.com/api/upload"
TIKTOK_API = "https://open.tiktokapis.com/v2"
PLATFORMS = ["youtube", "tiktok", "instagram", "facebook"]

_spec = importlib.util.spec_from_file_location("gta_shorts", Path(__file__).with_name("gta_shorts.py"))
gs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gs)

DEFAULT_CONFIG = {
    "routes": {"youtube": "youtube", "tiktok": "tiktok", "instagram": "instagram", "facebook": "facebook"},
    "youtube": {"privacy": "public", "category_id": "20", "made_for_kids": False},
    # inbox: el vídeo llega como borrador a la app de TikTok y se publica desde el móvil (sirve sin auditoría).
    # direct: publica directamente; sin auditoría de TikTok solo deja SELF_ONLY (privado).
    "tiktok": {"mode": "inbox", "privacy_level": "PUBLIC_TO_EVERYONE"},
    "graph_version": "v23.0",
    "max_per_run": 1,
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


def caption(meta: dict, platform: str) -> tuple[str, str]:
    """(título, texto). El texto de la cola ya empieza por el título e incluye crédito, enlace y hashtags."""
    title = meta.get("title", "")
    desc = meta.get("description", "") or title
    override = meta.get("per_platform", {}).get(platform, {})
    title = override.get("title", title)
    desc = override.get("description", desc)
    if platform == "youtube" and "#shorts" not in (title + desc).lower():
        desc += "\n#Shorts"
    return title[:100], desc[:2200]


def http_json(r) -> dict:
    try:
        return r.json()
    except ValueError:
        return {"raw": r.text[:300]}


# ---------------------------------------------------------------- YouTube
def yt_service(interactive: bool = False):
    try:
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
        from google_auth_oauthlib.flow import InstalledAppFlow
        from googleapiclient.discovery import build
    except ImportError:
        sys.exit("[error] pip install google-api-python-client google-auth-oauthlib")
    secret = SECRETS / "client_secret.json"
    token = SECRETS / "youtube_token.json"
    creds = Credentials.from_authorized_user_file(str(token), YT_SCOPES) if token.exists() else None
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
        token.write_text(creds.to_json(), encoding="utf-8")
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
    for p, m in targets:
        if not (p.parent / m["video"]).exists():
            sys.exit(f"[error] Falta el vídeo {m['video']} en {gs.rel_path(p.parent)}")
        m["status"] = "approved"
        m["approved_at"] = now_iso()
        m["attempts"] = 0
        if a.at:
            m["publish_at"] = a.at
        save(p, m)
        print(f"[ok] {author_of(p)}/{p.stem} -> approved")


def cmd_reject(a) -> None:
    for name in a.names:
        p, m = find(name)
        m["status"] = "rejected"
        save(p, m)
        print(f"[ok] {p.stem} -> rejected")


def published_parts() -> set[tuple[str, int]]:
    out = set()
    for d in gs.all_dirs("publicados"):
        for q in d.glob("*.json"):
            mm = json.loads(q.read_text(encoding="utf-8"))
            if mm.get("series"):
                out.add((mm["series"], mm.get("part")))
    return out


class Tee:
    def __init__(self, *streams):
        self.streams = streams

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


def _run(a, cfg: dict) -> None:
    published = published_parts()
    order = sorted(items("approved"), key=lambda pm: (pm[1].get("approved_at") or "", pm[1].get("series") or "",
                                                      pm[1].get("part") or 0, pm[0].stem))
    limit = a.limit or cfg.get("max_per_run") or 1
    done = 0
    for p, m in order:
        if done >= limit:
            break
        s, n = m.get("series"), m.get("part")
        if s and n and n > 1 and (s, n - 1) not in published:
            print(f"[espera] {p.stem}: antes hay que publicar la parte {n - 1} de '{s}'.")
            continue
        video = p.parent / m["video"]
        wanted = [pl for pl in m.get("platforms", PLATFORMS) if cfg["routes"].get(pl)]
        if a.only:
            wanted = [pl for pl in wanted if pl in a.only]
        results = m.setdefault("results", {})
        pending = [pl for pl in wanted if not results.get(pl, {}).get("ok")]  # reintenta solo lo que falló
        print(f"\n== {author_of(p)}/{p.stem}: {', '.join(pending) or 'nada pendiente'}")
        done += 1

        groups: dict[str, list[str]] = {}
        for pl in pending:
            groups.setdefault(cfg["routes"][pl], []).append(pl)
        for backend, pls in groups.items():
            if a.dry_run:
                for pl in pls:
                    t, d = caption(m, pl)
                    print(f"  [simulación] {pl} vía {backend}\n    título: {t}\n    texto: {d!r}")
                continue
            calls = [(pls, lambda pls=pls: publish_upload_post(video, m, pls))] if backend == "upload-post" else \
                [([pl], lambda pl=pl: BACKENDS[pl](video, m, cfg)) for pl in pls]
            for targets, call in calls:
                at = now_iso()
                try:
                    if backend not in ("upload-post", *BACKENDS):
                        raise RuntimeError(f"backend desconocido: {backend}")
                    res = call()
                    for pl in targets:
                        results[pl] = {"ok": True, "at": at, "backend": backend, "response": res}
                    print(f"  [ok] {', '.join(targets)}: {res.get('url', '') if isinstance(res, dict) else ''}")
                    if isinstance(res, dict) and res.get("aviso"):
                        print(f"  [aviso] {res['aviso']}")
                except Exception as e:  # noqa: BLE001
                    for pl in targets:
                        results[pl] = {"ok": False, "at": at, "backend": backend, "error": str(e)[:400]}
                    print(f"  [error] {', '.join(targets)}: {e}")
                save(p, m)  # se guarda tras cada red: si algo se corta, no se vuelve a subir lo que ya salió

        if a.dry_run:
            continue
        if any(not results.get(pl, {}).get("ok") for pl in pending):
            # tras 3 intentos fallidos se aparta para no bloquear la cola de las tareas programadas
            m["attempts"] = m.get("attempts", 0) + 1
            if m["attempts"] >= 3:
                m["status"] = "error"
                print(f"  [error] {p.stem}: 3 intentos fallidos → status 'error' (revísalo y vuelve a aprobarlo)")
            save(p, m)
        if pending and all(results.get(pl, {}).get("ok") for pl in wanted):
            m["status"] = "published"
            m["published_at"] = now_iso()
            save(p, m)
            dest = p.parent.parent / "publicados"
            dest.mkdir(exist_ok=True)
            shutil.move(str(video), dest / video.name)
            shutil.move(str(p), dest / p.name)
            if s:
                published.add((s, n))
            print(f"  [ok] Movido a {gs.rel_path(dest)}/")
    if not order:
        print("Nada aprobado listo para publicar.")


def main() -> None:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Publicar los shorts aprobados en las 4 redes.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("review", help="listar las colas de todos los autores").set_defaults(func=cmd_review)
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
    s.add_argument("--log", action="store_true", help="añadir la salida a logs/publicar.log")
    s.set_defaults(func=cmd_run)
    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
