#!/usr/bin/env bash
# Receta de los shorts de "GTA 6 | DÍA 1 MODO HISTORIA" (DjMaRiiO): https://www.youtube.com/watch?v=biUVW6Q0f2g
# Momentos elegidos por el usuario: 3:41:35 Pepas, 4:11:00 Mandy, 4:43:50 Anuel, 7:20:19 Lamine Yamal,
# 9:46:40 club, 9:51:40 escena explícita.
# Ejecutar desde la carpeta Videos (Git Bash):  bash creadores/djmariio/fuentes/biUVW6Q0f2g/receta.sh [nombre_opcional]
# Cada sec_NNNNN.mp4 empieza en el segundo NNNNN del directo (es su --vtt-offset).
# La cam de DjMaRiiO cambia de sitio: a la izquierda a media altura (por defecto) o arriba a la izquierda en
# las cinemáticas y en el club (--facecam arriba). Ver "facecams" en streamers.json.
set -u
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
command -v ffmpeg >/dev/null || export PATH="$PATH:$(ls -d "$(cygpath -u "$LOCALAPPDATA")"/Microsoft/WinGet/Packages/Gyan.FFmpeg*/ffmpeg-*/bin | head -1)"
D=creadores/djmariio/fuentes/biUVW6Q0f2g
U="https://www.youtube.com/watch?v=biUVW6Q0f2g"
ONLY="${1:-}"

r() {  # r <nombre> <sección> [args...]
  local name="$1" sec="$2"; shift 2
  [ -n "$ONLY" ] && [ "$ONLY" != "$name" ] && return 0
  local subs=(--subs-vtt "$D/subs.es.vtt" --vtt-offset "$sec")
  [ -f "creadores/djmariio/shorts/$name.ass" ] && subs=(--subs-file "creadores/djmariio/shorts/$name.ass")
  "$PY" -I -W ignore scripts/gta_shorts.py render "$D/sec_$sec.mp4" --streamer djmariio --queue \
    --source "$U" --name "$name" "${subs[@]}" "$@" 2>&1 | grep -E "^\[(ok|error|aviso)|Traceback|rror:"
}
nosubs() {  # igual que r, sin subtítulos (canciones: la letra transcrita sale mal y tiene derechos)
  local name="$1" sec="$2"; shift 2
  [ -n "$ONLY" ] && [ "$ONLY" != "$name" ] && return 0
  "$PY" -I -W ignore scripts/gta_shorts.py render "$D/sec_$sec.mp4" --streamer djmariio --queue \
    --source "$U" --name "$name" "$@" 2>&1 | grep -E "^\[(ok|error|aviso)|Traceback|rror:"
}

# 1. Escena explícita (9:51:40): pausa, duda, avisa a TikTok, la escena (censurada entera) y el remate
#    "menos mal que os he puesto un pantallazo en negro… una tarta de queso". Sin --beep: taparía su reacción.
#    Entre 82,3 y 87,3 s de la sección movió su cam a la izquierda (6,4–11,4 s del short): --cam-tramo.
r dj_escena_tapada 35450 --start 63.8 --end 149.3 --facecam arriba --cam-tramo izquierda=6.4-11.4 \
  --keep 0-2.2 14.3-26.0 45.2-64.7 66.6-85.5 --censor 20.2-36.0 \
  --category censurado --hook "TUVO QUE TAPAR ESTA ESCENA DE GTA 6" --hook-type resultado --first-shot cara \
  --promesa 38.6 --title "DjMaRiiO oye gritos en GTA 6 y tiene que tapar la escena 😳" \
  --descripcion "Pausa el juego por unos «gritos», duda si seguir, avisa a TikTok… y acaba poniendo pantallazo en negro en pleno directo. Según él, solo se estaban comiendo «una tarta de queso» 🍰😂"

# 2. Llega al club (9:46:00–9:46:48): "¿Cómo que el Nine?… no somos unos vulgares… pasaremos sin esperar…
#    este no es el tacón". Se corta antes de entrar (dentro hay estatuas y bailarinas desnudas).
#    Sin foto de La Cobra (lo decidió el usuario). Con foto: --imagen "$D/la_cobra.jpg@18.3-21.6@La Cobra".
r dj_club_sin_cola 35160 --start 6.2 --end 47.6 --facecam arriba \
  --keep 0-7.3 15.5-28.4 33.5-41.4 \
  --category momentos --hook "SE SALTA LA COLA DEL CLUB DE GTA 6" --hook-type resultado --first-shot cara \
  --promesa 12 \
  --title "DjMaRiiO se salta la cola del club más exclusivo de GTA 6 😎" \
  --descripcion "Llega al Nine1Nine, ni se acerca a la cola («no somos unos vulgares cualquiera») y lo bautiza como el club de La Cobra 🐍😎"

# 3. Pepas (3:41:35): se viene arriba con la canción. Riesgo de Content ID por la música.
nosubs dj_pepas 13250 --start 44.5 --end 100.0 \
  --category radio --hook "CUANDO SUENA PEPAS JUGANDO A GTA 6" --hook-type esto-pasa --first-shot cara \
  --promesa 16 --title "DjMaRiiO se viene arriba cuando suena Pepas jugando a GTA 6 🔥"

