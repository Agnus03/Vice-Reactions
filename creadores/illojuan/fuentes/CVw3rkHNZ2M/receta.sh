#!/usr/bin/env bash
# Receta de los shorts de "GTA VI #9 – Los desaparecidos de Port Gellhorn" (IlloJuan, directo de 6 h):
# https://www.youtube.com/watch?v=CVw3rkHNZ2M  (YouTube pedía "no eres un bot": se descarga con
# --cookies-from-browser de Opera GX, con Opera cerrado).
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/illojuan/fuentes/CVw3rkHNZ2M/receta.sh [nombre_opcional]
# sec_INICIO_FIN.mp4 = tramo pedido a yt-dlp; gta_shorts.py calcula el inicio real (FIN − duración) para los
# subtítulos. --start/--end/--keep son tiempos del archivo (--keep, relativos a --start).
# Elegidos tras revisar la transcripción entera, los 357 comentarios y 16 previas a 360p (8 dic 2026).
# Continuidad primero: un tramo; como mucho un --keep para quitar un bloque muerto o una interrupción ajena.
# 9 dic: ganchos de 4,5 s (por defecto) y títulos con MAYÚSCULAS en la frase clave, tras el estudio de virales de GTA VI.
# 9 dic: DOS VERSIONES por short. La normal (≤45 s, hasta 60) va a YouTube; la larga (--larga, 61–75 s) va a TikTok,
# Instagram y Facebook (TikTok solo paga vídeos de más de 1 min). Primero la normal (crea el .json) y luego la larga.
# Uso: receta.sh <nombre> rinde las dos; receta.sh <nombre>_larga, solo la larga.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/illojuan/fuentes/CVw3rkHNZ2M
U="https://www.youtube.com/watch?v=CVw3rkHNZ2M"
ONLY="${1:-}"

r() {  # r <nombre> <INICIO_FIN> [args...]   (con --larga: versión de TikTok, usa <nombre>_larga.ass)
  local name="$1" sec="$2"; shift 2
  [ -n "$ONLY" ] && [ "$ONLY" != "$name" ] && [ "$ONLY" != "${name}_larga" ] && return 0
  local ass="$name"; [[ " $* " == *" --larga "* ]] && ass="${name}_larga"
  [ -n "$ONLY" ] && [ "$ONLY" != "$ass" ] && [ "$ONLY" != "$name" ] && return 0
  local subs=(--subs-vtt "$D/subs.es.vtt" --vtt-offset "${sec%%_*}")
  [ -f "creadores/illojuan/shorts/$ass.ass" ] && subs=(--subs-file "creadores/illojuan/shorts/$ass.ass")
  "$PY" -I -W ignore scripts/gta_shorts.py render "$D/sec_$sec.mp4" --streamer illojuan --queue \
    --source "$U" --name "$name" "${subs[@]}" "$@" 2>&1 | grep -E "^\[(ok|error|aviso)|Traceback|rror:"
}

# 1. Vende el coche con «el cadáver» (5:11:39–5:12:25): en realidad un M7 noqueado que metió en el maletero a las
#    5:06:10 (lo aclara un comentario). "Le he vendido el coche con el cadáver" → "Crimen denunciado" + estrellas →
#    "What? What? ¿Por qué? ¿Qué ha pasado?" → [fuera: casa reconstruida/Grove Street y 10 s de silencio] →
#    "Una p*lla, que ha sido por el cadáver… ¿Esto no se supone que es el país de la libertad, de las oportunidades?"
#    "Crimen denunciado" sale a la derecha, fuera del recorte: se añade como línea del juego con subs_add.py.
r il_cadaver_maletero 18690_18778 --start 9.6 --end 75.6 --keep 0-24.8 51.3-66.0 \
  --category momentos --hook "VENDIÓ EL COCHE CON EL «CADÁVER» DENTRO" --hook-type resultado --first-shot cara \
  --comment-likes 1 --promesa 9.9 \
  --title "IlloJuan vende un coche con ALGUIEN EN EL MALETERO y lo denuncian 🚔💀" \
  --descripcion "Metió a un M7 noqueado en el maletero, vendió el coche tal cual… y saltó «Crimen denunciado». Él, convencido de que llevaba un cadáver: «¿Esto no se supone que es el país de la libertad?» 🚔💀"

# 2. El inventor y los «calzoncillos de seguridad» (5:30:26–5:31:31): Jackson, en calzoncillos, pregunta dónde da más
#    miedo un disparo ("En los huevos", dice él) y pide "¡Dispara al objetivo!". El modo concentración le marca las
#    rodillas en amarillo, le da en la rodilla, cae y los ejecutivos: "¡Psicópata!". → "¿Qué habláis? ¿Le das la
#    pierna?" → [fuera: 18 s de "¿qué c*?" repetidos sobre el menú de pausa y "estoy baneando" al chat] → "he puesto el modo concentración,
#    los huevos no me los ha marcado… pues le doy en los amarillos, ¿no?". Diálogos de NPC añadidos con subs_add.py.
r il_inventor_rodilla 19820_19896 --start 6.5 --end 71.8 --keep 0-36.5 55.1-65.3 \
  --category misiones --hook "TIENE QUE DISPARARLE EN LOS HUEVOS" --hook-type resultado --first-shot cara \
  --comment-likes 0 --scout-score 5.4 --promesa 26.3 \
  --title "IlloJuan debe disparar al inventor en los huevos y FALLA 🎯🩲" \
  --descripcion "El inventor se planta en calzoncillos y pide un disparo en «el peor sitio». El modo concentración le marca las rodillas… y ahí que va. «Pues le doy en los amarillos, ¿no?» 🎯🩲"

