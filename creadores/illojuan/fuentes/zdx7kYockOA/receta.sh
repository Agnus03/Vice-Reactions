#!/usr/bin/env bash
# Receta de los shorts de "IlloJuan JUEGA GTA 6 - DÍA 11 (MEJORES MOMENTOS)", recopilación de Paconi Ediciones:
# https://www.youtube.com/watch?v=zdx7kYockOA  (53 min, editada: cam pequeña a la izquierda → --facecam paconi;
# el editor amplía la cam en algunos planos y la cam automática los detecta).
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/illojuan/fuentes/zdx7kYockOA/receta.sh [nombre_opcional]
# sec_INICIO_FIN.mp4 = tramo pedido a yt-dlp; --start/--end/--keep son tiempos del archivo (--keep, relativos a --start).
# Elegidos tras leer la transcripción entera, los comentarios (33) y previas a 360p (10 dic 2026). Ningún Short
# de estos momentos de IlloJuan en YouTube (ytsearch): solo recopilaciones largas con pocas vistas.
# DOS VERSIONES: la normal (≤45 s, hasta 60) va a YouTube; la larga (--larga, 61–75 s) a TikTok/Instagram/Facebook.
# Uso: receta.sh <nombre> rinde las dos; receta.sh <nombre>_larga, solo la larga.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/illojuan/fuentes/zdx7kYockOA
U="https://www.youtube.com/watch?v=zdx7kYockOA"
ONLY="${1:-}"

r() {  # r <nombre> <INICIO_FIN> [args...]   (con --larga: versión de TikTok, usa <nombre>_larga.ass)
  local name="$1" sec="$2"; shift 2
  [ -n "$ONLY" ] && [ "$ONLY" != "$name" ] && [ "$ONLY" != "${name}_larga" ] && return 0
  local ass="$name"; [[ " $* " == *" --larga "* ]] && ass="${name}_larga"
  [ -n "$ONLY" ] && [ "$ONLY" != "$ass" ] && [ "$ONLY" != "$name" ] && return 0
  local subs=(--subs-vtt "$D/subs.es.vtt" --vtt-offset "${sec%%_*}")
  [ -f "creadores/illojuan/shorts/$ass.ass" ] && subs=(--subs-file "creadores/illojuan/shorts/$ass.ass")
  # --cam-umbral 30: la cam ampliada por el editor se parece en color a la normal (con 4× la mediana no se detecta)
  "$PY" -I -W ignore scripts/gta_shorts.py render "$D/sec_$sec.mp4" --streamer illojuan --facecam paconi --cam-umbral 30 --queue \
    --source "$U" --name "$name" "${subs[@]}" "$@" 2>&1 | grep -E "^\[(ok|error|aviso)|Traceback|rror:"
}

# 1. Aparca el helicóptero en la carretera (2:52–3:13): sale a buscar la pista del easter egg, una camioneta no frena
#    y lo aplasta contra el helicóptero → ELIMINADO → «Que ese tío no haya frenado no tiene ningún sentido… ha hecho
#    un farruquito». Corta y en bucle: sin versión larga (lo de antes es buscar en el mapa).
#    De 3:00.6 a 3:13 el editor amplía la cam (la detección no lo ve: mismos colores) → --completo.
r il_helicoptero_camioneta 00148_00212 --start 24.0 --end 45.0 --completo 8.6-21 \
  --category npc --hook "ATERRIZA EN LA CARRETERA… Y UNA CAMIONETA NO FRENA" --hook-type curiosidad --first-shot cara \
  --promesa 4.0 \
  --title "IlloJuan aparca el helicóptero en la carretera y una camioneta NO FRENA 🚁💀" \
  --descripcion "Deja el helicóptero en mitad de la carretera para buscar una pista del easter egg… y la camioneta ni frena. «Ha hecho un farruquito, tío» 🚁💀"

# 2. El portal a Vice City (14:19–15:11): termina el easter egg, sale un rayo de la máquina, «un portal»… y aparece
#    en el Malibú del Vice City de PS2. Normal: desde «mira, mira… un portal» hasta «con los YMCA, con las animaciones»,
#    quitando 5 s de silencio entre «qué guapo» y «guapísimo». Larga: sin cortes, desde «mete chispazo esto» hasta
#    Kent Paul («Oye, tú no deberías estar aquí»; habla en inglés → línea del juego con subs_add.py).
r il_portal_vicecity 00830_00962 --start 29.6 --end 80.5 --keep 0-38.2 43.8-50.9 \
  --category momentos --hook "ABRE UN PORTAL EN GTA 6… Y VIAJA AL VICE CITY DE PS2" --hook-type resultado --first-shot cara \
  --promesa 31.4 \
  --title "IlloJuan abre un PORTAL en GTA 6 y viaja a VICE CITY 🌀🌴" \
  --descripcion "Completa el easter egg, de la máquina sale un rayo… y el portal le deja en el Malibú del Vice City de PS2. «Te vas al Malibú del Vice City de la Play 2, tío» 🌀🌴"