# 4. Anuel (4:43:50): "no es casualidad, yo lo sé… la próxima es un clásico con Anuel" y suena. Content ID.
#    Empieza en 4:43:47 (lo pidió el usuario) para que se oiga el arranque de la canción.
nosubs dj_anuel 17005 --start 22.0 --end 79.5 \
  --category radio --hook "CUANDO SUENA ANUEL EN GTA 6" --hook-type esto-pasa --first-shot cara \
  --promesa 14 --title "Suena un clásico de Anuel y DjMaRiiO lo da todo en GTA 6 🎶" \
  --descripcion "Va conduciendo por Leonida, arranca un clásico de Anuel y DjMaRiiO deja de jugar para ponerse a cantar 🎶"

# 5. Mandy, el fregadero (4:16:30–4:17:46): "esta parte me la suelo saltar… esta película la he visto…
#    niños, iros, que sé cómo acaba esto… ¿por qué hay 300.000 personas?" y sale Mandy en bikini. Sin censura:
#    no hay desnudo (lo pidió el usuario). Sustituye al Mandy de 4:11 (descartado: no tenía remate).
r dj_mandy_fregadero 15380 --start 10.5 --end 86.0 --series dj_mandy_fregadero --part 1 --parts 2 \
  --keep 0-7.1 20.3-29.0 34.7-46.1 50.8-58.0 60.0-75.5 \
  --category momentos --hook "ESTA PELÍCULA YA LA HE VISTO" --hook-type cita --first-shot cara \
  --promesa 35.9 --title "DjMaRiiO ya sabe cómo acaba la escena del fregadero en GTA 6 😳" \
  --descripcion "Le toca arreglarle el fregadero a Mandy y DjMaRiiO ya intuye el guion: «Niños, iros, que sé cómo acaba esto» 😂"

# Descartados por el usuario: dj_mandy (4:11, sin remate) y dj_lamine (7:20, sin reacción).

# 6. Bad Bunny (3:57:55): la radio ("estás escuchando con la gata y el martillo") pone Mojabi Ghost al
#    atardecer y él: "¡qué temazo han puesto!". Sustituye al de Lamine Yamal. Riesgo de Content ID por la canción.
nosubs dj_bad_bunny 14235 --start 32.0 --end 62.5 \
  --category radio --hook "SUENA BAD BUNNY EN GTA 6" --hook-type esto-pasa --first-shot cara \
  --promesa 8 --title "DjMaRiiO flipa cuando suena Bad Bunny en la radio de GTA 6 🔥" \
  --descripcion "Atardecer en Leonida, la radio pone Mojabi Ghost de Bad Bunny y DjMaRiiO solo puede decir una cosa: «¡Qué temazo han puesto!» 🔥"

# 5b. Mandy, parte 2 (4:19:13–4:21:29; la pidió el usuario: mismo estilo de cortes y final en una frase suya).
#     Mandy se enfada y se va → "se fue Mandy… vuelve, entra" → "300.000 personas, ¿por qué? porque entra por
#     Mandy" → "no soy yo, es el chat" → "sabía que podrías comértela… ah, no, camelarlo". Los tramos elegidos
#     no tienen desnudos (Mandy de espaldas sin ropa, a los 60–66 s de la sección, queda fuera).
#     v2 (pedida por el usuario): la escena entera sin cortes, de "la cámara, perdón" hasta que Mandy se va
#     (57–150 s de la sección), y después sus reacciones con cortes. Dura ~2 min (YouTube admite hasta 3).
#     Mandy sale desnuda a la calle a los 134,5–141,8 s de la sección (77,5–84,8 del short): censurado.
#     El bikini no se censura (lo pidió el usuario). La cam va arriba durante la cinemática (58–112,9 s).
#     v4 "armoniosa" (la v3 con los cortes del usuario se notaba forzada: cortaba "why don't you like me?" a
#     media palabra, entraba con "...prison." suelto y acababa en una pregunta sin respuesta). Ahora:
#     cortes en pausas reales y pregunta → respuesta: "¿puedo saber el por qué?" … "¿por qué? porque entra
#     por Mandy". Tramos de la sección: 59,8–77,8 (fregadero, llaves, "¿por qué no te gusto?"),
#     95,0–105,5 ("tienes que decírmelo… íbamos a casarnos" y se va), 114,7–120,3 ("300.000 personas,
#     ¿puedo saber el por qué?"), 146,4–149,6 ("se fue Mandy, chicos"), 178,2–187,4 ("ya ha pasado 300.000…
#     ¿por qué? porque entra por Mandy"). Sin desnudos (la calle queda fuera); el bikini sin censura.
r dj_mandy_fregadero_p2 15465 --start 59.8 --end 187.4 --series dj_mandy_fregadero --part 2 --parts 2 \
  --cam-tramo arriba=0-28.5 \
  --keep 0-18.0 35.2-45.7 54.9-60.5 86.6-89.8 118.4-127.6 \
  --category momentos --hook "MANDY LE MONTA UNA ESCENA" --hook-type resultado --first-shot cara \
  --promesa 43.7 --title "DjMaRiiO descubre por qué hay 300.000 personas viendo su directo 😂" \
  --descripcion "Jason le arregla el fregadero, Mandy le monta una escena («¡se suponía que íbamos a casarnos!») y se va… y DjMaRiiO resuelve el misterio de las 300.000 personas: «Porque entra por Mandy» 😂"
