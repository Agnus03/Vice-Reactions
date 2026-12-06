#!/usr/bin/env bash
# Receta de los shorts de "Conseguí 6 Estrellas en GTA 6" (ElRubius) — https://www.youtube.com/watch?v=NrNdw_Y6_bI
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/elrubius/fuentes/NrNdw_Y6_bI/receta.sh [nombre_opcional]
# Los subtítulos corregidos están en creadores/elrubius/shorts/<nombre>.ass (editarlos con "gta_shorts.py fix-subs" y volver a ejecutar).
# Las secciones arc_*.mp4 se descargaron con yt-dlp --download-sections. Si se regeneran los subtítulos desde
# subs.es.vtt (--subs-vtt en vez de --subs-file), --vtt-offset es el segundo del vídeo original en el que empieza
# cada sección: taxi 478, aeropuerto 650, base 960, 6 estrellas 1200.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/elrubius/fuentes/NrNdw_Y6_bI
U="https://www.youtube.com/watch?v=NrNdw_Y6_bI"
ONLY="${1:-}"

r() {  # r <nombre> <fuente> [args...]
  local name="$1" src="$2"; shift 2
  [ -n "$ONLY" ] && [ "$ONLY" != "$name" ] && return 0
  "$PY" -I -W ignore scripts/gta_shorts.py render "$D/$src" --streamer elrubius --nvenc --queue \
    --source "$U" --name "$name" --subs-file "creadores/elrubius/shorts/$name.ass" "$@" 2>&1 | grep -E "^\[(ok|error)|Traceback|rror:"
}

# --- Historias de una sola parte
r rubius_uber arc_taxi.mp4 --start 8.2 --end 63.55 --category npc --hook-type curiosidad --first-shot texto \
  --scout-score 40.33 --comment-likes 466 \
  --hook "PIDIÓ UN UBER EN GTA 6 Y PASÓ ESTO" --title "Rubius pide un Uber en GTA 6 y acaba fatal 💀"
r rubius_excavadora sec_glitch.mp4 --start 15.0 --end 52.0 --keep 0-13.0 15.5-37.0 --progress-bar \
  --category primeras-impresiones --hook "LA FÍSICA DE GTA 6 ES DEMASIADO REAL" --hook-type curiosidad --first-shot accion \
  --scout-score 16.75 --comment-likes 5 --title "Rubius descubre la física más realista de GTA 6 con una excavadora 😳"

# --- Serie: base militar (3 partes). Salió de scout.py: comentarios en 17:31 (35 likes) y 18:56 (103 likes).
#     p2 lleva la frase del guardia añadida con scripts/subs_add.py (el juego la enseña solo 1 s).
#     arc_jet.mkv = sec_helicoptero_a (17:56–18:26) + sec_juegonuevo (18:26–19:15) unidos (offset 1076).
B="--parts 3 --series rubius_base_militar --category npc"
r rubius_base_militar_p1 arc_base.mp4 $B --part 1 --start 24.5 --end 82.35 --hook-type curiosidad --first-shot accion \
  --hook "LO ECHARON DE LA BASE MILITAR... Y VOLVIÓ" --title "Echan a Rubius de la base militar de GTA 6… y vuelve 😂"
r rubius_base_militar_p2 arc_base.mp4 $B --part 2 --start 82.4 --end 115.9 --punch-in 27.8-30.8 \
  --hook "«MENUDA OBSESIÓN TIENEN CON NOSOTROS»" --hook-type cita --first-shot accion --scout-score 32.05 --comment-likes 35 \
  --title "Los guardias de la base militar ya no aguantan a Rubius en GTA 6 😂"
r rubius_base_militar_p3 arc_jet.mkv --parts 3 --series rubius_base_militar --category momentos --part 3 \
  --start 7.9 --end 63.5 --keep 0-10.5 17.1-25.1 29.6-55.6 --cold-open 41.9-45.0 \
  --hook "RUBIUS ROBA UN CAZA DE LA BASE MILITAR" --hook-type resultado --first-shot accion --scout-score 37.78 \
  --comment-likes 103 --title "Rubius roba un caza de la base militar de GTA 6 ✈️💥"

# --- Serie: aeropuerto (3 partes)
A="--parts 3 --series rubius_aeropuerto --category momentos"
r rubius_aeropuerto_p1 arc_aeropuerto.mp4 $A --part 1 --start 9.0 --end 67.6 --hook-type pregunta --first-shot accion \
  --hook "¿SE PUEDE PASAR UN ARMA POR EL AEROPUERTO DE GTA 6?" --title "Rubius intenta colar un arma en el aeropuerto de GTA 6 ✈️"
r rubius_aeropuerto_p2 arc_aeropuerto.mp4 $A --part 2 --start 63.8 --end 128.6 --keep 0-10.7 14.7-36.2 40.2-64.8 \
  --hook-type curiosidad --first-shot accion \
  --hook "HUYE DE LA POLICÍA... DENTRO DE UN AVIÓN" --title "Rubius huye de la policía dentro del aeropuerto de GTA 6 🚨"
r rubius_aeropuerto_p3 arc_aeropuerto.mp4 $A --part 3 --start 128.6 --end 211.3 --keep 0-4.4 16.4-20.4 24.4-27.4 31.1-51.9 59.7-82.7 \
  --hook-type resultado --first-shot accion --scout-score 14.13 --comment-likes 8 \
  --hook "SE ROBÓ UN AVIÓN EN GTA 6" --title "Rubius roba un avión en GTA 6 y salta en paracaídas ✈️💥"

# --- Serie: 6 estrellas (4 partes)
E="--parts 4 --series rubius_6_estrellas --category momentos"
r rubius_6_estrellas_p1 arc_6estrellas.mp4 $E --part 1 --start 60.8 --end 126.5 --keep 0-46.8 55.0-65.7 \
  --hook-type pregunta --first-shot accion --scout-score 10.0 \
  --hook "¿SE PUEDEN CONSEGUIR 6 ESTRELLAS EN GTA 6?" --title "Rubius intenta conseguir 6 estrellas en GTA 6 con un caza ⭐"
r rubius_6_estrellas_p2 arc_6estrellas.mp4 $E --part 2 --start 126.6 --end 174.2 --keep 0-15.6 20.4-47.6 \
  --hook-type curiosidad --first-shot accion \
  --hook "LO DERRIBAN... Y SE SUBE A UN TANQUE" --title "Derriban a Rubius y se sube a un tanque en GTA 6 💥"
r rubius_6_estrellas_p3 arc_6estrellas.mp4 $E --part 3 --start 177.6 --end 218.3 --hook-type curiosidad --first-shot cara \
  --hook "TANQUE CONTRA TANQUE POR LAS 6 ESTRELLAS" --title "Rubius consigue las 6 estrellas en GTA 6 con un tanque ⭐"
r rubius_6_estrellas_p4 arc_6estrellas.mp4 $E --part 4 --start 224.2 --end 340.9 --keep 0-4.4 27.1-31.8 36.3-43.4 53.6-60.8 77.3-85.4 90.0-105.8 109.6-116.7 \
  --hook-type esto-pasa --first-shot accion --scout-score 11.88 --comment-likes 1 \
  --hook "ESTO PASA SI TIENES 6 ESTRELLAS EN GTA 6" --title "Esto le pasa a Rubius cuando tiene 6 estrellas en GTA 6 😳"
