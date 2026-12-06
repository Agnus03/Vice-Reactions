---
name: gta-shorts
description: Crea shorts verticales 9:16 (historias completas; series en Parte 1/2/3 de ≤59 s si son largas) sobre GTA VI a partir de VODs o clips de streamers (ElRubius, DaniRep, Westcol, DjMaRiiO, Speed…), con facecam arriba, gameplay abajo, 60 fps, audio normalizado a −14 LUFS, censura +18, hook de texto, subtítulos y cola de publicación. Úsala cuando el usuario pida cortar, montar, censurar o preparar un short/reel/tiktok de GTA VI o calibrar la facecam de un streamer.
---

# gta-shorts

Script: `scripts/gta_shorts.py` (raíz del proyecto). Configuración por streamer: `streamers.json`.
Requisitos: `ffmpeg`/`ffprobe` y Python 3.10+ en el PATH. Opcional: `pip install faster-whisper` para `--subs` y `yt-dlp` para descargar.

## Flujo

0. **Explorar momentos ANTES de descargar.** Los enlaces llegan a `ENLACES.md` (por autor). Ejecuta `python scripts/scout.py --pendientes` (o `scout.py "<URL>"`) → `creadores/<autor>/fuentes/<id>/momentos.md`; el autor se detecta por el canal (`canales` en `streamers.json`). Lista los candidatos con su puntuación (comentarios con minuto y sus likes, heatmap, reacciones, risas, repeticiones), la categoría, el arco sugerido y el comando para bajar solo esos tramos. Aplica la skill **`enganche`** (checklist, ganchos, partes) y las reglas de `aprendizaje/patrones.md` a cada candidato. Con las secciones ya descargadas, se afina con `--media ARCHIVO@SEGUNDO --streamer X`.
1. **Conseguir la fuente** en `creadores/<autor>/fuentes/<id>/`. YouTube suele limitar la descarga completa a ~160 KB/s (un vídeo de 30 min tarda casi una hora), así que:
   - Primero, solo los subtítulos automáticos, para leer la transcripción y elegir momentos (frases como "no me jodas", "¿qué haces?", "seis estrellas", risas):
     `yt-dlp --skip-download --write-auto-subs --sub-langs es --sub-format vtt -o "<carpeta>/subs.%(ext)s" <URL>`
   - Después, solo los tramos elegidos, con un margen de ±10 s:
     `yt-dlp -f "bv*[height<=1080][fps>50]+ba/bv*[height<=1080]+ba" --merge-output-format mp4 --download-sections "*08:26-09:06" --download-sections "*23:00-23:45" -o "creadores/<autor>/fuentes/<id>/sec_%(section_start)04d.%(ext)s" <URL>`
   - Intenta primero 60 fps. Si la fuente no lo tiene, la salida queda a 30 fps salvo que uses `--interp`.
   - Para elegir los puntos de corte, haz una hoja de contacto a 1 fps (`fps=1,scale=240:-1,drawtext=...%{eif\:t\:d}...,tile=8x7`) y mírala con Read.
2. **Calibrar** (una vez por streamer o cuando cambie su overlay):
   `python scripts/gta_shorts.py calibrate creadores/<autor>/fuentes/<id>/X.mp4 --streamer elrubius --at 00:10:00`
   Abre el PNG `creadores/<streamer>/calibrate_<streamer>.png`. Con la herramienta Read puedes verlo y proponer coordenadas.
   Escribe `facecam` y `gameplay` en `streamers.json` sobre una referencia de 1920x1080 (el script reescala a otras resoluciones). Proporciones ideales: facecam ≈1.69 (ancho/alto) y gameplay ≈0.84. Repite hasta que encajen.
3. **Elegir el momento**: no hay duración fija, **manda la historia**. Cada vídeo tiene que contar un arco completo: planteamiento, remate y reacción. Nunca cortes justo antes del remate.
   - Empieza en la frase que plantea la situación ("Pídete un taxi", "¿Qué pasa si entro con un arma?") y nunca con una intro.
   - Si la historia pasa de ~59 s, **divídela en partes** (`--part 1 --parts 3`). Cada parte termina en suspense (lo persiguen, lo derriban, "tanque contra tanque") y la siguiente empieza justo ahí. Motivo: en YouTube, un Short de más de 1 min con una reclamación de Content ID se bloquea en todo el mundo. TikTok y Facebook admiten más, pero las partes también multiplican las visualizaciones.
   - Quita el "aire muerto" (silencios, recorridos sin nada) con `--keep` para cortes en salto y mantener el ritmo.
