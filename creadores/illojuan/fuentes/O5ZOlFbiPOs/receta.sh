#!/usr/bin/env bash
# Receta de los shorts de "EL MEJOR EASTER EGG DE LA HISTORIA 🌴 - Grand Theft Auto VI #11" (IlloJuan, 7 h 42, 680 mil):
# https://www.youtube.com/watch?v=O5ZOlFbiPOs
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/illojuan/fuentes/O5ZOlFbiPOs/receta.sh [nombre_opcional]
# sec_INICIO_FIN.mp4 = tramo pedido a yt-dlp (segundos); --start/--end/--keep son tiempos del archivo (--keep, relativos a --start).
# OJO: es el mismo directo que la recopilación «Día 11» de Paconi (zdx7kYockOA), de la que ya salieron el portal a Vice City
# (el easter egg del título), el leviatán, el ritual y el helicóptero en la carretera. De aquí solo lo que Paconi no recogió.
# Elegidos con el scout (3.000 comentarios, sin heatmap), los comentarios con minuto y hojas de fotogramas (17 dic 2026).
# Descartados: «Ariana Grande es cine» (1:11, ya lo subieron otros: 21 mil), la queja de 12:00 («injugable, pajeable»:
# poco que ver y palabra sexual), las broncas con el chat (2:48, 3:12), la historia del vestuario (4:19, sexual).
# Reserva: «9 de 12 / Bostero, moriste en Madrid» (2:03:04–2:04:15): el chat argentino le troléa con la final River-Boca
# de Madrid mientras va por la torre 9 de 12; muy de LATAM y daría comentarios, pero es chat, no juego, y la imagen es un
# helicóptero volando y menús.
# --game sin los 58 px de arriba: ahí va la pista del easter egg que IlloJuan escribe en su overlay.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/illojuan/fuentes/O5ZOlFbiPOs
U="https://www.youtube.com/watch?v=O5ZOlFbiPOs"
ONLY="${1:-}"

r() {  # r <nombre> <archivo de la fuente> <vtt> <offset> [args...]   (con --larga usa <nombre>_larga.ass)
  local name="$1" file="$2" vtt="$3" off="$4"; shift 4
  [ -n "$ONLY" ] && [ "$ONLY" != "$name" ] && [ "$ONLY" != "${name}_larga" ] && return 0
  local ass="$name"; [[ " $* " == *" --larga "* ]] && ass="${name}_larga"
  [ -n "$ONLY" ] && [ "$ONLY" != "$ass" ] && [ "$ONLY" != "$name" ] && return 0
  local subs=(--subs-vtt "$D/$vtt" --vtt-offset "$off")
  [ -f "creadores/illojuan/shorts/$ass.ass" ] && subs=(--subs-file "creadores/illojuan/shorts/$ass.ass")
  "$PY" -I -W ignore scripts/gta_shorts.py render "$D/$file" --streamer illojuan --game 504,58,911,1022 --queue \
    --source "$U" --name "$name" "${subs[@]}" "$@" 2>&1 | grep -E "^\[(ok|error|aviso)|Traceback|rror:"
}

# «El easter egg maldito», 2 partes (cada una con su muerte):
# p1 (1:18:14–1:19:24): lleva horas con el easter egg; busca dónde aparcar el helicóptero («vías del tren es jugársela;
#    este caminito de tierra parece que no va a tener tráfico»), se baja antes de que pare, el helicóptero vuelca, le da
#    en el suelo y otra vez al levantarse → ELIMINADO → «¡Estaba en el suelo, tío! El collejón que me he llevado» → «que no
#    te rindas, hermano… os lo juro por mi padre que sale hoy». Comentarios: 57 likes («lo del cabezón») y la lista de 74.
#    Un corte: los 15 s de pantalla de muerte y vuelta a aparecer.
# p2 (2:31:22–2:33:06): una hora después, otro helicóptero: «si el helicóptero sale blanco, algo va a pasar»… le sale
#    gris, lo da por blanco («¿es blanco, va a salir?») y, dando las gracias por una donación, se lleva los cables por
#    delante → ELIMINADO → manos a la cara, sin palabras. junta_cables.mkv = 2:31:05–2:33:15 (dos tramos unidos con
#    `clip.py juntar`). Se empieza después de su broma de «si es negro no me va a salir… racistada» (riesgo en TikTok).
r il_easter_maldito_p1 sec_04670_04785.mp4 subs.es.vtt 4670 --part 1 --parts 2 --start 24.6 --end 93.9 --keep 0-34.2 48.8-69.3 \
  --category fallo --hook "APARCA EL HELICÓPTERO… Y LE CAE ENCIMA" --hook-type resultado --first-shot cara \
  --promesa 20.4 --comment-likes 57 \
  --title "IlloJuan aparca el helicóptero en GTA 6… y le cae ENCIMA 🚁💀" \
  --descripcion "Lleva horas con el easter egg y busca dónde aparcar: «este caminito de tierra parece que no va a tener tráfico». Se baja antes de tiempo y el helicóptero le pasa por encima dos veces. «¡Estaba en el suelo, tío!» 🚁💀"
r il_easter_maldito_p1 sec_04670_04785.mp4 subs.es.vtt 4670 --larga --part 1 --parts 2 --start 18.6 --end 99.1 --keep 0-40.2 54.8-80.5 \
  --category fallo --hook "APARCA EL HELICÓPTERO… Y LE CAE ENCIMA" --hook-type resultado --first-shot cara \
  --promesa 26.4 --comment-likes 57 \
  --title "IlloJuan aparca el helicóptero en GTA 6… y le cae ENCIMA 🚁💀" \
  --descripcion "Lleva horas con el easter egg y busca dónde aparcar: «este caminito de tierra parece que no va a tener tráfico». Se baja antes de tiempo y el helicóptero le pasa por encima dos veces. «¡Estaba en el suelo, tío!» 🚁💀"
r il_easter_maldito_p2 junta_cables.mkv junta_cables.vtt 0 --part 2 --parts 2 --start 16.6 --end 121.0 --keep 0-28.7 74.2-104.4 \
  --category fallo --hook "«SI EL HELICÓPTERO SALE BLANCO, ALGO VA A PASAR»" --hook-type cita --first-shot cara \
  --promesa 40.0 \
  --title "IlloJuan pide un helicóptero «de la suerte» en GTA 6… y se ESTRELLA 🚁💀" \
  --descripcion "Una hora después, otra vez a por el easter egg. «Si el helicóptero sale blanco, algo va a pasar»… le sale gris. Lo da por blanco y, mientras da las gracias por una donación, se lleva los cables por delante 🚁💀"
r il_easter_maldito_p2 junta_cables.mkv junta_cables.vtt 0 --larga --part 2 --parts 2 --start 16.6 --end 129.5 --keep 0-28.7 74.2-112.9 \
  --category fallo --hook "«SI EL HELICÓPTERO SALE BLANCO, ALGO VA A PASAR»" --hook-type cita --first-shot cara \
  --promesa 40.0 \
  --title "IlloJuan pide un helicóptero «de la suerte» en GTA 6… y se ESTRELLA 🚁💀" \
  --descripcion "Una hora después, otra vez a por el easter egg. «Si el helicóptero sale blanco, algo va a pasar»… le sale gris. Lo da por blanco y, mientras da las gracias por una donación, se lleva los cables por delante 🚁💀"
