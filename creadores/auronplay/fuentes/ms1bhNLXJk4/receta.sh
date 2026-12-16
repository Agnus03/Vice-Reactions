#!/usr/bin/env bash
# Receta de los shorts de "ME HAN LIADO 🌴 GTA 6 #10" (Auron, 1 h 10 min, 1 M de vistas):
# https://www.youtube.com/watch?v=ms1bhNLXJk4
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/auronplay/fuentes/ms1bhNLXJk4/receta.sh [nombre_opcional]
# sec_INICIO_FIN.mp4 = tramo pedido a yt-dlp (segundos); --start/--end/--keep son tiempos del archivo (--keep, relativos a --start).
# Vídeo editado (por Fran): cam cuadrada con marco a la izquierda, a media altura; el editor la amplía a menudo.
# --cam-umbral 38: sin él no se detectaban esos planos y arriba salía la cortina en vez de la cara (14 dic).
# Elegidos tras leer la transcripción entera, los 273 comentarios, el heatmap y hojas de fotogramas (14 dic 2026).
# Descartados: el baile de Lucía (34:56, pico del heatmap pero sexual → rojo en TikTok), el corte de pelo de la secta
# (cinemática sin reacción), la cabra (sin remate), Zelda (charla) y el mensaje «¿Qué coño?? Ya me contarás xD» de
# 1:08:59 (19 likes; queda de reserva: 15 s leyendo un mensaje antes del remate).
# DOS VERSIONES: la normal (≤60 s) va a YouTube; la larga (--larga, 61–75 s) a TikTok/Instagram/Facebook.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/auronplay/fuentes/ms1bhNLXJk4
U="https://www.youtube.com/watch?v=ms1bhNLXJk4"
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

# 1. Salta del puente (11:08–11:59): huida con 3 estrellas, el coche destrozado en la autopista, «Nada, de aquí no
#    salimos ya, ¿eh? Jason, sígueme»… Lucía salta por la barandilla → ELIMINADA → «no sabía yo que se moría. Si se
#    parten las piernas» → factura del hospital, «Lo siento, ¿eh?». Pico del heatmap (0,78) y comentarios («la quebrada
#    de piernas de Lucía es cine andorrano»). La larga sigue hasta «si te tiras de ahí, te mueres, como en la vida real».
r auron_puente sec_00435_00810.mp4 subs.es.vtt 435 --start 232.6 --end 285.1 \
  --category momentos --hook "HUYE DE LA POLICÍA… SALTANDO DE UN PUENTE" --hook-type resultado --first-shot cara \
  --promesa 31.9 --comment-likes 10 \
  --title "AuronPlay huye de la policía SALTANDO de un PUENTE en GTA 6 💀🌉" \
  --descripcion "Persecución con 3 estrellas, el coche destrozado en plena autopista y Lucía lo tiene claro: «Jason, sígueme»… y salta. «No sabía yo que se moría» 💀🌉"
r auron_puente sec_00435_00810.mp4 subs.es.vtt 435 --larga --start 232.6 --end 297.2 \
  --category momentos --hook "HUYE DE LA POLICÍA… SALTANDO DE UN PUENTE" --hook-type resultado --first-shot cara \
  --promesa 31.9 --comment-likes 10 \
  --title "AuronPlay huye de la policía SALTANDO de un PUENTE en GTA 6 💀🌉" \
  --descripcion "Persecución con 3 estrellas, el coche destrozado en plena autopista y Lucía lo tiene claro: «Jason, sígueme»… y salta. «No sabía yo que se moría» 💀🌉"

# 2. «Jason, separémonos» (51:04–51:36): pico máximo del heatmap (1,0). Jason se baja del coche, cruza la calle y otro
#    coche se lo lleva por delante a los 8 s → «ELIMINADO. Jason ha muerto» → Auron mira la relación: «Seguimos al rojo
#    vivo, ¿no? … Una discusión de pareja lo tiene cualquiera». OJO: no lo atropella Lucía (el título no lo dice).
#    Sin larga: no hay más historia (antes, 16 s de mapa).
r auron_jason_separemonos sec_03020_03110.mp4 subs.es.vtt 3020 --start 43.6 --end 76.3 \
  --category momentos --hook "SE SEPARA DE JASON… Y NO DURA NI 10 SEGUNDOS" --hook-type curiosidad --first-shot cara \
  --promesa 16.0 \
  --title "AuronPlay deja a Jason solo en GTA 6… y no dura NI 10 SEGUNDOS 💀🚗" \
  --descripcion "«Jason, separémonos». Jason se baja del coche, cruza la calle… y se lo llevan por delante. Auron, tan tranquilo: «Seguimos al rojo vivo, ¿no? Una discusión de pareja lo tiene cualquiera» 💀🚗"

# 3. «Un poquito de seriedad» (1:25) → 11 minutos después atropella a Jason (12:33–13:21). El comentario con minuto más
#    votado (53 likes): «Auron: "Hoy juego serio y profesional". 12:32 Acto seguido: le pasa el coche por encima a Jason».
#    Lucía se va sin él («Eh, ¿me vas a dejar aquí?»), da la vuelta, lo atropella y le pasa por encima («¿Paras ya?») →
#    mira si siguen «al rojo vivo» → «Ya está, ahora juego bien. Pido perdón, ya no vuelvo a hacer el imbécil».
#    junta_serio.mkv = 1:20–1:35 + 12:25–13:30 recodificados juntos (el render solo lee un archivo); junta_serio.vtt, los
#    subtítulos desplazados igual. Se rehacen con:  bash creadores/auronplay/fuentes/ms1bhNLXJk4/receta.sh junta
#    Un solo corte: de «un poquito de seriedad» al coche (el gancho dice «11 MINUTOS DESPUÉS»).
#    --cam-tramo ampliada: en esa frase el editor tiene la cam ampliada; así se ve la cara grande desde el primer fotograma.
if [ "$ONLY" = "junta" ]; then
  ffmpeg -v error -y -hwaccel cuda -i "$D/sec_00075_00100.mp4" -hwaccel cuda -i "$D/sec_00435_00810.mp4" -filter_complex \
    "[0:v]trim=5:20,setpts=PTS-STARTPTS[v0];[0:a]atrim=5:20,asetpts=PTS-STARTPTS[a0];[1:v]trim=310:375,setpts=PTS-STARTPTS[v1];[1:a]atrim=310:375,asetpts=PTS-STARTPTS[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
    -map "[v]" -map "[a]" -c:v h264_nvenc -cq 16 -preset p5 -r 60 -c:a flac "$D/junta_serio.mkv"
  exit 0
fi
r auron_juego_serio junta_serio.mkv junta_serio.vtt 0 --start 6.1 --end 71.8 --keep 0-2.7 16.5-65.7 --cam-tramo ampliada=0-2.7 \
  --category momentos --hook "«UN POQUITO DE SERIEDAD»… 11 MINUTOS DESPUÉS:" --hook-type cita --first-shot cara \
  --promesa 8.9 --comment-likes 53 \
  --title "AuronPlay pide SERIEDAD en GTA 6… y atropella a Jason 😂🚗" \
  --descripcion "Promete jugar en serio y once minutos después le pasa el coche por encima a Jason. «¿Paras ya?» «Ya está, ahora juego bien. Pido perdón, ya no vuelvo a hacer el imbécil» 😂🚗"
