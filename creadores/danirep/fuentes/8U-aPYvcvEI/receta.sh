#!/usr/bin/env bash
# Receta de los shorts de "MI PRIMER ATRACO MILLONARIO EN GTA 6" (DaniRep, 44 min, 2 dic, 1 M de vistas):
# https://www.youtube.com/watch?v=8U-aPYvcvEI
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/danirep/fuentes/8U-aPYvcvEI/receta.sh [nombre_opcional]
# sec_INICIO_FIN.mp4 = tramo pedido a yt-dlp; --start/--end/--keep son tiempos del archivo (--keep, relativos a --start).
# Elegidos tras leer la transcripción entera, los 273 comentarios y previas (12 dic). Ningún Short de estos momentos
# en YouTube (ytsearch). Descartados: la valla de «eso es una casa de alguien» (imagen pobre y el vecino insulta) y
# lo de las armas y el tuneo (charla). El comentario de 173 likes es un truco para la ganzúa, no un momento.
# Lo que más suma son las frases de los NPC, en inglés con subtítulo en español: van con subs_add.py.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/danirep/fuentes/8U-aPYvcvEI
U="https://www.youtube.com/watch?v=8U-aPYvcvEI"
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

# 1. El borracho del Lamborghini (6:15–6:38): hay un hombre con resaca dormido al volante. Jason rompe el cristal y lo
#    saca («¡Sal del p*to coche!» / «¡No! ¡El perrito! ¡Lo necesito!»), y Dani, que no lo ha visto, no entiende por qué
#    revienta «el cristal de mi propio coche». Sin cortes ni versión larga. Acaba ahí: la frase siguiente es un insulto.
#    --game: recorte algo a la derecha para que se vea al hombre al volante desde el primer segundo.
r dani_borracho_lambo 00360_00415 --start 15.4 --end 37.95 --game 620,0,911,1080 \
  --category npc --hook "HAY UN BORRACHO EN SU COCHE… Y ÉL NO SE ENTERA" --hook-type curiosidad --first-shot cara \
  --promesa 5.6 --comment-likes 2 \
  --title "DaniRep rompe el cristal de su Lamborghini… y NO VE al borracho 😂🚗" \
  --descripcion "Sale de la tienda y hay un tío con resaca dormido al volante de su Lamborghini. Jason lo saca a rastras y Dani ni se entera: «¿Por qué acabo de reventar el cristal de mi propio coche?» 😂🚗"

# 2. «No creo que explote» (14:40–15:47): dispara a unas latas en plena joyería, explotan y sale volando → salta la
#    alarma → se quita la máscara y pasa delante de la policía «como un ciudadano normal»: «¡Este vehículo, que circule!»
#    v2 (13 dic): el usuario pidió alargarlo. Empieza antes, en «otra cosa es que alguien dispare contra el cristal»
#    (y luego dispara él) y recupera «vienen, vienen, vienen». Normal: fuera 10 s de salir al callejón (43 → 59 s).
#    Larga: sin cortes, desde «no hay problema con los NPC de fuera» (66 → 74 s).
T="DaniRep dispara en plena joyería: «NO CREO QUE EXPLOTE»… y explota 💥💀"
DS="Ve algo raro en la estantería y decide pegarle un tiro. «Voy a dispararle, pero no creo que explote»… Y encima se escapa pasando por delante de la policía 💥💀"
r dani_no_explota 00865_01160 --start 13.0 --end 82.3 --keep 0-35.55 45.3-69.3 \
  --category npc --hook "«NO CREO QUE EXPLOTE»… Y SALE VOLANDO" --hook-type cita --first-shot cara \
  --promesa 15.5 --comment-likes 1 --title "$T" --descripcion "$DS"
r dani_no_explota 00865_01160 --larga --start 9.25 --end 83.2 \
  --category npc --hook "«NO CREO QUE EXPLOTE»… Y SALE VOLANDO" --hook-type cita --first-shot cara \
  --promesa 19.3 --comment-likes 1 --title "$T" --descripcion "$DS"

# 3. La joyería con la policía al lado (15:59–19:06): «no es muy inteligente, pero ¿cuándo he sido yo inteligente?» y un
#    peatón le contesta «¡Más imbécil y no naces!» → policía encima, se equivoca de puerta, «gira para un lado» → huye.
#    Un corte: fuera la entrada con ganzúa, las cámaras y los disparos dentro (2 min).
T="DaniRep atraca una joyería con la POLICÍA en la misma calle 🚨😂"
DS="Acaba de atracar una joyería y decide ir a por la de al lado, con la policía en la misma manzana. «No es muy inteligente por mi parte, pero ¿cuándo he sido yo inteligente?» 🚨😂"
r dani_joyeria_policia 00865_01160 --start 109.15 --end 276.0 --keep 0-5.6 135.9-166.85 \
  --category npc --hook "ATRACA UNA JOYERÍA… CON LA POLICÍA AL LADO" --hook-type resultado --first-shot cara \
  --promesa 22.5 --comment-likes 2 --title "$T" --descripcion "$DS"
r dani_joyeria_policia 00865_01160 --larga --start 93.7 --end 281.42 --keep 0-21.05 146.6-187.72 \
  --category npc --hook "ATRACA UNA JOYERÍA… CON LA POLICÍA AL LADO" --hook-type resultado --first-shot cara \
  --promesa 42.8 --comment-likes 2 --title "$T" --descripcion "$DS"

# 4. El centro comercial (29:50–30:51): vacía la joyería a la vista de todos, nadie hace nada y al salir con la bolsa le
#    dicen «¡Gracias! ¡Nos vemos!». Un corte (29 s buscando más botín). Sin larga: sería relleno.
r dani_gracias_nos_vemos 01770_01910 --start 19.9 --end 80.98 --keep 0-22.2 50.95-61.08 \
  --category npc --hook "ROBA EN UN CENTRO COMERCIAL… Y LE DAN LAS GRACIAS" --hook-type resultado --first-shot cara \
  --promesa 27.9 \
  --title "DaniRep atraca un centro comercial y al salir le dicen «¡GRACIAS!» 💎😂" \
  --descripcion "Vacía la joyería delante de todo el mundo, nadie llama a la policía y encima lo despiden con educación. «Este es el palo más fácil» 💎😂"
