#!/usr/bin/env bash
# Receta de los shorts de "ME HICE MILLONARIO VENDIENDO UN SUPER COCHE POLICIAL EN GTA 6" (DaniRep, 31 min, editado):
# https://www.youtube.com/watch?v=LKvtVN-WMxs  (YouTube pedía "no eres un bot": tramo bajado con --cookies-from-browser
# de Opera GX, con Opera cerrado y permiso del usuario, 11 dic).
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/danirep/fuentes/LKvtVN-WMxs/receta.sh [nombre_opcional]
# sec_01495_01825.mp4 = 24:55–30:25 (inicio real 1495). --start/--end/--keep son tiempos del archivo.
# Elegido tras leer la transcripción entera, los 165 comentarios ("Dani a veces es desesperante verte, pero entretienes",
# 50 likes) y previas a 360p. Ningún Short del robo en YouTube (ytsearch).
# SERIE DE 3 PARTES (el robo del Pegassi Infernus en la comisaría, 25:13–28:31): cada parte con su remate propio.
# DOS VERSIONES por parte: normal (≤59 s) para YouTube; larga (--larga, 61–75 s) para TikTok/Instagram/Facebook.
# TikTok (semáforo): amarillo. Se juega con Lucía de espaldas con vestido corto y la llama "inútil" (no sexual).
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/danirep/fuentes/LKvtVN-WMxs
U="https://www.youtube.com/watch?v=LKvtVN-WMxs"
ONLY="${1:-}"

r() {  # r <nombre> <INICIO_FIN> [args...]   (con --larga: versión de TikTok, usa <nombre>_larga.ass)
  local name="$1" sec="$2"; shift 2
  [ -n "$ONLY" ] && [ "$ONLY" != "$name" ] && [ "$ONLY" != "${name}_larga" ] && return 0
  local ass="$name"; [[ " $* " == *" --larga "* ]] && ass="${name}_larga"
  [ -n "$ONLY" ] && [ "$ONLY" != "$ass" ] && [ "$ONLY" != "$name" ] && return 0
  local subs=(--subs-vtt "$D/subs.es.vtt" --vtt-offset "${sec%%_*}")
  [ -f "creadores/danirep/shorts/$ass.ass" ] && subs=(--subs-file "creadores/danirep/shorts/$ass.ass")
  "$PY" -I -W ignore scripts/gta_shorts.py render "$D/sec_$sec.mp4" --streamer danirep --queue \
    --source "$U" --name "$name" "${subs[@]}" "$@" 2>&1 | grep -E "^\[(ok|error|aviso)|Traceback|rror:"
}

T1="DaniRep roba un SUPERCOCHE de la comisaría y salta desde el TEJADO 🚔💀"
D1="Encuentra por fin el Pegassi Infernus en el parking de la comisaría y se pregunta si podrá saltar desde arriba… «Sí que puedo, sí que puedo» 🚔💀"
# Parte 1 (25:13–26:19): «¿dónde c*ño está el Pegassi Infernus? Lo habéis metido en el cuarto de baño» → lo encuentra
# → «¿podré saltar desde arriba de la comisaría? Sí que puedo» → salta → cae en las vías: «no contaba yo con que pasara
# el tren… salto acrobático fallido» (acaba ahí: luego abre el mapa). Normal: fuera 18 s de charla sobre lo que
# pagará Randy (43,6 s). Larga: sin cortes (62 s).
r dani_infernus_p1 01495_01825 --part 1 --parts 3 --start 18.4 --end 80.4 --keep 0-20.6 39.0-62.0 \
  --category misiones --hook "ROBA UN COCHE DE COMISARÍA… Y SALTA DESDE EL TEJADO" --hook-type resultado --first-shot cara \
  --promesa 33.2 --title "$T1" --descripcion "$D1"
r dani_infernus_p1 01495_01825 --larga --part 1 --parts 3 --start 18.4 --end 80.4 \
  --category misiones --hook "ROBA UN COCHE DE COMISARÍA… Y SALTA DESDE EL TEJADO" --hook-type resultado --first-shot cara \
  --promesa 51.6 --title "$T1" --descripcion "$D1"

T2="DaniRep intenta un salto PERFECTO con el supercoche y vuelca 🚂💀"
D2="Huyendo por las vías con un tren detrás, prepara «un salto en seco, bonito y suave»… y el Infernus acaba patas arriba. «Lucía, que seas tan inútil, hija mía» 🚂💀"
# Parte 2 (26:24–27:14): «nos vamos por la vía del tren» → «viene un tren por atrás» → «un salto bonito y suave…
# es perfecto, mira, mira» → vuelca → «da tiempo, Lucía, empuja… que seas tan inútil» → «surrealista». Sin cortes.
# Larga: hasta «lo de esta mujer es una cosa… me quedo sin palabras» (10 s de Lucía empujando sin poder).
r dani_infernus_p2 01495_01825 --part 2 --parts 3 --start 88.6 --end 138.6 \
  --category misiones --hook "INTENTA UN SALTO PERFECTO… Y EL SUPERCOCHE VUELCA" --hook-type resultado --first-shot cara \
  --promesa 26.0 --title "$T2" --descripcion "$D2"
r dani_infernus_p2 01495_01825 --larga --part 2 --parts 3 --start 88.6 --end 155.7 \
  --category misiones --hook "INTENTA UN SALTO PERFECTO… Y EL SUPERCOCHE VUELCA" --hook-type resultado --first-shot cara \
  --promesa 26.0 --title "$T2" --descripcion "$D2"

T3="DaniRep endereza el supercoche volcado a lo BESTIA 😤🚗"
D3="Con el Infernus boca abajo, coge otro coche y le mete «un zambombazo»… «Como el coche no se dé la vuelta, apago la PlayStation». «Yo soy la bestia, cabrón» 😤🚗"
# Parte 3 (27:36–28:31): «¿cómo no va a tener fuerza para darle la vuelta?» → «le voy a meter un zambombazo y como no se
# dé la vuelta, apago la Play» → lo endereza → «Yo soy la bestia, cabrón. Deben entender quién soy yo… muy bien, mi
# niña». Sin cortes. Larga: + el cobro de Randy («Qué desastre… coche reventado… lamentable espectáculo», 30:09–30:18).
r dani_infernus_p3 01495_01825 --part 3 --parts 3 --start 160.7 --end 216.3 \
  --category misiones --hook "EL SUPERCOCHE ESTÁ VOLCADO… Y LO ENDEREZA A LO BESTIA" --hook-type resultado --first-shot cara \
  --promesa 42.3 --title "$T3" --descripcion "$D3"
r dani_infernus_p3 01495_01825 --larga --part 3 --parts 3 --start 160.7 --end 322.9 --keep 0-55.6 153.0-162.2 \
  --category misiones --hook "EL SUPERCOCHE ESTÁ VOLCADO… Y LO ENDEREZA A LO BESTIA" --hook-type resultado --first-shot cara \
  --promesa 42.3 --title "$T3" --descripcion "$D3"
