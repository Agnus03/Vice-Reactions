#!/usr/bin/env bash
# Receta de los shorts de "EL ABDUZCAN HA VUELTO: He adoptado a un alien 👽 GTA 6 #9" (Auron, 1 h 07 min, 1,2 M de vistas):
# https://www.youtube.com/watch?v=7KgY2224hzY
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/auronplay/fuentes/7KgY2224hzY/receta.sh [nombre_opcional]
# sec_INICIO_FIN.mp4 = tramo pedido a yt-dlp (segundos); --start/--end/--keep son tiempos del archivo (--keep, relativos a --start).
# Vídeo editado: cam cuadrada con marco rosa a la izquierda, a media altura; el editor la amplía a menudo.
# --cam-umbral 38: detecta esos planos ampliados y los muestra completos (14 dic).
# --cam-escala 0.65: la cam mide ~300 px en origen y estirada se veía «muy pixelada» (usuario, 14 dic); así ocupa el 65 %
# de la franja, limpia y enfocada, sobre su copia desenfocada. Solo en este short: los 3 del #10 se aprobaron con la cam entera.
# Elegidos tras leer la transcripción entera, los 318 comentarios, el heatmap y hojas de fotogramas (14 dic 2026).
# Descartados: las joyerías de 39:42 y 44:24 (pico del heatmap, pero el editor lo trocea con menús y cargas y no se
# entiende qué pasa), los tacos de Lucía (repetitivo; el remate es un NPC), el piropo y el «¿qué miras, calvo?» (flojo).
# Reserva: el selfie con el alien («con Juan Guarnizo», 23:02–23:22).
# DOS VERSIONES: la normal (≤60 s) va a YouTube; la larga (--larga, 61–75 s) a TikTok/Instagram/Facebook.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/auronplay/fuentes/7KgY2224hzY
U="https://www.youtube.com/watch?v=7KgY2224hzY"
ONLY="${1:-}"

r() {  # r <nombre> <INICIO_FIN> [args...]   (con --larga: versión de TikTok, usa <nombre>_larga.ass)
  local name="$1" sec="$2"; shift 2
  [ -n "$ONLY" ] && [ "$ONLY" != "$name" ] && [ "$ONLY" != "${name}_larga" ] && return 0
  local ass="$name"; [[ " $* " == *" --larga "* ]] && ass="${name}_larga"
  [ -n "$ONLY" ] && [ "$ONLY" != "$ass" ] && [ "$ONLY" != "$name" ] && return 0
  local subs=(--subs-vtt "$D/subs.es.vtt" --vtt-offset "$((10#${sec%%_*}))")
  [ -f "creadores/auronplay/shorts/$ass.ass" ] && subs=(--subs-file "creadores/auronplay/shorts/$ass.ass")
  "$PY" -I -W ignore scripts/gta_shorts.py render "$D/sec_$sec.mp4" --streamer auronplay --cam-umbral 38 --queue \
    --source "$U" --name "$name" "${subs[@]}" "$@" 2>&1 | grep -E "^\[(ok|error|aviso)|Traceback|rror:"
}

# 1. La abducción (24:48–25:48): el título del vídeo. Tras el búnker del easter egg, Lucía saca al alien en brazos, baja
#    una luz del cielo y el alien sube flotando → destello → llega la policía («¡No tiene permiso para estar aquí!»),
#    «¡Nos fuimos! ¡Ayuda!» → la nave vuelve y quema los coches → «¡Gracias!» → Jason: «¿Acabamos… de salvar a un
#    alienígena?» / «Sí. Creo que sí.» Las frases de los personajes van con subs_add.py.
#    Un corte: en el destello Auron suelta un insulto sexual a otro streamer (rojo en TikTok; 24:59–25:04, pantalla en
#    negro). Silenciarlo tapaba también la voz de Jason, así que se quita ese trozo (del destello al «tenemos compañía»).
r auron_alien_abduccion 01340_01560 --start 144.8 --end 208.2 --keep 0-15.8 19.8-63.4 --cam-escala 0.65 \
  --category momentos --hook "LIBERA A UN ALIEN EN GTA 6… Y LLEGA SU NAVE" --hook-type curiosidad --first-shot cara \
  --promesa 31.7 --comment-likes 10 \
  --title "AuronPlay libera a un ALIEN en GTA 6… y llega su NAVE 👽🛸" \
  --descripcion "Saca al alien del búnker secreto y, en cuanto sale, una luz se lo lleva… y su nave vuelve para quemar los coches de la policía. Jason: «¿Acabamos de salvar a un alienígena?» 👽🛸"
r auron_alien_abduccion 01340_01560 --larga --start 133.0 --end 208.2 --keep 0-27.6 31.6-75.2 --cam-escala 0.65 \
  --category momentos --hook "LIBERA A UN ALIEN EN GTA 6… Y LLEGA SU NAVE" --hook-type curiosidad --first-shot cara \
  --promesa 43.5 --comment-likes 10 \
  --title "AuronPlay libera a un ALIEN en GTA 6… y llega su NAVE 👽🛸" \
  --descripcion "Saca al alien del búnker secreto y, en cuanto sale, una luz se lo lleva… y su nave vuelve para quemar los coches de la policía. Jason: «¿Acabamos de salvar a un alienígena?» 👽🛸"
