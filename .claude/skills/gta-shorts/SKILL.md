---
name: gta-shorts
description: Crea shorts verticales 9:16 (historias completas de ≤60 s; partes solo si la historia lo exige) sobre GTA VI a partir de VODs o clips de streamers (ElRubius, DaniRep, Westcol, DjMaRiiO, Speed…), con facecam arriba, gameplay abajo, 60 fps, audio a −16 LUFS con ganancia fija (sin comprimir los gritos), censura +18, hook de texto, subtítulos y cola de publicación. Úsala cuando el usuario pida cortar, montar, censurar o preparar un short/reel/tiktok de GTA VI o calibrar la facecam de un streamer.
---

# gta-shorts

Script: `scripts/gta_shorts.py` (raíz del proyecto). Configuración por streamer: `streamers.json`.
**Reglas vigentes del canal en `SKILLS_GTA6_SHORTS.md`** (calidad antes que cantidad, clickbait real, eficiencia). Léelo antes de cortar.
Requisitos: `ffmpeg`/`ffprobe` y Python 3.10+ en el PATH. Opcional: `pip install faster-whisper` para `--subs` y `yt-dlp` para descargar.

## Flujo

0. **Explorar momentos ANTES de descargar.** Los enlaces llegan a `ENLACES.md` (por autor). Ejecuta `python scripts/scout.py --pendientes` (o `scout.py "<URL>"`) → `creadores/<autor>/fuentes/<id>/momentos.md`; el autor se detecta por el canal (`canales` en `streamers.json`). Lista los candidatos con su puntuación (comentarios con minuto y sus likes, heatmap, reacciones, risas, repeticiones), la categoría, el arco sugerido y el comando para bajar solo esos tramos. Aplica la skill **`enganche`** (checklist, ganchos, partes) y las reglas de `aprendizaje/patrones.md` a cada candidato. Con las secciones ya descargadas, se afina con `--media ARCHIVO@SEGUNDO --streamer X`.
   - **Guía paso a paso según el tipo de enlace: `aprendizaje/de_enlace_a_clips.md`.** Qué rinde de cada streamer: `aprendizaje/estudio_streamers.md`.
   - «Lo último de X» o «busca vídeos nuevos»: `python scripts/clip.py novedades [--streamer X]` lista sus vídeos de GTA recientes y marca los ya hechos.
   - `momentos.md` trae además: **comentarios más votados**, **picos del heatmap sin candidato** (mirarlos siempre: en Auron fueron dos de los mejores shorts), **opiniones sobre el juego** y un segundo comando de descarga para revisarlos. La transcripción entera queda en `transcripcion.txt` (bloques de 10 s): léela toda.
1. **Conseguir la fuente** en `creadores/<autor>/fuentes/<id>/`. YouTube suele limitar la descarga completa a ~160 KB/s (un vídeo de 30 min tarda casi una hora), así que:
   - Primero, solo los subtítulos automáticos, para leer la transcripción y elegir momentos (frases como "no me jodas", "¿qué haces?", "seis estrellas", risas):
     `yt-dlp --skip-download --write-auto-subs --sub-langs es --sub-format vtt -o "<carpeta>/subs.%(ext)s" <URL>`
   - Después, solo los tramos elegidos (el comando está al final de `momentos.md`: un tramo por candidato, ±8 s):
     `yt-dlp -f "bv*[height<=1080][fps>50]+ba/bv*[height<=1080]+ba" --merge-output-format mp4 --download-sections "*08:26-09:06" --download-sections "*23:00-23:45" -o "creadores/<autor>/fuentes/<id>/sec_%(section_start)05d_%(section_end)05d.%(ext)s" <URL>` (los números son **segundos** del vídeo: `sec_02660_02915` = 44:20–48:35)
   - Intenta primero 60 fps. Si la fuente no lo tiene, la salida queda a 30 fps salvo que uses `--interp`.
   - «Sign in to confirm you're not a bot»: con el permiso del usuario y Opera GX cerrado del todo, `--cookies-from-browser "opera:C:/Users/andre/AppData/Roaming/Opera Software/Opera GX Stable"` (scout y yt-dlp). Bajar todo en una tanda.
   - Para elegir los puntos de corte: `python scripts/clip.py hoja SEC.mp4 --desde 170 --hasta 240 [--paso 1]` (etiqueta con el segundo del archivo y el minuto del vídeo) y mírala con Read. `--subs` recorta solo la franja de subtítulos del juego para leer a los NPC. Palabra a palabra: `python scripts/clip.py texto <carpeta> --desde 47:00 --hasta 48:20 --palabras`.
