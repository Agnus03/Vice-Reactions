#!/usr/bin/env bash
# Receta de los shorts de "EL ATRACO A JOYERÍA MÁS LIMPIO Y A 60 FPS 🌴 GTA 6 #7" (Auron, 1 h 16 min, 1,5 M de vistas):
# https://www.youtube.com/watch?v=RXUEw5A9JEI
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/auronplay/fuentes/RXUEw5A9JEI/receta.sh [nombre_opcional]
# sec_INICIO_FIN.mp4 = tramo pedido a yt-dlp (segundos); --start/--end/--keep son tiempos del archivo (--keep, relativos a --start).
# Vídeo editado: cam cuadrada con marco a la izquierda, a media altura; el editor la amplía a menudo (--cam-umbral 38).
# Elegidos tras leer la transcripción entera, los 316 comentarios, el heatmap y hojas de fotogramas (15 dic 2026).
# Descartados: el «sticker con sonido» de Juan Guarnizo (39:42, el comentario más votado: no es del juego, es su móvil, y
# el audio es subido de tono), el pico máximo del heatmap (55:32: cinemática de misión sin reacción), las compras de
# Lucía (9:46, 47 likes: casi todo menús) y el gimnasio «sola y aburrida» (sexual). Reserva: el selfie de Lucía con el
# tren parado delante del coche (31:00–31:49, 15 likes): muy visual, pero Auron no habla en 45 s.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/auronplay/fuentes/RXUEw5A9JEI
U="https://www.youtube.com/watch?v=RXUEw5A9JEI"
ONLY="${1:-}"

r() {  # r <nombre> <archivo de la fuente> <vtt> <offset> [args...]   (con --larga usa <nombre>_larga.ass)
  local name="$1" file="$2" vtt="$3" off="$4"; shift 4
  [ -n "$ONLY" ] && [ "$ONLY" != "$name" ] && [ "$ONLY" != "${name}_larga" ] && return 0
  local ass="$name"; [[ " $* " == *" --larga "* ]] && ass="${name}_larga"
  [ -n "$ONLY" ] && [ "$ONLY" != "$ass" ] && [ "$ONLY" != "$name" ] && return 0
  local subs=(--subs-vtt "$D/$vtt" --vtt-offset "$off")
  [ -f "creadores/auronplay/shorts/$ass.ass" ] && subs=(--subs-file "creadores/auronplay/shorts/$ass.ass")
  "$PY" -I -W ignore scripts/gta_shorts.py render "$D/$file" --streamer auronplay --cam-umbral 38 --queue \
    --source "$U" --name "$name" "${subs[@]}" "$@" 2>&1 | grep -E "^\[(ok|error|aviso)|Traceback|rror:"
}

# junta_qr.mkv = 5:50–6:15 + 20:00–21:05 recodificados juntos (el render solo lee un archivo); junta_qr.vtt, los
# subtítulos desplazados igual. Se rehacen con:  bash creadores/auronplay/fuentes/RXUEw5A9JEI/receta.sh junta
if [ "$ONLY" = "junta" ]; then
  ffmpeg -v error -y -hwaccel cuda -i "$D/sec_00350_00385.mp4" -hwaccel cuda -i "$D/sec_01195_01265.mp4" -filter_complex \
    "[0:v]trim=0:25,setpts=PTS-STARTPTS[v0];[0:a]atrim=0:25,asetpts=PTS-STARTPTS[a0];[1:v]trim=5:70,setpts=PTS-STARTPTS[v1];[1:a]atrim=5:70,asetpts=PTS-STARTPTS[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
    -map "[v]" -map "[a]" -c:v h264_nvenc -cq 16 -preset p5 -r 60 -c:a flac "$D/junta_qr.mkv"
  "$PY" -I - "$D" <<'EOF'
import re, sys
d = sys.argv[1]
src = open(f"{d}/subs.es.vtt", encoding="utf-8").read()
ts = lambda s: (lambda h, m, x: int(h) * 3600 + int(m) * 60 + float(x))(*s.split(":"))
fmt = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}"
blocks = src.split("\n\n"); out = [blocks[0]]
for b in blocks[1:]:
    m = re.search(r"(\d+:\d+:\d+\.\d+) --> ", b)
    if not m: continue
    a = ts(m.group(1))
    sh = -350 if 350 <= a < 375 else (-1175 if 1200 <= a < 1265 else None)
    if sh is None: continue
    out.append(re.sub(r"\d+:\d+:\d+\.\d+", lambda x: fmt(max(0, ts(x.group(0)) + sh)), b))
open(f"{d}/junta_qr.vtt", "w", encoding="utf-8").write("\n\n".join(out) + "\n")
EOF
  exit 0
fi

# 1. El QR del FBI (5:52–6:11): en el gimnasio hay un cartel «STOP! DON'T FLUSH — Scan to learn the truth» con un QR.
#    Auron lo escanea con su móvil de verdad («con mi móvil de la vida real») y la web dice «Este sitio web ha sido
#    intervenido» por el FBI y la policía de Vice City (el editor la enseña en pantalla) → «¿El FBI? ¿Qué c*ño es esto?».
#    Sigue con el segundo QR (20:16–21:02): «perteneces al 1 % de los humanos con mayor capacidad de observación… únete a
#    los anticisterna para proteger tu ADN» → «Eh, esto es una secta, ¿no?».
#    El usuario descartó la versión de 19 s (15 dic: «muy corta, métele chicha»). La normal (59 s) lleva los dos QR, con
#    un corte entre ellos y otro de 5 s sin nada mientras Lucía contesta al mensaje. La larga (77 s) los lleva casi enteros.
r auron_qr_fbi junta_qr.mkv junta_qr.vtt 0 --start 2.3 --end 86.9 --keep 0-19.3 39.3-57.9 63.3-84.6 \
  --category momentos --hook "ESCANEA UN QR DE GTA 6… CON SU MÓVIL DE VERDAD" --hook-type curiosidad --first-shot cara \
  --promesa 12.7 \
  --title "AuronPlay escanea un QR de GTA 6 con su MÓVIL REAL… y pasa ESTO 😳📱" \
  --descripcion "En el baño del gimnasio hay un cartel con un QR. Auron lo escanea con su móvil de verdad… y la web dice que la ha intervenido el FBI. Y el segundo QR le invita a una secta: los «anticisterna» 😳📱"
