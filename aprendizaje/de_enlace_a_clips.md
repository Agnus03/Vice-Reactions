# De un enlace a clips buenos: guía paso a paso (17 dic 2026)

Qué hacer cuando el usuario manda uno o varios enlaces («píllate este vídeo»), o pide «lo último de X». Junta el flujo de `SKILLS_GTA6_SHORTS.md` §3, las skills `enganche` y `gta-shorts`, y lo aprendido con Rubius, IlloJuan, DaniRep, DjMaRiiO, Vegetta y Auron (6–17 dic). Herramientas: `scripts/scout.py` (momentos), `scripts/clip.py` (texto, hojas, Whisper, unir tramos, cam, novedades), `scripts/gta_shorts.py` (render) y `scripts/publish.py` (cola).

## 0. Qué tipo de enlace es

| Enlace | Cómo se reconoce | Qué cambia |
|---|---|---|
| **Vídeo editado** del streamer (Auron, DaniRep, Rubius, Vegetta) | 20 min – 1 h 20, con cortes del editor, avance de 45 s al principio | El scout acierta poco con lo visual: mirar **todos** los picos del heatmap sin candidato. El editor amplía la cam: `clip.py cam`. |
| **Directo resubido** (IlloJuan, 4–8 h) | Título «… #11», sin edición | Leer `transcripcion.txt` entera y los comentarios con minuto (crecen con los días: `--refrescar`). Sin chat de YouTube. |
| **Directo de YouTube** (DjMaRiiO, Vegetta) | `live_status: was_live` | El scout lee el chat (≈1,5 min por hora): la sección «Picos del chat que no están arriba» da clips que nadie ha subido. |
| **Recopilación de terceros** (Paconi Ediciones) | El canal no es del streamer. **«Día N» de Paconi = «Grand Theft Auto VI #N» de IlloJuan** (el mismo directo): mirar qué se cortó ya del otro antes de empezar | `--streamer illojuan` en el scout; cam en otro sitio (`--facecam paconi`, `--cam-umbral 30`). Crédito al streamer, «Vídeo completo» a la recopilación. |
| **Varios enlaces del mismo momento** | Mismo easter egg o misión en 2–3 streamers | Formato «mismo momento, 3 streamers» (`scripts/comparar.py`, manual §3). |
| **«Lo último de X»** o ningún enlace | — | `python scripts/clip.py novedades [--streamer X]` y elegir el vídeo más nuevo sin ✓. |
| **Autor nuevo** | El scout lo manda a `_otros` | Darlo de alta en `streamers.json` (`canales`, `handle`, `youtube`) y calibrar la cam con el primer tramo (§3). |

## 1. Explorar (sin descargar el vídeo)

```bash
python scripts/scout.py "<URL>"            # o --pendientes para todo lo de ENLACES.md
```
Si YouTube pide «no eres un bot»: **pedir permiso al usuario** y que cierre Opera GX del todo; repetir con `--cookies-from-browser "opera:C:/Users/andre/AppData/Roaming/Opera Software/Opera GX Stable"`. El comando de descarga de `momentos.md` ya lleva las cookies.

`creadores/<autor>/fuentes/<id>/momentos.md` trae, por orden:
1. **Candidatos** (hasta 8): arco, tipo `suelta`/`larga`, promesa, señales y aviso de TikTok.
2. **Comentarios más votados**, con y sin minuto: lo que recuerda la gente («qué tremendo troleo el de Juan», 151 likes, no citaba el minuto).
3. **Picos del chat** (directos de YouTube) y **picos del heatmap sin candidato**: mirar siempre.
4. **Opiniones sobre el juego**: ventanas en las que el streamer habla de Rockstar, GTA 5, FPS, GOTY…
5. Comandos de descarga: uno para los candidatos y otro para revisar picos y opiniones.