# 3. Carrera callejera (1:30:41–1:31:50): "¡Una carrera, venga!" → rebufo → el rival se enfada ("¿Estás mal de la
#    cabeza?") y le embiste → ELIMINADO → [fuera: 10 s de negro y reaparición] → "He perdido 5000… me cago en la sanidad
#    de Estados Unidos". En el coche sonaba la radio ([música] en el VTT): ≤60 s por Content ID.
#    El efectivo pasa de $5,173 a $0 arriba a la derecha (fuera del recorte): se añade como línea del juego.
r il_carrera_hospital 05432_05540 --start 26.15 --end 78.2 --keep 0-29.65 39.45-52.05 \
  --category momentos --hook "LE RETAN A UNA CARRERA… Y LE SALE CARÍSIMA" --hook-type resultado --first-shot cara \
  --comment-likes 0 --promesa 18.4 \
  --title "IlloJuan acepta una carrera callejera y acaba PAGANDO EL HOSPITAL 🏎️💸" \
  --descripcion "Le retan a una carrera, va a rebufo… y el rival se enfada, le embiste y lo manda al hospital. «Me cago en Estados Unidos y en la sanidad de Estados Unidos» 🏎️💸"

# 4. Excavadora (4:47:04–4:48:13), sin cortes: Mía: "Vale, destrózales la casa un poquito" → "Un poquito." → se sube
#    a la excavadora y tira la casa → "Ha dicho un poquito y esto es un poquito, ¿no?" → "¿Creéis que esto es un
#    poquito? Se lo voy a dejar el tejado". Sin radio. Diálogos de Mía añadidos con subs_add.py.
r il_excavadora_poquito 17218_17322 --start 21.9 --end 59.8 \
  --category momentos --hook "LE PIDEN DESTROZAR LA CASA «UN POQUITO»" --hook-type cita --first-shot cara \
  --promesa 6.2 \
  --title "IlloJuan destroza una casa con una excavadora… «UN POQUITO» 🚜💥" \
  --descripcion "Mía le pide destrozar esa casa «un poquito». Lucía se sube a la excavadora y… «¿Creéis que esto es un poquito?» 🚜💥"

# ---------------------------------------------------------------- versiones largas (TikTok, 61–75 s)
# Carrera, larga (1:30:35–1:31:57): entera desde "Mira, mira, mira" y el reto, hasta "acabo de perder 5000 euros, tío".
#    Quita solo los 10 s de negro. Ojo: lleva radio; en TikTok puede salir silenciada (no hay bloqueo como en YouTube).
r il_carrera_hospital 05432_05540 --larga --start 3.1 --end 84.4 --keep 0-52.7 62.5-81.3 \
  --category momentos --hook "LE RETAN A UNA CARRERA… Y LE SALE CARÍSIMA" --hook-type resultado --first-shot cara \
  --comment-likes 0 --promesa 41.4

# Excavadora, larga (4:47:04–4:48:13, sin cortes): desde "destrózales la casa un poquito" hasta "se lo voy a dejar el tejado".
r il_excavadora_poquito 17218_17322 --larga --start 6.4 --end 74.8 \
  --category momentos --hook "LE PIDEN DESTROZAR LA CASA «UN POQUITO»" --hook-type cita --first-shot cara \
  --promesa 21.6

# Cadáver, larga (5:11:04–5:12:46): arco "chulería → pillado". "Reparar nada, pintar nada… vender" → ¿VENDER POR 3 450 $?
#    → "De puta madre, señores, muy bien" → "le he vendido el coche con el cadáver" → Crimen denunciado → "What?" →
#    [fuera, como en la normal: la casa reconstruida y 10 s de silencio] → "…el país de la libertad, de las oportunidades".
r il_cadaver_maletero 18660_18770 --larga --start 3.75 --end 105.6 --keep 0-60.65 87.15-101.85 \
  --category momentos --hook "VENDIÓ EL COCHE CON EL «CADÁVER» DENTRO" --hook-type resultado --first-shot cara \
  --comment-likes 1 --promesa 45.8

# Inventor, larga (5:30:26–5:32:52): como la normal, más los "¿qué c*?" de incredulidad y el cierre sobre la pantalla de
#    carga: "Le he dado en la pierna y ha muerto… de un tiro en la pierna". 2 cortes (el chat y la recarga de la misión).
r il_inventor_rodilla 19820_19976 --larga --start 6.5 --end 152.0 --keep 0-46.9 55.1-65.3 133.7-145.5 \
  --category misiones --hook "TIENE QUE DISPARARLE EN LOS HUEVOS" --hook-type resultado --first-shot cara \
  --comment-likes 0 --scout-score 5.4 --promesa 26.3