r auron_qr_fbi junta_qr.mkv junta_qr.vtt 0 --larga --start 2.3 --end 86.9 --keep 0-19.3 26.6-84.6 \
  --category momentos --hook "ESCANEA UN QR DE GTA 6… CON SU MÓVIL DE VERDAD" --hook-type curiosidad --first-shot cara \
  --promesa 12.7 \
  --title "AuronPlay escanea un QR de GTA 6 con su MÓVIL REAL… y pasa ESTO 😳📱" \
  --descripcion "En el baño del gimnasio hay un cartel con un QR. Auron lo escanea con su móvil de verdad… y la web dice que la ha intervenido el FBI. Y el segundo QR le invita a una secta: los «anticisterna» 😳📱"

# 2. La huida, en 2 partes (44:20–48:15). El usuario descartó la versión de 57 s (15 dic): acababa de golpe en «y me
#    llama Lucía» y no se veía por qué le perseguían. Cada parte tiene su remate:
#    p1 (44:44–45:40): Jason pega a un guardia de seguridad, ataca a los sanitarios de una ambulancia, mete a un tío en un
#       contenedor («Descanse en paz, amigo»), llega la policía con la pistola eléctrica («Un movimiento y disparo») y
#       «le hago la 13-14, ya verás»: se escapa en patinete. La larga empieza en la pelea con el guardia.
#    p2 (47:16–48:15): le pillan en el parque, se escapa, cruza el agua a nado («este policía lo van a echar: se le ha
#       escapado un tío en un patinete eléctrico»), le mandan un helicóptero y lo pierden → «¿Un helicóptero porque le
#       he pegado a dos personas? Me parece excesivo» (ironía: en la p1 pega a medio barrio). Un corte: quita 3,6 s en
#       los que lee un mensaje del móvil que no tiene que ver. Acaba antes de «y me llama Lucía».
#    Fuera: la pelea con los turistas del parque y la persecución alrededor de la caseta (2 min con poca reacción).
#    --game sin los 34 px de arriba: ahí pasa el rótulo del sorteo del directo de Auron («utiliza !sorteo…»).
r auron_huida_p1 sec_02660_02915.mp4 subs.es.vtt 2660 --part 1 --parts 2 --start 24.1 --end 79.5 --game 504,34,911,1046 \
  --category momentos --hook "SE PONE A PEGAR A TODO EL MUNDO EN GTA 6" --hook-type resultado --first-shot cara \
  --promesa 20.3 \
  --title "AuronPlay se pone a PEGAR a todo el mundo en GTA 6 👊😂" \
  --descripcion "Ataca a los sanitarios de una ambulancia, mete a un tío en un contenedor («Descanse en paz, amigo») y, cuando llega la policía con la pistola eléctrica: «Le hago la 13-14, ya verás» 👊😂"
r auron_huida_p1 sec_02660_02915.mp4 subs.es.vtt 2660 --larga --part 1 --parts 2 --start 0.0 --end 79.5 --game 504,34,911,1046 \
  --category momentos --hook "SE PONE A PEGAR A TODO EL MUNDO EN GTA 6" --hook-type resultado --first-shot cara \
  --promesa 44.4 \
  --title "AuronPlay se pone a PEGAR a todo el mundo en GTA 6 👊😂" \
  --descripcion "Ataca a los sanitarios de una ambulancia, mete a un tío en un contenedor («Descanse en paz, amigo») y, cuando llega la policía con la pistola eléctrica: «Le hago la 13-14, ya verás» 👊😂"
r auron_huida_p2 sec_02660_02915.mp4 subs.es.vtt 2660 --part 2 --parts 2 --start 176.2 --end 235.2 --keep 0-45.1 48.7-59.0 --game 504,34,911,1046 \
  --category momentos --hook "LA POLICÍA LE PERSIGUE… Y LE MANDAN UN HELICÓPTERO" --hook-type resultado --first-shot cara \
  --promesa 33.8 \
  --title "AuronPlay huye de la policía A NADO y le mandan un HELICÓPTERO 🚁😂" \
  --descripcion "Después de pegar a medio barrio, la policía le pilla… y se escapa cruzando el agua a nado. «Este policía lo van a echar: se le ha escapado un tío en un patinete eléctrico». ¿La respuesta? Un helicóptero 🚁😂"
r auron_huida_p2 sec_02660_02915.mp4 subs.es.vtt 2660 --larga --part 2 --parts 2 --start 150.0 --end 235.2 --keep 0-71.3 74.9-85.2 --game 504,34,911,1046 \
  --category momentos --hook "LA POLICÍA LE PERSIGUE… Y LE MANDAN UN HELICÓPTERO" --hook-type resultado --first-shot cara \
  --promesa 60.0 \
  --title "AuronPlay huye de la policía A NADO y le mandan un HELICÓPTERO 🚁😂" \
  --descripcion "Después de pegar a medio barrio, la policía le pilla… y se escapa cruzando el agua a nado. «Este policía lo van a echar: se le ha escapado un tío en un patinete eléctrico». ¿La respuesta? Un helicóptero 🚁😂"
