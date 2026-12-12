#!/usr/bin/env bash
# Receta de shorts de "Los SECRETOS MÁS TURBIOS de GTA 6" (Rubius): https://www.youtube.com/watch?v=vQjNyUr0jiI
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/elrubius/fuentes/vQjNyUr0jiI/receta.sh [nombre | nombre_larga]
# sec_INICIO_FIN.mp4 = tramo pedido a yt-dlp; el inicio real se calcula solo (FIN − duración). --start/--end/--keep, tiempos
# del archivo. DOS VERSIONES (9 dic): la normal (≤45 s, hasta 60) va a YouTube; la larga (--larga, 61–75 s) a TikTok,
# Instagram y Facebook. Primero la normal (crea el .json) y luego la larga. Clickbait real: lo insinuado pasa en el clip.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/elrubius/fuentes/vQjNyUr0jiI
U="https://www.youtube.com/watch?v=vQjNyUr0jiI"
A=elrubius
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

# Cam de este vídeo: a la izquierda, a altura media-alta (--facecam alta).

# 1. El bebé alien (33:49–35:20). Lo saca del laboratorio ("Salvar, chiquitín… va a venir el FBI… vamos pequeño") → "a lo
#    mejor le he matado al sacarlo" → baja su madre en un ovni y se lo lleva → "Ah, está vivo… hemos salvado, chicos" →
#    (larga) "Gracias. Os debo una, chicos" con las luces del ovni (la nave deja un mensaje en Morse, comentario de 59 likes).
r rubius_bebe_alien 02024_02124 --facecam alta --start 36.8 --end 74.3 \
  --category misiones --hook "RESCATA A UN BEBÉ ALIEN… Y VIENE SU MADRE" --hook-type resultado --first-shot cara \
  --scout-score 46.58 --comment-likes 59 --promesa 13.2 \
  --title "Rubius rescata a un BEBÉ ALIEN y su madre viene a por él 👽🛸" \
  --descripcion "Lo saca de un laboratorio secreto, lo lleva hasta la torre… y baja su madre a recogerlo. «Ah, está vivo… Gracias, os debo una, chicos» 👽🛸"
r rubius_bebe_alien 02024_02124 --larga --facecam alta --start 4.8 --end 95.8 --keep 0-69.5 86.2-91.0 \
  --category misiones --hook "RESCATA A UN BEBÉ ALIEN… Y VIENE SU MADRE" --hook-type resultado --first-shot cara --promesa 45.2