r il_portal_vicecity 00830_00962 --larga --start 24.4 --end 101.2 \
  --category momentos --hook "ABRE UN PORTAL EN GTA 6… Y VIAJA AL VICE CITY DE PS2" --hook-type resultado --first-shot cara \
  --promesa 36.6 \
  --title "IlloJuan abre un PORTAL en GTA 6 y viaja a VICE CITY 🌀🌴" \
  --descripcion "Completa el easter egg, de la máquina sale un rayo… y el portal le deja en el Malibú del Vice City de PS2. «Te vas al Malibú del Vice City de la Play 2, tío» 🌀🌴"

# 3. El leviatán (42:51–44:29): siguiendo las pistas bucea hasta el fondo y aparece el esqueleto de un leviatán:
#    «Un leviatán… illo, illo, illo, mira lo grande que era esto» → la calavera → «¿Tú te imaginas esto vivo, tío?».
#    Normal: desde «un leviatán», quitando 14 s nadando en silencio antes de la calavera. Larga: desde «ahí parece que
#    hay algo… es un esqueleto», quitando 15 s de silencio antes de «un leviatán».
r il_leviatan 02545_02695 --start 58.8 --end 104.6 --keep 0-19.0 32.7-45.8 \
  --category momentos --hook "BUCEA EN EL MAR DE GTA 6… Y ENCUENTRA UN LEVIATÁN" --hook-type resultado --first-shot cara \
  --promesa 1.0 \
  --title "IlloJuan bucea en GTA 6 y encuentra el ESQUELETO de un LEVIATÁN 🐋😱" \
  --descripcion "Sigue las pistas del easter egg hasta el fondo del mar… y aparece un esqueleto del tamaño de un edificio. «¿Tú te imaginas esto vivo, tío?» 🐋😱"
r il_leviatan 02545_02695 --larga --start 26.5 --end 104.6 --keep 0-18.0 32.5-78.1 \
  --category momentos --hook "BUCEA EN EL MAR DE GTA 6… Y ENCUENTRA UN LEVIATÁN" --hook-type resultado --first-shot cara \
  --promesa 18.5 \
  --title "IlloJuan bucea en GTA 6 y encuentra el ESQUELETO de un LEVIATÁN 🐋😱" \
  --descripcion "Sigue las pistas del easter egg hasta el fondo del mar… y aparece un esqueleto del tamaño de un edificio. «¿Tú te imaginas esto vivo, tío?» 🐋😱"

# 4. El ritual (49:23–50:17): tras el libro «Sacrifice» deja un cuerpo en el pentagrama, se encienden las velas y Lucía
#    pide socorro → «Es mentira, es una alucinación, ¿no?… no es Lucía» → Lucía poseída le ataca (grito) → aparece Cal
#    → «¿Qué es este juego, tío?». Normal sin cortes (53 s). Larga: el libro («la única escapatoria es quemar») y salto
#    a «pero qué estoy haciendo». Las voces del juego van en inglés → líneas con subs_add.py.
r il_ritual_lucia 02770_03048 --start 193.4 --end 247.0 \
  --category momentos --hook "HACE UN RITUAL SATÁNICO… Y LUCÍA PIDE SOCORRO" --hook-type curiosidad --first-shot cara \
  --promesa 2.6 \
  --title "IlloJuan hace un RITUAL SATÁNICO en GTA 6 y acaba en PESADILLA 😱🕯️" \
  --descripcion "Encuentra un libro de sacrificios, deja un cuerpo en el pentagrama… y empieza a oír a Lucía pidiendo ayuda. «Es mentira, es una alucinación, ¿no?» 😱🕯️"
r il_ritual_lucia 02770_03048 --larga --start 44.5 --end 247.0 --keep 0-4.4 138.0-202.5 \
  --category momentos --hook "HACE UN RITUAL SATÁNICO… Y LUCÍA PIDE SOCORRO" --hook-type curiosidad --first-shot cara \
  --promesa 17.9 \
  --title "IlloJuan hace un RITUAL SATÁNICO en GTA 6 y acaba en PESADILLA 😱🕯️" \
  --descripcion "Encuentra un libro de sacrificios, deja un cuerpo en el pentagrama… y empieza a oír a Lucía pidiendo ayuda. «Es mentira, es una alucinación, ¿no?» 😱🕯️"