4. **Renderizar**:
   ```
   python scripts/gta_shorts.py render creadores/<autor>/fuentes/<id>/X.mp4 --streamer elrubius \
     --start 00:12:30 --end 00:13:02 --hook "EL NPC MÁS RARO DE GTA VI" \
     --subs --nvenc --queue --category npc
   ```
   Los tiempos de `--censor`, `--mute` y `--music` son **relativos al inicio del clip**.
5. **Verificar** antes de dar el short por bueno:
   - `ffprobe -v error -show_entries stream=width,height,r_frame_rate -of csv=p=0 creadores/<autor>/shorts/<name>.mp4` debe dar 1080x1920 y 60/1 (o la fps nativa).
   - `ffmpeg -i creadores/<autor>/shorts/<name>.mp4 -af ebur128 -f null -` debe dar I ≈ −14 LUFS.
   - Que el usuario lo vea en mpv/VLC: la cara completa, el HUD legible y la censura cubriendo todo.

6. **Publicar** (`scripts/publish.py`, APIs oficiales de las 4 redes; conexión con `scripts/auth.py`, guía en `secrets/LEEME.md`):
   - Todo va por autor: `creadores/<autor>/{fuentes,shorts,cola,publicados}`.
   - `python scripts/publish.py review` muestra las colas de todos los autores.
   - `python scripts/publish.py approve <name>…` o `approve --autor X --todos` solo lo ejecuta **el usuario**, después de ver los vídeos.
   - `python scripts/publish.py run --dry-run` y después `run`:
     - publica 1 short por ejecución, por orden de aprobación;
     - en las series, la parte N espera a que la N-1 esté publicada;
     - reintenta solo las redes que fallaron; tras 3 intentos fallidos, el short pasa a `error`.
   - Las tareas de Windows "Vice Reactions 12h/19h" (`scripts/programar.ps1`) ejecutan `run --log` → `logs/publicar.log`.
   - `python scripts/auth.py estado --probar` dice qué redes están conectadas.
   - En `publish_config.json` se elige el backend de cada red y el modo de TikTok: `inbox` (borrador en la app) o `direct`.
   - Nunca pidas ni teclees contraseñas o claves: las escribe el usuario en `secrets/.env`.

