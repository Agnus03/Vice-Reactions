#!/usr/bin/env python3
"""auth.py: conecta las cuentas de Vice Reactions para publish.py.

Nunca pide contraseñas. Cada red se autoriza en su propia web y aquí solo se guardan los tokens (en secrets/).
  python scripts/auth.py youtube           abre el navegador: elige la cuenta del canal → secrets/youtube_token.json
  python scripts/auth.py meta              usa META_APP_ID, META_APP_SECRET y META_USER_TOKEN de secrets/.env
                                           → secrets/meta.json (token de página que no caduca + id de Instagram)
  python scripts/auth.py tiktok            usa TIKTOK_CLIENT_KEY y TIKTOK_CLIENT_SECRET de secrets/.env
                                           → abre el navegador → secrets/tiktok.json
  python scripts/auth.py estado [--probar] qué está conectado (con --probar, además llama a cada API)
Guía completa: secrets/LEEME.md
"""
from __future__ import annotations

import argparse
import hashlib
import http.server
import importlib.util
import os
import secrets as pysecrets
import sys
import threading
import time
import urllib.parse
import webbrowser
from pathlib import Path

_spec = importlib.util.spec_from_file_location("publish", Path(__file__).with_name("publish.py"))
pub = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pub)


def need_env(*names: str) -> list[str]:
    pub.load_env()
    vals = [os.environ.get(n, "").strip() for n in names]
    missing = [n for n, v in zip(names, vals) if not v]
    if missing:
        sys.exit(f"[error] Faltan en secrets/.env: {', '.join(missing)}  (ver secrets/LEEME.md)")
    return vals


# ---------------------------------------------------------------- YouTube
def cmd_youtube(_a) -> None:
    yt = pub.yt_service(interactive=True)
    ch = yt.channels().list(part="snippet", mine=True).execute().get("items", [])
    name = ch[0]["snippet"]["title"] if ch else "(sin canal en esta cuenta)"
    print(f"[ok] YouTube conectado: {name}  → secrets/youtube_token.json")
    if ch and "vice" not in name.lower():
        print("[aviso] No parece el canal Vice Reactions. Si te equivocaste de cuenta, borra "
              "secrets/youtube_token.json y repite eligiendo el canal correcto.")


# ---------------------------------------------------------------- Meta
def cmd_meta(_a) -> None:
    import requests
    app_id, app_secret, short = need_env("META_APP_ID", "META_APP_SECRET", "META_USER_TOKEN")
    cfg = pub.load_config()
    v = cfg["graph_version"]
    try:
        r = requests.get(f"https://graph.facebook.com/{v}/oauth/access_token", timeout=60, params={
            "grant_type": "fb_exchange_token", "client_id": app_id, "client_secret": app_secret,
            "fb_exchange_token": short})
    except requests.RequestException as e:
        sys.exit(pub.scrub(f"[error] {e}", app_secret, short))
    j = pub.http_json(r)
    if r.status_code >= 300 or "access_token" not in j:
        sys.exit(pub.scrub(f"[error] Meta no aceptó el token: {j}", app_secret, short)
                 + "\n  El token del explorador de Graph API caduca en ~1 h: genera otro y pégalo en META_USER_TOKEN.")
    long_user = j["access_token"]
    pages = pub.graph("GET", "me/accounts", long_user, cfg,
                      params={"fields": "id,name,access_token,instagram_business_account{id,username}"}).get("data", [])
    if not pages:
        sys.exit("[error] Este token no ve ninguna página. Al generarlo, marca la página Vice Reactions y los permisos "
                 "pages_show_list, pages_read_engagement, pages_manage_posts, instagram_basic, instagram_content_publish.")
    want = os.environ.get("META_PAGE_NAME", "").strip().lower()
    page = next((p for p in pages if want and p["name"].lower() == want), None) or \
        (pages[0] if len(pages) == 1 else next((p for p in pages if "vice" in p["name"].lower()), None))
    if not page:
        sys.exit("[error] Hay varias páginas: " + ", ".join(p["name"] for p in pages)
                 + ". Pon META_PAGE_NAME=<nombre> en secrets/.env.")
    ig = page.get("instagram_business_account") or {}
    pub.write_secret("meta.json", {
        "page_id": page["id"], "page_name": page["name"], "page_token": page["access_token"],
        "ig_user_id": ig.get("id"), "ig_username": ig.get("username"), "created_at": pub.now_iso(),
    })
    print(f"[ok] Facebook: página «{page['name']}»  → secrets/meta.json (este token de página no caduca)")
    if ig:
        print(f"[ok] Instagram: @{ig.get('username')}")
    else:
        print("[aviso] La página no tiene un Instagram profesional vinculado: Instagram no se podrá publicar. "
              "Vincúlalo (Instagram → Configuración → Cuenta → Compartir con otras apps / Centro de cuentas) y repite.")
    print("[info] Ya puedes borrar META_USER_TOKEN de secrets/.env: no se vuelve a usar.")


