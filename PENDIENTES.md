# Pendientes

## 0. Publicación automática (lo que falta del usuario)
Guía paso a paso: `secrets/LEEME.md`. Comprobación: `python scripts/auth.py estado --probar`.
- [ ] Crear las cuentas: canal de YouTube "Vice Reactions", TikTok, Instagram profesional y página de Facebook con el Instagram vinculado.
- [ ] Google Cloud: `secrets/client_secret.json` → `python scripts/auth.py youtube`.
- [ ] Meta: `META_APP_ID`, `META_APP_SECRET` y `META_USER_TOKEN` en `secrets/.env` → `python scripts/auth.py meta`.
- [ ] TikTok: `TIKTOK_CLIENT_KEY` y `TIKTOK_CLIENT_SECRET` en `secrets/.env` → `python scripts/auth.py tiktok`.
- [ ] Aprobar los shorts revisados → primera prueba real: `python scripts/publish.py run --limit 1`.
- [ ] Si la prueba sale bien, programar las 12:00 y las 19:00: `powershell -ExecutionPolicy Bypass -File scripts\programar.ps1`.
- [ ] Auditoría de la API de YouTube (para que los vídeos no queden en privado). Los textos están en `docs/auditorias.md`.
- [ ] Revisión de la app de TikTok (para publicar directo y no como borrador): alojar la política de privacidad y los términos de `docs/auditorias.md` en una URL pública.
- [ ] Pegar en `ENLACES.md` los vídeos de cada autor.

## 1. Para que el sistema aprenda de verdad (cuando empieces a publicar)
El aprendizaje propio (`[propio]` en `aprendizaje/patrones.md`) necesita métricas de los shorts ya publicados. Cada render guarda sus rasgos en `aprendizaje/shorts.jsonl`; faltan las métricas para cruzarlas.

1. **Primera tanda**: los 12 shorts de Rubius de `creadores/elrubius/cola/`.
2. **Métricas por red** (lo que más enseña: la retención a 3 s, el % visto completo y la curva segundo a segundo):

| Red | Cómo | Qué da |
|---|---|---|
| YouTube | Activar **YouTube Analytics API** en el mismo proyecto de Google Cloud de las subidas (scope `yt-analytics.readonly`). La primera vez se autoriza en el navegador | Curva de retención (`audienceWatchRatio` por `elapsedVideoTimeRatio`), `averageViewPercentage`, vistas, suscriptores ganados |
| Instagram | Cuenta profesional + app de Meta con `instagram_business_basic` y `instagram_business_manage_insights` | `views`, `reach`, `ig_reels_avg_watch_time`, guardados, compartidos |
| Facebook | La misma app de Meta, con `read_insights` / `pages_read_engagement` | Reproducciones de Reels y tiempo medio visto |
| TikTok | Cuenta Business o Creator → TikTok API for Business, o **exportación manual** desde TikTok Studio | `average_time_watched`, `full_video_watched_rate`, vistas |
| Sin APIs | Capturas o CSV semanales de cada panel en `aprendizaje/metricas/` | Lo mismo, a mano |

3. **`scripts/metrics.py`** (por hacer): descargar las métricas, cruzarlas con `aprendizaje/shorts.jsonl` y sacar un informe semanal en `aprendizaje/informes/` con:
   - qué tipo de gancho, primer plano, duración, categoría y variante retiene más;
   - en qué segundo se va la gente y qué pasaba en ese segundo.

   Con eso se reescriben las reglas de `patrones.md` con su evidencia.

## 2. Fuentes sin subtítulos (directos de Twitch/Kick)
- **Chat del VOD** (p. ej. `pip install chat-downloader`): los picos de mensajes y emotes (KEKW, LUL, "jajaja") hacen el papel de los comentarios con minuto.
- **Whisper `large-v3-turbo`** (~1,6 GB): transcribe mucho mejor que "small" en español y con jerga.
- **Volumen y planos del editor**: el scout ya los usa con `--media`.
- Calibrar la facecam de cada streamer en `streamers.json` (cambia en cada canal y entre Twitch y YouTube).

## 3. Derechos
- Pedir permiso a los streamers o entrar en sus programas de clippers. El crédito (@) y el enlace al vídeo original ya van automáticos en cada short.
- La música de la radio (Content ID): bajarla o silenciarla (`--duck-db`, `--mute`).

## 4. Momentos que encontró el scout y faltan por cortar (vídeo de Rubius)
- **Club (27:33–28:56, categoría +18).** Las bailarinas no salen desnudas, pero sí en ropa interior. Hace falta una censura por zona (`--censor-box`, pixelar solo un rectángulo), porque desenfocar todo el gameplay durante 50 s arruina el vídeo. La historia termina con "con Lucía no puede disfrutar, confirmado".
- **Banda sonora de Vice City en el avión (12:54–13:51).** Riesgo de Content ID por la música.
- **Delfines y ballenas en el mar (26:28).** El "me trolearon los comentarios" de Rubius.

## 5. Espacio en OneDrive
OneDrive gratis tiene 5 GB y ahora mismo los shorts y la cola de Rubius ya ocupan ~3 GB. Con varios autores se llenará. Opciones: borrar las fuentes (`creadores/*/fuentes/*/*.mp4`) de los vídeos ya terminados, o sacar `creadores/` a una carpeta fuera de OneDrive.

## 6. Opcional
- Librerías CUDA para Whisper en la GPU (~1,5 GB): transcribir más rápido.