Además, `transcripcion.txt` en bloques de 10 s. **Se lee entera** (≈10 min por hora de vídeo): el scout solo acertó 2 de 4 en el directo de IlloJuan y ninguno de los dos mejores de Auron #10.

Para buscar algo concreto en la transcripción: `python scripts/clip.py texto <carpeta> --buscar rockstar fps goty`.

## 2. Elegir (antes de descargar)

Para cada momento, las 4 cosas de `enganche`: planteamiento en 1–2 s, escalada, **remate visible** y reacción. Si falta una, fuera. No se rellenan cupos: de un vídeo de 1 h suelen salir 2–4.

**Tipos de clip** (qué rinde de cada uno en `estudio_streamers.md`):

| Tipo | Señal en `momentos.md` | Duración | Ojo |
|---|---|---|---|
| Historia | candidato con comentario votado + remate | 35–60 s (larga 61–90) | Que se entienda el porqué y que la última frase cierre |
| Opinión sobre GTA 6 | sección «Opiniones» | 20–45 s | Frase textual entre comillas; nada de inventar |
| Fallo con remate inmediato | risas/tacos + pico de volumen o de heatmap | 10–25 s | El golpe se ve en los 5 s anteriores a la risa |
| Detalle / easter egg | pico del heatmap sin voz | 30–60 s | Lo visual manda; añadir lo que dicen los NPC |
| Recopilación por tema | varios vídeos | 30–60 s | Numerarla («parte 1») y que cada trozo tenga remate |

**Descartar sin dudar:**
- lo que pasa fuera del juego: móvil real, stickers, charlas;
- cinemáticas sin reacción del streamer;
- sexo o cuerpo como tema (rojo en TikTok);
- un momento que ya han subido 3 o más canales: comprobarlo en la búsqueda de YouTube con el filtro Shorts.

## 3. Descargar y comprobar los tramos

- El comando de `momentos.md` baja `sec_INICIO_FIN.mp4`, con los tiempos **en segundos** del vídeo (`sec_02660_02915` = 44:20–48:35). Bajar todo en una tanda: después de 4–5 descargas YouTube suele pedir cookies.
- **Comprobar cada tramo:** `ffprobe -show_entries stream=codec_type,duration` (audio entero) y que la duración coincida con lo pedido. Con AV1 o VP9 a veces empieza antes: `gta_shorts.py` lo corrige solo con el nombre.
- **Primer tramo de un autor nuevo:** `gta_shorts.py calibrate … --at 10`. Cam en la franja de arriba con proporción ≈1,69, sin el marco del overlay.
- **Cam ampliada o quitada por el editor:** `python scripts/clip.py cam SEC.mp4 --streamer X` sugiere `--cam-umbral` y lista los planos que saldrán completos. Comprobarlos con la hoja.
- **Ver el tramo:** `python scripts/clip.py hoja SEC.mp4 --desde 170 --hasta 240` (1 fotograma/s, con el segundo del archivo y el minuto del vídeo). `--subs` recorta la franja de subtítulos del juego para leer a los NPC.

## 4. Cortar

- **Tiempos exactos:** `python scripts/clip.py texto <carpeta> --desde 47:00 --hasta 48:20 --palabras` → segundo del vídeo de cada palabra. En el archivo, segundo = minuto del vídeo − inicio del tramo. Margen: −0,25 s antes de la primera palabra y +0,3 s después de la última.
- **El remate a 4 fps** (`clip.py hoja … --paso 0.25`) antes de escribir el título.
- **Continuidad:** un tramo seguido; como mucho un corte en un bloque muerto (>5 s) o en una interrupción ajena. Dos cortes solo si cada uno quita algo que sobra de verdad (el QR del FBI: entre los dos QR y 5 s de espera).
- **Dos momentos en tramos distintos:** `python scripts/clip.py juntar <carpeta>/junta_X.mkv SEC_A.mp4@5-20 SEC_B.mp4@310-375` → archivo y `.vtt`; render con `--subs-vtt …/junta_X.vtt --vtt-offset 0`. El gancho explica el salto.
- **Insultos sexuales o frases rojas en mitad del momento:** cortar en un plano que no cuente (destello, negro). Si se silencian, se tapa también lo que dicen los personajes.
- **Duración:** normal ≤60 s para YouTube; larga de 61–90 s para TikTok si la historia lo da. Partes (máximo 3) solo si cada una tiene remate y la primera explica el porqué.

