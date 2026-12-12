#!/usr/bin/env bash
# Receta de shorts de "GTA 6: ¡El SECRETO del CANGREJO GIGANTE!" (Vegetta777): https://www.youtube.com/watch?v=Qs09Yv0f6-s
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/vegetta777/fuentes/Qs09Yv0f6-s/receta.sh [nombre | nombre_larga]
# sec_INICIO_FIN.mp4 = tramo pedido a yt-dlp; el inicio real se calcula solo (FIN − duración). --start/--end/--keep, tiempos
# del archivo. DOS VERSIONES (9 dic): la normal (≤45 s, hasta 60) va a YouTube; la larga (--larga, 61–75 s) a TikTok,
# Instagram y Facebook. Primero la normal (crea el .json) y luego la larga. Clickbait real: lo insinuado pasa en el clip.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/vegetta777/fuentes/Qs09Yv0f6-s
U="https://www.youtube.com/watch?v=Qs09Yv0f6-s"
A=vegetta777
ONLY="${1:-}"

r() {  # r <nombre> <INICIO_FIN> [args...]   (con --larga: versión de TikTok, usa <nombre>_larga.ass)
  local name="$1" sec="$2"; shift 2
  local ass="$name"; [[ " $* " == *" --larga "* ]] && ass="${name}_larga"
  [ -n "$ONLY" ] && [ "$ONLY" != "$name" ] && [ "$ONLY" != "$ass" ] && return 0
  local subs=(--subs-vtt "$D/subs.es.vtt" --vtt-offset "${sec%%_*}")
  [ -f "creadores/$A/shorts/$ass.ass" ] && subs=(--subs-file "creadores/$A/shorts/$ass.ass")
  "$PY" -I -W ignore scripts/gta_shorts.py render "$D/sec_$sec.mp4" --streamer $A --queue \
    --source "$U" --name "$name" "${subs[@]}" "$@" 2>&1 | grep -E "^\[(ok|error|aviso)|Traceback|rror:"
}

# Cam: pequeña, abajo a la derecha (calibrada en streamers.json). Vídeo subido el 9 dic: publicar cuanto antes.

# 1. Cangrejo gigante (6:36–7:09): "Vale, que está aquí. Cangrejo gigante" → un cangrejo enorme se le echa encima → "La leche…
#    estamos luchando, estamos luchando… y esto pasa si tomas setitas". Sin versión larga: no da para más de 1 min sin relleno.
#    Abre el modo foto en medio (menús 6:44 y 6:55): se deja, es parte de lo que pasa.
r vegetta_cangrejo_gigante 00390_00434 --start 6.3 --end 39.0 \
  --category momentos --hook "UN CANGREJO GIGANTE LE ATACA EN GTA 6" --hook-type resultado --first-shot cara \
  --scout-score 4.14 --promesa 2.2 \
  --title "Vegetta encuentra un CANGREJO GIGANTE en GTA 6 y le aplasta 🦀😱" \
  --descripcion "Resuelve el misterio de la caseta, entra… y un cangrejo del tamaño de un coche se le echa encima. «Estamos luchando, estamos luchando… y esto pasa si tomas setitas» 🦀"
