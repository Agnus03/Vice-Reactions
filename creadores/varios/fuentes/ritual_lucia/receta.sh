#!/usr/bin/env bash
# «Mismo momento, 3 streamers» nº 1: el ritual de Lucía poseída (formato nuevo, 13 dic 2026).
# Los tres viven la misma cinemática, así que el salto de Lucía va sincronizado (correlación del audio del juego):
#   Lucía aparece en Willyrex 30,10 = IlloJuan 225,80 = Vegetta 46,95 (segundos de cada archivo).
# Fuentes: IlloJuan día 11 (recopilación de Paconi, 46:10), Willyrex (aGl_WD5KARA, 15:15), Vegetta (AhrFimKVjNc, 6:30).
# Uso (Git Bash, desde Videos):  bash creadores/varios/fuentes/ritual_lucia/receta.sh [normal|larga]
set -eu
cd "$(dirname "$0")/../../../.."
PY="${PY:-$(cygpath -u "$LOCALAPPDATA")/Programs/Python/Python312/python.exe}"
D=creadores/varios/fuentes/ritual_lucia
cat > "$D/receta.json" <<'JSON'
{
 "nombre": "vs_ritual_lucia",
 "hook": "3 STREAMERS, EL MISMO SUSTO… ¿QUIÉN AGUANTA MEJOR?",
 "titulo": "Willyrex, IlloJuan y Vegetta viven EL MISMO SUSTO de GTA 6 😱🕯️",
 "descripcion": "Los tres hacen el ritual, los tres oyen a Lucía pidiendo socorro… y uno se cree de los Warren. «Tranquila, Lucía… no puedes conmigo» 😱🕯️",
 "cierre": ["¿QUIÉN AGUANTÓ MEJOR?", "COMENTA 1, 2 O 3"],
 "promesa": 14.1, "promesa_larga": 36.5,
 "orden": ["w", "i", "v"],
 "fuentes": {
  "w": {"video": "creadores/willyrex/fuentes/aGl_WD5KARA/sec_00915_00975.mp4", "inicio": 915,
        "vtt": "creadores/willyrex/fuentes/aGl_WD5KARA/subs.es.vtt", "url": "https://www.youtube.com/watch?v=aGl_WD5KARA",
        "handle": "@Willyrex", "color": "0x16A34A",
        "cam": {"x": 1540, "y": 562, "w": 380, "h": 225}, "panel": {"x": 1612, "y": 520, "w": 186, "h": 330}},
  "i": {"video": "creadores/illojuan/fuentes/zdx7kYockOA/sec_02770_03048.mp4", "inicio": 2770,
        "vtt": "creadores/illojuan/fuentes/zdx7kYockOA/subs.es.vtt", "url": "https://www.youtube.com/watch?v=zdx7kYockOA",
        "handle": "@IlloJuan", "color": "0xDB2777",
        "cam": {"x": 40, "y": 510, "w": 296, "h": 175}, "panel": {"x": 88, "y": 459, "w": 172, "h": 305}},
  "v": {"video": "creadores/vegetta777/fuentes/AhrFimKVjNc/sec_00390_00480.mp4", "inicio": 390,
        "vtt": "creadores/vegetta777/fuentes/AhrFimKVjNc/subs.es.vtt", "url": "https://www.youtube.com/watch?v=AhrFimKVjNc",
        "handle": "@vegetta777", "color": "0x7C3AED",
        "cam": {"x": 1508, "y": 572, "w": 346, "h": 205}, "panel": {"x": 1626, "y": 549, "w": 132, "h": 236}}
 },
 "normal": [
  {"tri": {"w": 6.9, "i": 195.2, "v": 3.6}, "dura": 6.35, "voz": "w", "juego": "i", "mezcla": {"i": 0.45, "v": 0.2}},
  {"solo": "i", "de": 207.75, "a": 210.35},
  {"solo": "v", "de": 35.1, "a": 38.75},
  {"tri": {"w": 28.55, "i": 224.21, "v": 45.4}, "dura": 5.5, "voz": "w", "juego": "v", "mezcla": {"w": 1.0, "i": 0.9, "v": 0.8},
   "gritos": [[1.95, 3.1, "i", "¡AAAH!"], [2.15, 3.4, "v", "¡SU MADRE!"]]},
  {"solo": "i", "de": 245.2, "a": 246.95},
  {"solo": "v", "de": 54.1, "a": 56.3},
  {"solo": "v", "de": 71.35, "a": 75.7},
  {"tri": {"w": 34.5, "i": 246.95, "v": 75.7}, "dura": 2.2, "juego": "v", "mezcla": {"w": 0.0, "i": 0.3, "v": 0.6}, "cierre": true}
 ],
 "larga": [
  {"tri": {"w": 3.9, "i": 196.0, "v": 0.3}, "dura": 9.35, "voz": "w", "juego": "i", "mezcla": {"i": 0.45, "v": 0.2},
   "fix": {"ver": "ver,", "quién": "¿quién?"}},
  {"solo": "v", "de": 9.0, "a": 14.6},
  {"solo": "i", "de": 207.75, "a": 210.35},
  {"solo": "w", "de": 16.3, "a": 20.98, "fix": {"Lucía": "Lucía…", "madre": "madre,", "quién": "¿quién"}},
  {"solo": "v", "de": 29.0, "a": 38.9, "fix": {"Eh": "Eh,", "Es": "es", "como": "como poseída."}},
  {"solo": "i", "de": 216.4, "a": 218.5},
  {"tri": {"w": 28.2, "i": 223.86, "v": 45.05}, "dura": 8.0, "voz": "w", "juego": "v", "mezcla": {"w": 1.0, "i": 0.9, "v": 0.8},
   "gritos": [[2.3, 3.45, "i", "¡AAAH!"], [2.5, 3.75, "v", "¡SU MADRE!"]]},
  {"solo": "w", "de": 36.2, "a": 40.05, "fix": {"Para": ""}},
  {"solo": "i", "de": 243.0, "a": 246.95},
  {"solo": "v", "de": 54.1, "a": 56.3},
  {"solo": "v", "de": 71.35, "a": 75.7},
  {"solo": "v", "de": 81.1, "a": 83.6},
  {"tri": {"w": 34.5, "i": 246.95, "v": 83.6}, "dura": 2.8, "juego": "v", "mezcla": {"w": 0.0, "i": 0.3, "v": 0.6}, "cierre": true}
 ]
}
JSON
for v in ${1:-normal larga}; do
  "$PY" -I -W ignore scripts/comparar.py "$D/receta.json" --queue $([ "$v" = larga ] && echo --larga)
done