2. **Calibrar** (una vez por streamer o cuando cambie su overlay):
   `python scripts/gta_shorts.py calibrate creadores/<autor>/fuentes/<id>/X.mp4 --streamer elrubius --at 00:10:00`
   Abre el PNG `creadores/<streamer>/calibrate_<streamer>.png`. Con la herramienta Read puedes verlo y proponer coordenadas.
   Escribe `facecam` y `gameplay` en `streamers.json` sobre una referencia de 1920x1080 (el script reescala a otras resoluciones). Proporciones ideales: facecam ≈1.69 (ancho/alto) y gameplay ≈0.84. Repite hasta que encajen.
   - **Cam ampliada por el editor** (Auron, Paconi): `python scripts/clip.py cam SEC.mp4 --streamer X` sugiere `--cam-umbral` y lista los planos que se mostrarán completos; compruébalos con `clip.py hoja`. Para la cara grande en un plano ampliado: posición con nombre en `facecams` + `--cam-tramo nombre=A-B`.
   - **Cam muy pequeña en origen** (<~350 px, Auron): se pixela al estirarla; `--cam-escala 0.65` la pone al 65 % sobre su copia desenfocada (solo si el usuario lo pide).
   - **Rótulos del directo encima del juego** (sorteos, alertas): `--game X,Y,W,H` sin esa franja (Auron #7: `--game 504,34,911,1046`).
3. **Elegir el momento**: no hay duración fija, **manda la historia**. Cada vídeo tiene que contar un arco completo: planteamiento, remate y reacción. Nunca cortes justo antes del remate.
   - Empieza en la frase que plantea la situación ("Pídete un taxi", "¿Qué pasa si entro con un arma?") y nunca con una intro.
   - **Primero, recortar a ≤60 s.** Solo si la historia no cabe sin perder el remate **y** tiene varios remates propios se divide en partes (`--part 1 --parts 3`, máximo 3), cada una con su mini-remate y terminando en suspense. Nunca dividir para alargar ni para sacar más vídeos: las partes rindieron menos que los sueltos (TikTok, 6 dic). Motivo del límite: en YouTube, un Short de más de 1 min con una reclamación de Content ID se bloquea en todo el mundo.
   - Quita el "aire muerto" (silencios, recorridos sin nada) con `--keep` para cortes en salto y mantener el ritmo.
   - **Dos momentos en tramos distintos** (planteamiento a las 1:25, remate a las 12:33): `python scripts/clip.py juntar <carpeta>/junta_X.mkv SEC_A.mp4@5-20 SEC_B.mp4@310-375` crea el archivo y su `.vtt`; render con `--subs-vtt junta_X.vtt --vtt-offset 0` y un solo corte en `--keep`. El gancho explica el salto («11 MINUTOS DESPUÉS»).
   - **El remate se comprueba en la imagen a 4 fps** antes de escribir el título: el streamer puede creer algo que no pasó («aunque la haya matado»: fue otro coche).
4. **Renderizar**:
   ```
   python scripts/gta_shorts.py render creadores/<autor>/fuentes/<id>/X.mp4 --streamer elrubius \
     --start 00:12:30 --end 00:13:02 --hook "EL NPC MÁS RARO DE GTA VI" \
     --title "Rubius …" --promesa 18.5 --subs-vtt …/subs.es.vtt --vtt-offset 750 --queue --category npc
   ```
   Los tiempos de `--censor`, `--mute` y `--music` son **relativos al inicio del clip**.
   - **GPU por defecto**: decodifica con NVDEC (`-hwaccel cuda`, con alternativa `d3d11va` o CPU) y codifica con NVENC a `--cq 21`, con techo de 10 Mbps. `--cpu` usa libx264.
   - La detección de planos sin cam y la medida de sonoridad se guardan en `fuentes/<id>/cache.json`: repetir un render (tras `fix-subs`) es más rápido.
   - `--queue` **mueve** el mp4 a la cola (no lo duplica). El `.ass` editable se queda en `shorts/`.
5. **Verificar** antes de dar el short por bueno:
   - `ffprobe -v error -show_entries stream=width,height,r_frame_rate -of csv=p=0 creadores/<autor>/cola/<name>.mp4` debe dar 1080x1920 y 60/1 (o la fps nativa).
   - `ffmpeg -i creadores/<autor>/cola/<name>.mp4 -af ebur128 -f null -` debe dar I ≈ −16 LUFS y LRA parecido al del original (si baja mucho, algo está comprimiendo la reacción).
   - Que la promesa del título se vea en el segundo `--promesa`.
   - Subtítulos: `python scripts/clip.py whisper creadores/<autor>/cola/<name>.mp4 --desde 10 --hasta 20` dice lo que se oye de verdad; corrige con `fix-subs` (el VTT confunde palabras y deja `***` donde YouTube tapó un taco).
   - Hoja del short terminado (`clip.py hoja … --paso 3`): la cara en el primer fotograma, ningún plano con la cortina en vez de la cara, el final con «SIGUE EN LA PARTE n» si es una serie.
   - Que el usuario lo vea en mpv/VLC: la cara completa, el HUD legible y la censura cubriendo todo.

6. **Publicar** (`scripts/publish.py`, APIs oficiales de las 4 redes; conexión con `scripts/auth.py`, guía en `secrets/LEEME.md`):
   - Todo va por autor: `creadores/<autor>/{fuentes,shorts,cola,publicados}`.
   - `python scripts/publish.py review` muestra las colas de todos los autores.
   - `python scripts/publish.py revisar --abrir` abre una página con los pendientes para que el usuario marque ✅/❌ y pegue el resultado.
   - `python scripts/publish.py approve <name>…` o `approve --autor X --todos` solo se hace con el visto bueno **del usuario**, después de ver los vídeos.
   - `python scripts/publish.py run --dry-run` y después `run`:
     - publica 1 short por ejecución (`--limit N` para más), por orden de aprobación;
     - en YouTube reparte 1–2 al día: cada subida queda programada en la siguiente hora libre (12:00 o 19:00). `--ya` publica en el momento;
     - en las series, la parte N espera, **en cada red**, a que la N-1 haya salido;
     - las redes sin conectar (Meta por ahora) se saltan sin contar como fallo;
     - si se agota la cuota de YouTube (`[cuota]`), no cuenta como fallo y sigue tras las 03:00;
     - reintenta solo las redes que fallaron; tras 3 intentos fallidos, el short pasa a `error`;
     - al salir en todas sus redes, el `.json` pasa a `publicados/` y **el mp4 se borra** (`borrar_tras_publicar`).
   - Las tareas de Windows "Vice Reactions 12h/19h" (`scripts/programar.ps1`) ejecutan `run --log` → `logs/publicar.log`.
   - `python scripts/auth.py estado --probar` dice qué redes están conectadas.
   - En `publish_config.json` se elige el backend de cada red. TikTok está en `null`: no aprueba apps de uso privado, así que el usuario lo sube a mano. Si quiere programarlos, `python scripts/publish.py tiktok-semana --abrir` prepara vídeos numerados, textos y hora.
   - `python scripts/publish.py carpeta --autor X [nombres en orden] --abrir`: deja los aprobados en `~/Videos/Vice Reactions/para_subir/<autor>_<fecha>/` (numerados, `textos.txt` y `SUBIR.html` con botón de copiar). Los mueve fuera de OneDrive y los `.json` apuntan ahí, así que `run` los sigue encontrando. `run --autor X` publica solo los de un autor.
7. **Limpiar**: `python scripts/gta_shorts.py limpiar` (simula) y después `limpiar --si`. Borra los renders que ya están en la cola o publicados, `shorts/_pruebas/` y la media de las fuentes sin shorts pendientes de revisión. Se quedan `momentos.md`, los subtítulos, `info.json`, `cache.json` y `receta.sh`.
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
| `--cpu` / `--cq 21` | Por defecto codifica con NVENC (GPU) a cq 21, con techo de 10 Mbps. `--cpu` usa libx264. `--nvenc` ya no hace falta (se acepta por compatibilidad) |
| `--facecam arriba` / `--cam-tramo izquierda=6.4-11.4` | La cam cambia de sitio en algunos directos (DjMaRiiO: a la izquierda en juego, arriba en cinemáticas y en el club). Posiciones con nombre en `facecams` de `streamers.json`. `--cam-tramo` cambia la cam solo en esos tramos (línea final, como `--censor`) |
| `--cam-umbral 30` / `--completo 8.6-21` | Recopilaciones editadas (Paconi): el editor amplía la cam y la detección de planos sin cam no lo ve. `--cam-umbral` baja el umbral (por defecto 4× la mediana, mín. 25); `--completo` fuerza el fotograma completo en esos tramos (línea final) |
| `--cam-escala 0.65` | Cam muy pequeña en origen (Auron, ~300 px): ocupa ese ancho de la franja, limpia (`hqdn3d`) y enfocada (`cas`), centrada sobre su copia desenfocada. También como `cam_escala` en `streamers.json` (afecta a todos sus shorts) |
| `--imagen RUTA@INICIO-FIN@TEXTO` | Foto "editada" (pegatina redonda con borde blanco y rótulo amarillo) arriba a la derecha del gameplay cuando se nombra a alguien. La foto la da el usuario o se descarga con su permiso |
| `--descripcion "…"` | Frase con lo que pasa y una cita del streamer; va en la descripción tras el título |
| `--promesa SEG` | Segundo del short en el que se ve lo que promete el título. Se guarda en `shorts.jsonl` y avisa si cae fuera del clip |
| `--queue` | **Mueve** a `creadores/<autor>/cola/` con un `.json` en estado `pending_review` |
| `--larga` | Versión para TikTok (61–75 s; TikTok solo paga vídeos de más de 1 min), con el mismo `--name` y sus propios tiempos. Se guarda como `<name>_larga.mp4` (y su `.ass`) y se enlaza al `.json` de la normal (`video_larga`). `publish.py` la sube a TikTok, Instagram y Facebook; YouTube usa la normal (≤45 s, hasta 60). Primero se renderiza la normal |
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