## Opciones clave
| Opción | Uso |
|---|---|
| `--censor 12-15 20-22` | Desenfoca el gameplay y muestra "CENSURADO" en esos tramos. `--censor-area all` cubre también la facecam |
| `--beep` | Silencia y pone un pitido en los tramos censurados |
| `--mute 5-18` | Silencia el audio (canción con Content ID) |
| `--music 5-18 --duck-db -18` | Baja la radio sin quitarla. Si la voz va en la misma pista, también baja |
| `--layout stack` (por defecto) | Facecam arriba y gameplay abajo. Detecta solo los planos en los que el editor quita o amplía la cam y en ellos muestra el fotograma completo sobre fondo desenfocado (`--no-auto-cam` lo desactiva) |
| `--layout blur [--zoom 1.33]` | Para fuentes sin facecam: gameplay centrado sobre fondo desenfocado. Se puede fijar por streamer con `"layout": "blur"` en `streamers.json` |
| `--subs [--lang es --whisper-model small]` | Subtítulos karaoke. Los tacos salen censurados (`J*DER`; `--no-mask` lo desactiva). `--subs-prompt` da vocabulario (nombres propios) a Whisper |
| `fix-subs creadores/<autor>/shorts/<name>.ass "TEXTO MAL=TEXTO BIEN"` | Subcomando: corrige frases del `.ass` aunque estén repartidas entre varias líneas, y redistribuye los tiempos del karaoke. Con nada tras el `=` borra la frase. Pásale el texto en MAYÚSCULAS y con la puntuación tal como sale en el `.ass` |
| `--subs-file creadores/<autor>/shorts/<name>.ass` | Whisper "small" falla en algunas palabras (p. ej. "se destrellas" en vez de "seis estrellas"). **Revisa siempre** el `.ass` que se guarda en `creadores/<autor>/shorts/`, corrígelo y vuelve a renderizar con esta opción. Si la fuente es de YouTube, contrasta con sus subtítulos automáticos (`.vtt`, con tiempos por palabra) |
| `--source <URL>` | Añade "Vídeo completo: URL" a la descripción en la cola |
| `--subs-vtt subs.es.vtt --vtt-offset 1200` | Subtítulos a partir de los automáticos de YouTube (tiempos por palabra, suelen acertar más que Whisper "small"). El offset es el segundo del vídeo original en el que empieza el archivo descargado (p. ej. 1200 si la sección empieza en 20:00) |
| `--keep 0-12.5 18-61` | Cortes en salto: conserva solo esos tramos (relativos a `--start`). Después, `--censor`, `--mute` y `--music` se dan en la línea de tiempo ya recortada |
| `--cold-open A-B` | Variante A/B: el short arranca con 1–3 s del remate y luego sigue la historia. Los tiempos van relativos a `--start`, como en `--keep`, y tienen que caer dentro de la historia |
| `--punch-in A-B …` | Variante A/B: zoom suave a la cam (1→1,12) en el pico de la reacción. Solo en layout stack |
| `--progress-bar` | Variante A/B: barra amarilla de 8 px que crece entre la cam y el gameplay |
| `--hook-type`, `--first-shot`, `--scout-score`, `--comment-likes` | Solo para el registro en `aprendizaje/shorts.jsonl`: tipo de gancho (ver skill `enganche`), qué se ve en el primer fotograma, y la puntuación y los likes que dio `scout.py` |
| `scripts/subs_add.py creadores/<autor>/shorts/<name>.ass "8.6-10.9\|AGENTE\|TEXTO"` | Añade al `.ass` líneas que la transcripción no recoge (frases de NPC que la gente cita) y las marca con el hablante en verde. Después se renderiza con `--subs-file` |
| `--part 2 --parts 3` | Etiqueta "PARTE 2/3", aviso final "SIGUE EN LA PARTE 3 »" (salvo en la última), "(Parte 2/3)" en el título y `series`/`part` en la cola. Usa nombres `<serie>_p1`, `_p2`… para que se publiquen en orden |
| `--interp` | Interpola de 30 a 60 fps. Es lento y puede dar artefactos en escenas rápidas |
| `--nvenc` | Codifica con la GPU NVIDIA (RTX 3050). Sin la opción usa libx264 CRF 18 slow |
| `--queue` | Copia a `creadores/<autor>/cola/` con un `.json` en estado `pending_review` |
| `--no-credit` | Oculta el @ del streamer (por defecto se muestra) |

## Reglas
- Convención de tiempos: `--censor`, `--mute`, `--music`, `--punch-in` y el `.ass` van en la línea de tiempo de la historia, sin contar el cold open. El script los desplaza solo, así que añadir o quitar `--cold-open` no obliga a tocar nada más.
- Cada render correcto actualiza su línea en `aprendizaje/shorts.jsonl`, buscándola por `name` y sin duplicados. Los campos que se añadan después (las métricas) se conservan.
- Antes de cada render, pasa la checklist de la skill `enganche`. Después de cada tanda, anota en `aprendizaje/patrones.md` lo aprendido: el feedback del usuario va como `[usuario]` y las métricas como `[propio]` (ver `PENDIENTES.md`).
- Acredita siempre al streamer (el @ en el vídeo y en la descripción). Recuérdale al usuario que necesita permiso o estar en el programa de clippers del streamer.
- Contenido +18: siempre con `--censor` y `--beep`. Nunca dejes desnudos visibles ni los describas en el título.
- Música de la radio: usa `--mute` o `--duck-db -18` en tramos de canciones con licencia.
- Impact no tiene emojis. No los metas en `--hook`: añádelos en el título o la descripción del `.json`. Los ganchos de más de 28 caracteres se parten solos en 2 líneas.
- Zona segura: TikTok, Reels y Shorts tapan con su interfaz ~150 px arriba, ~400 px abajo y la franja derecha. El hook, los subtítulos y el @ ya se colocan dentro de la zona visible.
- Nunca publiques sin revisión: los `.json` empiezan en `pending_review` y solo el usuario los pasa a `approved`.
