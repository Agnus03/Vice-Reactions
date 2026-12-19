#!/usr/bin/env bash
# Receta de los shorts de "HISTORIA DEL ENTRETENIMIENTO - Grand Theft Auto VI #1" (IlloJuan):
# https://www.youtube.com/watch?v=Iv5554I-7eg  (vídeo +18: se descarga con --cookies-from-browser de Opera GX,
# con Opera cerrado).
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/illojuan/fuentes/Iv5554I-7eg/receta.sh [nombre_opcional]
# sec_INICIO_FIN.webm = tramo pedido a yt-dlp. Ojo: empieza en el fotograma clave anterior (aquí 7 y 10 s antes);
# gta_shorts.py calcula el inicio real (FIN − duración) para los subtítulos. --start/--end son tiempos del archivo.
# Cam de IlloJuan: cuadrada a la izquierda; a media altura en el juego (por defecto) y más arriba en los menús
# de PS5 (--facecam menu). Ver "facecams" en streamers.json.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/illojuan/fuentes/Iv5554I-7eg
U="https://www.youtube.com/watch?v=Iv5554I-7eg"
ONLY="${1:-}"

r() {  # r <nombre> <INICIO_FIN> [args...]
  local name="$1" sec="$2"; shift 2
  [ -n "$ONLY" ] && [ "$ONLY" != "$name" ] && return 0
  local subs=(--subs-vtt "$D/subs.es.vtt" --vtt-offset "${sec%%_*}")
  [ -f "creadores/illojuan/shorts/$name.ass" ] && subs=(--subs-file "creadores/illojuan/shorts/$name.ass")
  "$PY" -I -W ignore scripts/gta_shorts.py render "$D/sec_$sec.webm" --streamer illojuan --queue \
    --source "$U" --name "$name" "${subs[@]}" "$@" 2>&1 | grep -E "^\[(ok|error|aviso)|Traceback|rror:"
}

# Sin cortes (el usuario descartó la versión con 7–8 tramos: "no hay continuidad"). Un único tramo que empieza
# y acaba en una pausa real del audio, como gta6-clipper: la historia entera, tal cual pasó.

# 1. Borra el juego: "Ha ocurrido. Grand Theft Auto 6" → "más nervioso que en la velada" → "¿por qué pone continuar? voy a cerrar"
#    → menú de PS5 → Eliminar → "acabo de borrar el juego… histórico lo mío… lo he hecho por memoria muscular.
#    Qué puta locura." Menú de PS5: pantalla entera bajo la cam (--game-fit) para que se lea "Eliminar".
r il_borra_gta6 00087_00172 --start 13.7 --end 65.95 --facecam menu --game 0,0,1920,1080 --game-fit \
  --category momentos --hook "BORRA GTA 6 NADA MÁS EMPEZAR" --hook-type resultado --first-shot cara \
  --scout-score 101.2 --comment-likes 317 \
  --promesa 29.0 --title "IlloJuan borra GTA 6 sin querer nada más empezar a jugar 💀" \
  --descripcion "Esperó 13 años y estaba «más nervioso que en la velada»… pero en vez de cerrar el juego le dio a Eliminar. «Lo he hecho por memoria muscular» 💀"

# 2. Billar y radio: "sin mirar… ¿habéis visto?"; la radio suena "no le pegue a la negra" (Joe Arroyo); "está diciendo la canción…",
#    "no le pego a la negra, tranquilo"… "ahora le tengo que pegar a la negra. Gano" → el tiro → VICTORIA.
#    59 s: con música con derechos no puede pasar de 60 s (Content ID bloquearía el Short en YouTube).
r il_billar_radio 12870_12985 --start 66.2 --end 125.0 \
  --category radio --hook "FÍJATE EN LA CANCIÓN" --hook-type llamada --first-shot accion \
  --scout-score 89.2 --comment-likes 95 \
  --promesa 17.8 --title "La radio de GTA 6 le canta a IlloJuan «no le pegue a la negra»… jugando al billar 🎱" \
  --descripcion "La radio de GTA 6 suelta «no le pegue a la negra» justo mientras juega al billar. Él, obediente: «No le pego a la negra, tranquilo»… hasta que toca meterla para ganar 🎱😂"

# 3. La radio latina (recopilación, 17 dic 2026): el usuario pidió más clips de este vídeo. Repasado con el scout nuevo:
#    casi todo es admirar el juego, sin remate. Descartados: los «detalles» (la gaviota, Jason tapándose el sol, el perro
#    con correa: en el móvil no se ven, y lo del sol lo explica con el juego en pausa), «un culo» en casa de Mandy (sexual),
#    el tabaco «te concentra» (promociona fumar) y el coche que no se abolla (comentario de 1.600 likes, pero sin remate).
#    junta_radio.mkv = 6 trozos con la canción sonando y su reacción (clip.py juntar): «el p*to Bad Bunny» (1:47:05),
#    Gloria Estefan (1:49:26), Óscar d'León «temazo» (1:50:07), «Karol G en el GTA 6, era esperable» (2:01:22),
#    «la selección musical, vamos a flipar» (2:23:41) y, de remate, Feid: «me van a poner este tema del Fercho… no me
#    quiero bajar del coche» (2:08:10). Canciones según la lista de un comentario (120 likes). Muy de LATAM; en YouTube
#    puede llevar reclamaciones de derechos (≤60 s: se queda, con los anuncios para los sellos).
#    Las etiquetas «RADIO: artista · canción» van en el .ass con subs_add.py; las letras de las canciones se quitan.
if [ -z "$ONLY" ] || [ "$ONLY" = "il_radio_latina" ]; then
  subs=(--subs-vtt "$D/junta_radio.vtt" --vtt-offset 0)
  [ -f creadores/illojuan/shorts/il_radio_latina.ass ] && subs=(--subs-file creadores/illojuan/shorts/il_radio_latina.ass)
  "$PY" -I -W ignore scripts/gta_shorts.py render "$D/junta_radio.mkv" --streamer illojuan --game 504,58,911,1022 --queue \
    --source "$U" --name il_radio_latina "${subs[@]}" --start 0 --end 42.5 \
    --category recopilacion --hook "ILLOJUAN DESCUBRE LA RADIO LATINA DE GTA 6" --hook-type resultado --first-shot cara \
    --promesa 8.7 --comment-likes 120 \
    --title "IlloJuan descubre las canciones LATINAS de la radio de GTA 6 🎶🔥" \
    --descripcion "Bad Bunny, Gloria Estefan, Óscar d'León, Karol G y Feid en la radio de GTA 6. «Me van a poner este tema del Fercho… no me quiero bajar del coche» 🎶🔥 ¿Qué canción latina falta?" \
    2>&1 | grep -E "^\[(ok|error|aviso)|Traceback|rror:"
fi
