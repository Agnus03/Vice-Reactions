# Shorts GTA VI: skills, herramientas y plan

Canal: **Vice Reactions** (`@vice_reactions`) en TikTok, YouTube, Instagram y Facebook.
Alternativas: ViceClipz · LeonidaClips · GTA6 Reacciona · Clips de Leonida. Comprueba que el @ esté libre en las 4 redes antes de registrarte.

Formato: 9:16 (1080x1920), facecam arriba y gameplay abajo, 60 fps, audio a −14 LUFS y pico real ≤ −2 dBTP.

Flujo de trabajo con un vídeo de YouTube (ver `.claude/skills/gta-shorts/SKILL.md` y el ejemplo `creadores/elrubius/fuentes/NrNdw_Y6_bI/receta.sh`):
1. Descargar solo los subtítulos automáticos y leer la transcripción para encontrar las historias.
2. Descargar solo esos tramos (`--download-sections`, varios a la vez porque YouTube limita la velocidad).
3. Elegir los cortes con hojas de contacto, cortar en salto los tiempos muertos y dividir en partes.
4. Renderizar con los subtítulos de YouTube (`--subs-vtt`), corregir con `fix-subs` y volver a renderizar.
5. Revisar en `creadores/<autor>/cola/`, aprobar con `publish.py approve`, y las tareas de las 12:00 y las 19:00 publican.

