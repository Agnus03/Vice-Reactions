#!/usr/bin/env bash
# Receta de los shorts de "LUCÍA TIENE NUEVO NOVIO - GTA 6 Modo Historia #24" (DaniRep, 47 min, editado):
# https://www.youtube.com/watch?v=PccLOivo3eo  (bajado con --cookies-from-browser de Opera GX, con permiso, 11 dic).
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/danirep/fuentes/PccLOivo3eo/receta.sh [nombre_opcional]
# sec_02175_02335.mp4 = 36:15–38:55 (inicio real 2175). --start/--end/--keep son tiempos del archivo.
# Revisado entero (transcripción, 90 comentarios, previas). Casi todo son cinemáticas con poca reacción. Descartados:
#  - «LO DIJO: GRAND THEFT AUTO» (3:48, el comentario más votado, 25 likes): Raúl lee el historial de Lucía y dice
#    "grand theft auto"; DaniRep no reacciona → sin reacción no hay clip (checklist de enganche). Tramo bajado por si acaso
#    (sec_00200_00260).
#  - El gimnasio con Nate («mi nuevo novio»): planos de cuerpo en press de banca → rojo para TikTok y poca historia.
# Los comentarios discuten si Jason tiene aura (24, 10 likes…) → el clip del aeropuerto toca ese debate.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/danirep/fuentes/PccLOivo3eo
U="https://www.youtube.com/watch?v=PccLOivo3eo"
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

T="DaniRep ve cómo humillan a Jason en el aeropuerto: «le falta AURA» 😭✈️"
DS="Jason se infiltra cargando maletas y su jefe le pregunta si tiene «alguna enfermedad previa»… y luego le explica que el músculo más importante es el cerebro. «Le falta aurilla a Jason, hermano» 😭✈️"
# Aeropuerto (37:39–38:27): Jason tira maletas → JEFE: «Así no. ¿Tienes… alguna enfermedad previa que deba conocer?» →
# Dani: «no te pueden decir eso, Jason… le falta aurilla» → JEFE: «¿Sabes cuál es el músculo más importante? El
# cerebro, Ojitos Azules» → «lo está llamando tonto». Sin cortes. Las voces del juego (inglés) van con subs_add.py.
# Larga: + la cinemática («¿Has visto que casi me tumbas?… voy a poner una queja… se va a cagar vivo»).
r dani_jason_aeropuerto 02175_02335 --start 84.0 --end 131.9 \
  --category npc --hook "JASON CARGA MALETAS… Y SU JEFE LE HUMILLA" --hook-type resultado --first-shot cara \
  --promesa 8.0 --title "$T" --descripcion "$DS"
r dani_jason_aeropuerto 02175_02335 --larga --start 84.0 --end 152.5 \
  --category npc --hook "JASON CARGA MALETAS… Y SU JEFE LE HUMILLA" --hook-type resultado --first-shot cara \
  --promesa 8.0 --title "$T" --descripcion "$DS"