# ---------------------------------------------------------------- TikTok
def cmd_tiktok(_a) -> None:
    import requests
    key, secret = need_env("TIKTOK_CLIENT_KEY", "TIKTOK_CLIENT_SECRET")
    redirect = os.environ.get("TIKTOK_REDIRECT_URI", "http://localhost:8765/callback/").strip()
    scopes = os.environ.get("TIKTOK_SCOPES", "user.info.basic,video.upload,video.publish").strip()
    verifier = pysecrets.token_urlsafe(64)[:64]
    digest = hashlib.sha256(verifier.encode()).digest()
    if os.environ.get("TIKTOK_PKCE", "hex").lower() == "hex":  # Login Kit de escritorio: SHA-256 en hexadecimal
        challenge = digest.hex()
    else:
        import base64
        challenge = base64.urlsafe_b64encode(digest).rstrip(b"=").decode()
    state = pysecrets.token_urlsafe(16)
    url = "https://www.tiktok.com/v2/auth/authorize/?" + urllib.parse.urlencode({
        "client_key": key, "scope": scopes, "response_type": "code", "redirect_uri": redirect, "state": state,
        "code_challenge": challenge, "code_challenge_method": "S256"})

    got: dict = {}
    u = urllib.parse.urlparse(redirect)
    server = None
    if u.hostname in ("localhost", "127.0.0.1"):
        class H(http.server.BaseHTTPRequestHandler):
            def do_GET(self):  # noqa: N802
                q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
                got.update({k: v[0] for k, v in q.items()})
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write("<h2>Listo. Ya puedes cerrar esta pestaña y volver a la terminal.</h2>".encode())

            def log_message(self, *a):
                pass
        server = http.server.HTTPServer((u.hostname, u.port or 80), H)
        threading.Thread(target=server.handle_request, daemon=True).start()
    print("[info] Se abre TikTok en el navegador: inicia sesión con la cuenta del canal y acepta.")
    print("[info] Si sale con otra cuenta (error non_sandbox_target), abre esta dirección en la ventana"
          " donde tengas la cuenta del canal:\n" + url, flush=True)
    url_file = pub.ROOT / "logs" / "tiktok_auth_url.txt"
    url_file.parent.mkdir(exist_ok=True)
    url_file.write_text(url, encoding="utf-8")
    if os.environ.get("TIKTOK_NO_BROWSER") != "1":
        webbrowser.open(url)
    if server:
        t0 = time.time()
        while not got and time.time() - t0 < 900:
            time.sleep(0.5)
        server.server_close()
    if not got:
        pasted = input("Pega aquí la dirección completa a la que te llevó TikTok tras aceptar: ").strip()
        got = {k: v[0] for k, v in urllib.parse.parse_qs(urllib.parse.urlparse(pasted).query).items()}
    if got.get("state") != state or "code" not in got:
        sys.exit(f"[error] TikTok no devolvió la autorización: {got.get('error_description') or got.get('error') or got}")
    r = requests.post(f"{pub.TIKTOK_API}/oauth/token/", timeout=60,
                      headers={"Content-Type": "application/x-www-form-urlencoded"},
                      data={"client_key": key, "client_secret": secret, "code": got["code"],
                            "grant_type": "authorization_code", "redirect_uri": redirect, "code_verifier": verifier})
    j = pub.http_json(r)
    if r.status_code >= 300 or "access_token" not in j:
        sys.exit(pub.scrub(f"[error] TikTok no dio el token: {j}", secret, got.get("code")))
    pub.write_secret("tiktok.json", {
        "access_token": j["access_token"], "refresh_token": j.get("refresh_token"), "open_id": j.get("open_id"),
        "scope": j.get("scope"), "expires_at": time.time() + j.get("expires_in", 86400),
        "refresh_expires_at": time.time() + j.get("refresh_expires_in", 365 * 86400), "created_at": pub.now_iso()})
    print(f"[ok] TikTok conectado (permisos: {j.get('scope')})  → secrets/tiktok.json")
    if "video.publish" not in (j.get("scope") or ""):
        print("[info] Sin video.publish: usa tiktok.mode = \"inbox\" en publish_config.json (borradores en la app).")