Duración: la que pida la historia (planteamiento, remate y reacción). Si pasa de ~59 s, se divide en **Parte 1/2/3**, cada una terminando en suspense. Motivo: en YouTube, un Short de más de 1 min con una reclamación de Content ID se [bloquea en todo el mundo](https://support.google.com/youtube/answer/15424877). Instagram solo recomienda a no seguidores los Reels de hasta 3 min, y TikTok y Facebook admiten vídeos más largos.

---

## 1. Skills encontradas

| Skill | Instalación | Ventajas | Inconvenientes | Veredicto |
|---|---|---|---|---|
| [OpenShorts](https://github.com/mutonby/openshorts) (MIT, ~9.4k★) | `git clone` + `docker compose up --build` | Detecta momentos virales de 15–60 s, subtítulos con faster-whisper, layouts SPLIT/SCREENCAST, servidor MCP y publicación automática con Upload-Post | Necesita Docker, WSL2 y 8 GB+ de RAM. Usa Gemini por defecto (admite un LLM local). No está comprobado que haga 60 fps ni normalización de audio | **Detectar momentos** |
| [claude-shorts](https://github.com/AgriciDaniel/claude-shorts) (MIT, ~444★): [skills.sh](https://skills.sh/agricidaniel/claude-shorts/shorts) | `npx skills add https://github.com/agricidaniel/claude-shorts --skill shorts` | Subtítulos karaoke con Remotion y exportación por plataforma. No usa APIs de pago | Requiere WSL2. No tiene layout facecam/gameplay | **Subtítulos** |
| [claude-video-shorts](https://www.skills.sh/agricidaniel/claude-video/claude-video-shorts) | `npx skills add https://github.com/agricidaniel/claude-video --skill claude-video-shorts` | Flags `--min-duration 20 --max-duration 40` y modo screen | Poca documentación. El backend VLM es desconocido | Alternativa |
| [clipify](https://github.com/louisedesadeleer/clipify) | repo | Opción split-screen y búsqueda de "momentos graciosos" | La página de skills.sh da 404, hay que revisar el repo | Probar |
| [universal-video-clipper](https://skills.sh/dkyazzentwatwa/vid-clipper/universal-video-clipper) | npx | — | Tiene avisos de seguridad (Snyk/Gen) | Descartada |
| [jperrello/shorts](https://github.com/jperrello/shorts) | brew | Normaliza el audio con loudnorm | Solo funciona en macOS y es inestable | Descartada |

### La mejor opción es combinar varias
Ninguna skill hace sola **facecam arriba + gameplay abajo con recorte por streamer, 60 fps y audio normalizado**. Por eso propongo:

1. **Skill propia `gta-shorts`** (núcleo, creada con `skill-creator`) con Python y FFmpeg:
   - Recorta la facecam y el gameplay con coordenadas guardadas por streamer en `streamers.json`, y los apila con `vstack` (facecam 1080x640 arriba, gameplay 1080x1280 abajo).
   - Saca 60 fps si la fuente los tiene. Si la fuente es de 30, mantiene la original o usa `minterpolate` como opción.
   - Audio: `loudnorm` a −14 LUFS / −1 dBTP, AAC 48 kHz a 192 kbps, y baja la radio bajo la voz cuando haga falta.
   - Censura +18: desenfoque o pixelado por tramos de tiempo, con pitido opcional.
   - Pone un hook de texto en los 2 primeros segundos y subtítulos con faster-whisper.
   - Exporta en H.264, CRF 18, 1080x1920.
2. **OpenShorts** para encontrar momentos en VODs largos.
3. **claude-shorts** como referencia para el estilo de los subtítulos.

---

## 2. Qué descargar

| Herramienta | Para qué |
|---|---|
| Git, Python 3.11, Node.js LTS | Base para los scripts y las skills |
| **FFmpeg** (build "full" de gyan.dev) | Recortes, apilado, 60 fps y audio |
| **yt-dlp** | Descargar VODs y clips de Twitch, Kick y YouTube |
| faster-whisper (con CUDA si tienes NVIDIA) | Subtítulos automáticos |
| WSL2 + Docker Desktop | Solo si usas OpenShorts o claude-shorts |
| **DaVinci Resolve** (gratis) | Edición fina y audio con Fairlight |
| **CapCut PC** | Edición rápida con plantillas y efectos |
| mpv / VLC | Revisar fps y audio |
| Audacity | Limpieza de audio |
| MediaInfo / ffprobe | Comprobar resolución, fps y LUFS |
| OBS Studio | Grabar si juegas tú |

---

## 3. Automatizar las subidas

| Plataforma | Vía oficial | Nota |
|---|---|---|
| YouTube Shorts | YouTube Data API v3 (OAuth, gratis) | La cuota por defecto da para unas 6 subidas al día |
| Instagram Reels + Facebook Reels | Meta Graph API | Necesitas cuenta Business/Creator, una página de FB y que Meta revise la app |
| TikTok | Content Posting API | Sin auditoría solo publica en privado |
| **Las 4 a la vez** | [Upload-Post](https://pypi.org/project/upload-post/) (de pago), Buffer o Metricool | Es lo más fácil para empezar |

Flujo: `creadores/<autor>/shorts/` → `creadores/<autor>/cola/` (vídeo + `.json` con título, descripción y hashtags por red) → `publish.py`.

```
python scripts/publish.py review            # ver la cola
python scripts/publish.py approve <nombre>  # tras revisarlo tú
python scripts/publish.py run --dry-run     # simular
python scripts/publish.py run               # publicar (1 por ejecución)
```
Las claves se configuran en `secrets/` (ver `secrets/LEEME.md`). Las 4 redes van por sus APIs oficiales (gratis): YouTube Data API, Graph API de Meta (Instagram y Facebook) y Content Posting API de TikTok. Upload-Post queda como alternativa de pago.

Para programarlo 3 veces al día, crea una tarea en el Programador de tareas de Windows:
```
schtasks /Create /TN "Vice Reactions 19h" /SC DAILY /ST 19:00 /TR "\"%LOCALAPPDATA%\Programs\Python\Python312\python.exe\" \"%USERPROFILE%\OneDrive\Escritorio\Videos\scripts\publish.py\" run"
```
(Repite con 13:00 y 22:00.)

---

## 4. Tipos de contenido y hooks
- **Reacciones de NPC**: "Este NPC no tenía que hacer ESTO 💀"
- **Momentos graciosos**: hay que empezar justo antes del golpe y cortar justo después de la reacción.
- **Radio y música**: debe sonar la voz del streamer, con la canción muy baja (por Content ID).
- **Escenas +18**: desenfoque más pitido. Usa "censurado" en el título, nunca la escena explícita.
- **Misiones**: reacción al giro o al final, sin spoilers en el título.
- **Glitches y bugs**: enseña el bug en el primer segundo.
- **Primeras impresiones**: ElRubius, DaniRep, Westcol, DjMaRiiO, Speed… Funcionan como serie: "La reacción de X a GTA VI".

Reglas: hook en menos de 1 s, nada de intros, subtítulos grandes en el centro y bucle limpio (que el final enlace con el principio).

---

## 5. Riesgos
- **Derechos**: el contenido pertenece a los streamers y a Rockstar. Sin permiso tendrás reclamaciones y strikes. Pide permiso o únete a sus programas de clippers, dales siempre crédito (@ en la descripción) y aporta edición propia.
- **Música de la radio de GTA VI**: tiene Content ID, así que silencia o baja mucho las canciones.
- **Contenido +18**: aunque esté censurado, puede reducir el alcance y la monetización.

---

## 6. Estructura de carpetas
```
Videos/
├─ ENLACES.md          bandeja: pega aquí los vídeos, por autor
├─ creadores/<autor>/  elrubius, westcol, danirep, djmariio, speed…
│   ├─ fuentes/<id>/   tramos descargados, subtítulos, momentos.md y receta.sh
│   ├─ shorts/         shorts 9:16 terminados (+ .ass editables)
│   ├─ cola/           pendientes de revisión o aprobados (+ .json con título y texto)
│   └─ publicados/
├─ aprendizaje/        patrones, referencias y registro de cada short
├─ FotosPerfil/        identidad del canal (perfiles, banner, bios)
├─ docs/               textos para las auditorías de YouTube y TikTok
├─ scripts/            gta_shorts.py, scout.py, publish.py, auth.py, programar.ps1
├─ secrets/            claves y tokens (solo los escribe el usuario)
└─ streamers.json      facecam, gameplay y canales de cada streamer
```

## 7. Siguientes pasos
1. Instalar FFmpeg, yt-dlp y Python.
2. Crear la skill `gta-shorts` y calibrar `streamers.json` con un clip real de cada streamer.
3. Hacer un short de prueba y comprobarlo: `ffprobe` (1080x1920, 60 fps) y loudnorm (unos −14 LUFS).
4. Crear las cuentas @vice_reactions y conectarlas con `scripts/auth.py` (ver `secrets/LEEME.md`).
5. Ritmo: 2 shorts al día (12:00 y 19:00, hora de Colombia).
