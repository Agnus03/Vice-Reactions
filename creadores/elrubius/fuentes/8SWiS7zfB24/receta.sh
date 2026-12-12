#!/usr/bin/env bash
# Receta de shorts de "Conseguí el Rango "PSICOPATA" en GTA 6" (Rubius): https://www.youtube.com/watch?v=8SWiS7zfB24
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/elrubius/fuentes/8SWiS7zfB24/receta.sh [nombre | nombre_larga]
# sec_INICIO_FIN.mp4 = tramo pedido a yt-dlp; el inicio real se calcula solo (FIN − duración). --start/--end/--keep, tiempos
# del archivo. DOS VERSIONES (9 dic): la normal (≤45 s, hasta 60) va a YouTube; la larga (--larga, 61–75 s) a TikTok,
# Instagram y Facebook. Primero la normal (crea el .json) y luego la larga. Clickbait real: lo insinuado pasa en el clip.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/elrubius/fuentes/8SWiS7zfB24
U="https://www.youtube.com/watch?v=8SWiS7zfB24"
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

# Cam de este vídeo: arriba a la izquierda (--facecam arriba). El editor mete memes y zooms a la cam: el render los detecta.

# 1. El tigre (30:17–31:22). Ayuda a sacar una furgoneta atascada → "¿Qué ha sido eso? ¿Ha sonado algo?" → "¿Pero qué
#    tenéis en el coche?" → abre la puerta de atrás y salta un TIGRE que ataca a uno → huye en la furgoneta → "Pobre gatito…
#    No juego más con este juego… lo desinstalo". OJO: el tramo bajó con el audio cortado (43 s de 74); se rehízo con el audio
#    de la previa (misma pista "ba", mismo inicio exacto: 30:12).
r rubius_tigre 01812_01886 --facecam arriba --start 4.8 --end 65.2 --keep 0-6.4 17.6-60.4 \
  --category npc --hook "ABRE LA FURGONETA DE UNOS DESCONOCIDOS…" --hook-type curiosidad --first-shot cara \
  --scout-score 31.85 --comment-likes 1 --promesa 12.0 \
  --title "Rubius abre la furgoneta de unos desconocidos y sale un TIGRE 🐯💀" \
  --descripcion "Ayuda a sacar una furgoneta atascada, oye un ruido raro y abre la puerta de atrás… y no sale un perrito. «Pobre gatito… lo desinstalo, lo desinstalo» 🐯💀"
r rubius_tigre 01812_01886 --larga --facecam arriba --start 4.8 --end 69.8 \
  --category npc --hook "ABRE LA FURGONETA DE UNOS DESCONOCIDOS…" --hook-type curiosidad --first-shot cara --promesa 23.2

# 2. Rango psicópata (8:53–10:02). Unas turistas le gritan desde un yate "¡Ve a que tu madre te dé teta!" → "¿Quién ha sido
#    la zorra que ha dicho eso?" → Lucía sube y las tira al agua → el juego enseña el perfil psicópata → "acabamos de
#    desbloquear el rango psicópata… disparará antes de preguntar. Prohibido divertirse". Normal: fuera los 11 s de subir al yate.
r rubius_psicopata_yate 00528_00606 --facecam arriba --start 4.5 --end 65.0 --keep 0-3.5 14.5-60.5 \
  --category npc --hook "LE INSULTAN DESDE UN YATE Y SE VUELVE PSICÓPATA" --hook-type resultado --first-shot cara \
  --promesa 44.5 \
  --title "Rubius se venga de unas turistas y desbloquea el rango PSICÓPATA 😈🌊" \
  --descripcion "Unas turistas le gritan desde un yate «¡Ve a que tu madre te dé teta!». Lucía sube a bordo… y el juego le pone la etiqueta. «Lucía se ha vuelto psicópata» 😈"
r rubius_psicopata_yate 00528_00606 --larga --facecam arriba --start 4.5 --end 73.6 \
  --category npc --hook "LE INSULTAN DESDE UN YATE Y SE VUELVE PSICÓPATA" --hook-type resultado --first-shot cara --promesa 55.5

# 3. El influencer del puente (3:03–4:30): el del tráiler. Se cuelga de un cartel "a cinco centímetros de una muerte segura",
#    resbala, pide ayuda… y cuando llega Jason le pide "¡Haz una foto! Y que se vea lo alto que estoy" → se cae.
#    Rubius: "Selección natural… Pero tú eres tonto… Se va a caer". Fuera, 16 s de trayecto en coche.
r rubius_influencer_puente 00178_00274 --facecam arriba --start 32.8 --end 91.6 --keep 0-16.7 32.7-58.8 \
  --category npc --hook "UN INFLUENCER COLGANDO LE PIDE… UNA FOTO" --hook-type curiosidad --first-shot cara \
  --promesa 22.2 \
  --title "Rubius ve a un influencer colgando… y este le pide UNA FOTO 📸💀" \
  --descripcion "El influencer del tráiler se cuelga de un puente «a cinco centímetros de una muerte segura»… y cuando por fin le ayudan, solo pide una foto «y que se vea lo alto que estoy». «Selección natural» 📸💀"
r rubius_influencer_puente 00178_00274 --larga --facecam arriba --start 4.8 --end 91.6 --keep 0-44.7 60.7-86.8 \
  --category npc --hook "UN INFLUENCER COLGANDO LE PIDE… UNA FOTO" --hook-type curiosidad --first-shot cara --promesa 50.2