# ---------------------------------------------------------------- estado
def cmd_estado(a) -> None:
    pub.load_env()
    cfg = pub.load_config()
    ok, ko = "✅", "❌"
    print(f"Rutas: {cfg['routes']}  ·  TikTok: {cfg['tiktok']['mode']}  ·  {cfg['max_per_run']} short por ejecución")

    yt_tok = pub.SECRETS / "youtube_token.json"
    line = f"{ok if yt_tok.exists() else ko} YouTube: " + ("conectado" if yt_tok.exists() else
                                                            "falta  python scripts/auth.py youtube")
    if a.probar and yt_tok.exists():
        try:
            items = pub.yt_service().channels().list(part="snippet", mine=True).execute().get("items", [])
            line += f" → canal «{items[0]['snippet']['title']}»" if items else " → sin canal"
        except Exception as e:  # noqa: BLE001
            line = f"{ko} YouTube: {e}"
    print(line)

    m = pub.read_secret("meta.json")
    if m.get("page_token"):
        print(f"{ok} Facebook: página «{m.get('page_name')}»")
        print(f"{ok if m.get('ig_user_id') else ko} Instagram: "
              + (f"@{m.get('ig_username')}" if m.get("ig_user_id") else "la página no tiene Instagram vinculado"))
        if a.probar:
            try:
                pub.graph("GET", m["page_id"], m["page_token"], cfg, params={"fields": "name"})
                if m.get("ig_user_id"):
                    pub.graph("GET", m["ig_user_id"], m["page_token"], cfg, params={"fields": "username"})
                print(f"   {ok} la API de Meta responde")
            except Exception as e:  # noqa: BLE001
                print(f"   {ko} {e}")
    else:
        print(f"{ko} Facebook / Instagram: falta  python scripts/auth.py meta")

    t = pub.read_secret("tiktok.json")
    if t.get("refresh_token"):
        days = (t.get("refresh_expires_at", 0) - time.time()) / 86400
        print(f"{ok if days > 7 else ko} TikTok: conectado (permisos: {t.get('scope')}); "
              f"hay que reconectar en {days:.0f} días")
        if a.probar:
            try:
                pub.tiktok_token()
                print(f"   {ok} el token de TikTok es válido")
            except Exception as e:  # noqa: BLE001
                print(f"   {ko} {e}")
    else:
        print(f"{ko} TikTok: falta  python scripts/auth.py tiktok")


def main() -> None:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Conectar las cuentas de las 4 redes (sin contraseñas).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("youtube").set_defaults(func=cmd_youtube)
    sub.add_parser("meta").set_defaults(func=cmd_meta)
    sub.add_parser("tiktok").set_defaults(func=cmd_tiktok)
    s = sub.add_parser("estado")
    s.add_argument("--probar", action="store_true", help="llamar a cada API para comprobar los tokens")
    s.set_defaults(func=cmd_estado)
    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