## 5. Montar y revisar

1. Receta en `creadores/<autor>/fuentes/<id>/receta.sh`: copiar la del mismo autor y cambiar tiempos, gancho, título y descripción. Documentar en comentarios por qué se elige y qué se descarta.
2. Primer render → `.ass` en `creadores/<autor>/shorts/`.
3. **Subtítulos:**
   - `python scripts/clip.py whisper creadores/<autor>/cola/<name>.mp4 --desde 0 --hasta 20` dice lo que se oye de verdad.
   - `gta_shorts.py fix-subs` para palabras mal oídas, `***` (taco tapado por YouTube) y palabras sueltas al final.
   - `scripts/subs_add.py` para las frases de los NPC (leídas con `clip.py hoja --subs`). Si se solapan con el streamer, bajarlas a `\pos(540,1250)\fs58`.
4. Segundo render con el `.ass` corregido (la receta lo usa solo si existe).
5. **Hoja del short terminado** (`clip.py hoja creadores/<autor>/cola/<name>.mp4 --paso 3`):
   - la cara en el primer fotograma;
   - ningún plano con la cortina en vez de la cara;
   - rótulos ajenos fuera (sorteos del directo: `--game` sin esa franja);
   - «SIGUE EN LA PARTE n» al final de las series.
6. `publish.py revisar --abrir` y esperar el ✅/❌ del usuario. Nada se publica sin su aprobación.

## 6. Problemas conocidos

| Síntoma | Causa | Arreglo |
|---|---|---|
| «Sign in to confirm you're not a bot» | YouTube bloquea yt-dlp desde esta IP | Cookies de Opera GX con permiso y Opera cerrado |
| «Could not copy Chrome cookie database» | Opera abierto | Que el usuario lo cierre (nunca cerrarlo nosotros) |
| Subtítulos 7–10 s desfasados | Tramo AV1/VP9 que empieza antes | Nombre `sec_INICIO_FIN` (lo corrige el render); comprobar con Whisper |
| Final mudo | yt-dlp bajó el audio cortado | `render` se niega; bajar otra vez o usar el audio de la previa |
| Arriba sale la cortina o la pared, no la cara | El editor amplió la cam y no se detectó | `clip.py cam` → `--cam-umbral`; `--cam-tramo ampliada=…` para la cara grande |
| Cam pixelada | Cam de <350 px en origen | `--cam-escala 0.65` (si el usuario lo pide) |
| Rótulo raro arriba del juego | Overlay del directo (sorteo, alertas) | `--game X,Y,W,H` sin esa franja |
| El scout no ve el mejor momento | Es visual (easter egg, atropello) | Picos del heatmap sin candidato + hoja |
| `faster_whisper`: `open() got an unexpected keyword argument 'metadata_errors'` | Versión de `av` | `clip.py whisper` ya le pasa el audio como array |
| Subtítulo con palabras de otra frase al final | El corte cae a mitad de frase | `fix-subs "PALABRA="` o mover el final |

## 7. Después de cada tanda

- `aprendizaje/patrones.md`: la regla nueva con su evidencia (`[usuario]`, `[propio n=…]`).
- `aprendizaje/estudio_streamers.md`: lo aprendido del streamer y sus vídeos pendientes.
- `ENLACES.md`: marcar el enlace con los shorts que salieron y la reserva.
- Antes de borrar vídeos publicados: el resumen en `shorts_publicados.md` y luego a la papelera.
