# Conectar las 4 redes (APIs oficiales, gratis)

**No hace falta ninguna contraseña.** Cada red se autoriza en su propia web y los scripts solo guardan tokens en esta carpeta. No pegues claves en el chat: escríbelas tú en `secrets/.env` (copia de `.env.example`).
Ojo: OneDrive sincroniza esta carpeta con la nube. No compartas la carpeta `Videos` con nadie.

Comprobar en cualquier momento: `python scripts/auth.py estado --probar`

Antes de empezar, crea las cuentas del canal con las fotos y bios de `FotosPerfil/`:
- canal de YouTube **Vice Reactions**;
- TikTok;
- Instagram **profesional** (Creador);
- **página** de Facebook "Vice Reactions", con el Instagram **vinculado** a la página (Instagram → Configuración → Centro de cuentas, o desde la página → Configuración → Cuentas vinculadas).

---

## 1. YouTube (Google Cloud)
1. https://console.cloud.google.com → **Crear proyecto** → "Vice Reactions".
2. **APIs y servicios → Biblioteca** → busca *YouTube Data API v3* → **Habilitar**.
3. **Google Auth Platform** (o "Pantalla de consentimiento de OAuth"):
   - Tipo **Externo**, nombre de la app "Vice Reactions Publisher" y tu correo.
   - En **Público / Audiencia**, pulsa **Publicar app** (pasa a "En producción"). Si la dejas en "Prueba", el permiso caduca cada 7 días.
4. **Clientes → Crear cliente** → tipo **Aplicación de escritorio** → **Descargar JSON** → guárdalo aquí como `secrets/client_secret.json`.
5. Ejecuta `python scripts/auth.py youtube`:
   - se abre el navegador: elige la cuenta y el **canal Vice Reactions**;
   - saldrá "Google no ha verificado esta app": pulsa *Configuración avanzada → Ir a Vice Reactions Publisher* (es tu propia app);
   - acepta.
6. **Auditoría:** Google deja en **privado** los vídeos que sube una app sin auditar. Envía el formulario *YouTube API Services – Audit and Quota Extension Form*; las respuestas están en `docs/auditorias.md`. Mientras tanto, cada short se sube en privado y tú lo pasas a **Público** en YouTube Studio → Contenido → Visibilidad.

Cuota: 10.000 unidades al día, unas 6 subidas diarias. Sobra para 2 al día.

## 2. Instagram y Facebook (Meta for Developers)
1. https://developers.facebook.com → **Mis apps → Crear app**:
   - nombre "Vice Reactions Publisher";
   - tipo **Empresa / Business** (o el caso de uso "Otro" → Empresa);
   - añade los casos de uso o productos para **administrar la página** y **publicar contenido en Instagram** (con inicio de sesión de Facebook).
2. **Configuración de la app → Básica**: copia el *Identificador de la app* y la *Clave secreta* a `secrets/.env`:
   ```
   META_APP_ID=...
   META_APP_SECRET=...
   META_PAGE_NAME=Vice Reactions
   ```
3. **Herramientas → Explorador de la API Graph**:
   - elige tu app → **Obtener token de acceso de usuario**;
   - marca los permisos `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`, `instagram_basic`, `instagram_content_publish` y `business_management`;
   - pulsa **Generate Access Token**, acepta y elige la página **Vice Reactions** y tu Instagram;
   - copia el token en `secrets/.env` como `META_USER_TOKEN=...` (caduca en ~1 hora: haz el paso 4 enseguida).
4. Ejecuta `python scripts/auth.py meta`. Guarda en `secrets/meta.json` un token de página que **no caduca** y el id de tu Instagram. Después puedes borrar `META_USER_TOKEN` de `.env`.

La app puede quedarse en **modo desarrollo**: sirve para publicar en tus propias cuentas sin revisión de Meta.

## 3. TikTok (TikTok for Developers)
1. https://developers.tiktok.com → inicia sesión → **Manage apps → Connect an app**:
   - nombre "Vice Reactions Publisher";
   - icono: `FotosPerfil/tiktok/perfil_1080x1080.png`;
   - descripción, términos y privacidad: los textos de `docs/auditorias.md`;
   - plataforma **Desktop**.
2. **Add products**: **Login Kit** y **Content Posting API**. Activa *Direct Post* si aparece. Permisos (scopes): `user.info.basic`, `video.upload` y `video.publish`.
3. En Login Kit, **Redirect URI**: `http://localhost:8765/callback/`
4. **Sandbox**: crea un sandbox y añade tu cuenta de TikTok como **target user**.
5. Copia el *Client key* y el *Client secret* a `secrets/.env`:
   ```
   TIKTOK_CLIENT_KEY=...
   TIKTOK_CLIENT_SECRET=...
   ```
6. Ejecuta `python scripts/auth.py tiktok`: se abre TikTok en el navegador, inicias sesión con la cuenta del canal y aceptas.
7. **TikTok no se publica solo.** TikTok no aprueba herramientas de uso privado que suben a tus propias cuentas (no envíes la app a revisión), y los borradores del Sandbox no llegaron a la app. Por eso `routes.tiktok` está en `null` y TikTok se **programa una vez por semana en TikTok Studio**:
   - `python scripts/publish.py tiktok-semana --abrir` → crea `~/Videos/Vice Reactions TikTok/semana_AAAA-MM-DD/` con los vídeos numerados (enlaces duros: no ocupan espacio extra), `textos.txt` y `PROGRAMAR.html` (día, hora y botón para copiar la descripción).
   - En TikTok Studio (`tiktok.com/tiktokstudio/upload`, cuenta vicereactionsco): subir → pegar la descripción → *Programar* con el día y la hora de la tarjeta.
   - Entran los shorts **aprobados** (o ya publicados en las otras redes) que aún no estén en TikTok. Si apruebas más, repite el comando y rellena las horas libres de la semana. TikTok deja programar hasta 10 días antes.
   - Si algún día quieres que TikTok se publique solo: Upload-Post (de pago, `routes.tiktok = "upload-post"`).
   - Si la autorización da `non_sandbox_target`, el navegador tiene otra cuenta de TikTok iniciada: abre el enlace que imprime el script (también en `logs/tiktok_auth_url.txt`) en la ventana donde esté la cuenta del canal.

Si la autorización de TikTok da error de `code_challenge`, añade `TIKTOK_PKCE=s256` a `.env` y repite.

---

## 4. Publicación automática
Cuando `auth.py estado --probar` salga en verde, haz la primera prueba real con un short que hayas aprobado (`python scripts/publish.py run --limit 1`). Si sale bien, se programan las tareas de las 12:00 y las 19:00:
`powershell -ExecutionPolicy Bypass -File scripts\programar.ps1`

Cada tarea publica 1 short aprobado y deja el registro en `logs/publicar.log`.

## Alternativa de pago
Upload-Post (`UPLOAD_POST_API_KEY` / `UPLOAD_POST_USER` en `.env`, y en `publish_config.json` la ruta de la red puesta a `"upload-post"`): una sola clave para todo y vídeos públicos desde el primer día, por unos 16–24 $/mes.
