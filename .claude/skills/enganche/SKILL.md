---
name: enganche
description: Reglas y checklist de retención para shorts de clips de streamers (GTA VI): elegir el arco con el explorador de momentos, primer fotograma, gancho (arquetipos), ritmo, remate, finales, partes, títulos y hashtags, y cómo registrar y aprender de cada short. Úsala SIEMPRE antes de renderizar un short (junto con gta-shorts) y cuando el usuario pida mejorar el enganche, la retención o los ganchos, o revisar resultados.
---

# enganche

Objetivo: que el espectador no deslice en el primer segundo y llegue al final, o lo repita.

**Lee primero `SKILLS_GTA6_SHORTS.md` (manual vigente del canal, §1 Reglas y §2 Resultados)** y después `aprendizaje/patrones.md`, que guarda la evidencia de cada regla. Los dos mandan sobre lo genérico de esta skill. Antes de elegir momentos de un streamer, lee su apartado en `aprendizaje/estudio_streamers.md` (qué le funciona, qué no y qué formatos rinden ahora).

**Principio: calidad antes que cantidad, y clickbait real.** Mejor 3 shorts buenos que 12 flojos. Lo primero son las historias sueltas de ≤60 s; las partes solo cuando de verdad hacen falta. La intriga y la exageración valen (el Uber, el más visto, usa "…Y PASÓ ESTO"), pero lo que se insinúa tiene que pasar en el clip.

## 1. Elegir el momento
- Ejecuta `python scripts/scout.py "<URL>"` (o `--pendientes`) → `creadores/<autor>/fuentes/<id>/momentos.md`, sin descargar el vídeo. Da como mucho 8 candidatos que superen el 40 % del mejor, cada uno con su **tipo** (`suelta` ≤60 s / `larga`), su **promesa** (el segundo que el título tiene que describir) y qué hacer si es larga. Señales:
  - **C**: minutos citados en los comentarios, ponderados por likes.
  - **H**: heatmap.
  - **R, L, Rep, Sw, Z**: reacciones, risas, repeticiones, tacos y ritmo de habla.
  - **Ed, Lp**: planos del editor y picos de volumen, con `--media ARCHIVO@SEGUNDO --streamer X`.
- Un candidato vale si tiene planteamiento claro (en 1–2 s se entiende qué pasa), escalada, remate visible y reacción del streamer. **Si no tiene las cuatro cosas, no se hace.** No se rellenan cupos.
- **Prioridad: `suelta`.** Uber y excavadora, las dos sueltas, fueron los más vistos en TikTok el 6 de diciembre; las partes rindieron menos. Un arco `larga` se recorta a ≤60 s salvo que tenga 2 o más remates propios.
- El minuto que cita la gente suele ser el inicio del remate: **el corte termina después** (≥8 s), nunca antes.
- El avance del editor (primeros ~45 s) repite escenas posteriores: úsalo solo como pista.
- No te quedes solo con el top del scout. Los comentarios no ven todo: el clímax de "6 estrellas" no tenía ninguno. Lee también la transcripción entera (`transcripcion.txt`) y mira con `clip.py hoja` los **picos del heatmap sin candidato** que lista `momentos.md`: en Auron #9 y #10 el momento del título y el máximo del heatmap salieron de ahí.
- **Cinco tipos de clip que buscar en cada vídeo** (`aprendizaje/estudio_streamers.md` §1):
  1. **Historia** (planteamiento → remate → reacción): lo de siempre; las largas de IlloJuan son lo mejor del canal en TikTok.
  2. **Opinión** sobre GTA 6 (sección «Opiniones sobre el juego» del scout): la frase polémica entre comillas en el gancho. Es lo que más rinde ahora de los tres y da comentarios.
  3. **Fallo con remate inmediato** (10–25 s): el golpe se ve y la reacción llega en ≤2 s.
  4. **Detalle o easter egg** que el streamer descubre (QR del FBI, el alien).
  5. **Recopilación** de varios streamers por tema, numerada (formato «mismo momento, 3 streamers» o «Streamers que…, parte n»).
- **Antes de cortar, mira si ya está subido**: búsqueda de YouTube con el filtro Shorts («<streamer> gta 6»). Cada vídeo nuevo tiene 5–15 canales recortándolo en 24–48 h: si el momento ya está, elige otro o cuéntalo distinto (la historia entera, otro gancho, con otros streamers). Prioriza el vídeo más nuevo de cada streamer (`clip.py novedades`).
- Categorías del canal: `npc`, `glitch`, `radio`, `censurado` (+18), `misiones`, `primeras-impresiones`, `momentos`, `opinion` (el streamer opina de GTA 6), `fallo` (golpe con remate inmediato) y `recopilacion` (varios streamers por tema).
- **Filtro TikTok (11 dic):** mira la columna **TikTok ⚠** del scout y el semáforo de `SKILLS_GTA6_SHORTS.md` §1 «Normas de TikTok». Rojo (no va a TikTok o se recorta lo que lo provoca): cuerpo o sexo como tema o como plano (tanga, culos, ropa interior, insinuación sexual) e insultos sexuales como frase clave. La violencia (tiros, caídas, accidentes, ejecuciones, sangre, sustos) es la esencia de GTA y se hace igual, cuidando el montaje: el primer segundo y el final son la reacción del streamer, no la sangre ni el susto.

## 2. Checklist antes de renderizar
1. **Se ve la cara del streamer en el primer fotograma** ([ref 15/15]). Nunca abras con un plano del editor sin cam, un menú o una pantalla negra. Si la historia empieza en uno, adelanta un plano con cam. El cold open es solo una prueba A/B.
2. **Gancho de texto**: máximo 28 caracteres por línea y 2 líneas, en MAYÚSCULAS. Plantea la situación sin destripar el remate y tiene que cumplirse dentro del clip. Dura 4,5 s (por defecto en el render; mediana de los virales de GTA VI). Si es un POV o una etiqueta, puede ir fijo todo el vídeo.
3. **Voz en ≤1 s y situación planteada en ≤3 s** ([ref 12/15], [ref 11/15]). Lo ideal es empezar en la frase con la que el streamer anuncia algo ("me pasa algo…", "¿qué pasa si…?").
4. **Nunca más de ~4 s sin algo nuevo en el contenido** (una frase o una acción). Quita el aire muerto con `--keep`, pero no cortes por cortar: las referencias apenas cortan (0,34 cortes/10 s) y manda la toma continua de la reacción.
5. **Remate dentro y reacción completa**: termina ≤2–3 s después de que empiece la última frase citable ([ref 11/14]). No cortes ninguna palabra: comprueba los tiempos con `clip.py texto … --palabras` o Whisper (`clip.py whisper`). **Mira el remate a 4 fps** antes de titular: lo que cree el streamer no siempre es lo que pasa.
   - **Ni muy corto ni a medias (usuario, 15 dic):** un clip de 19 s se descartó por corto («métele chicha») y uno de 57 s por acabar en «y me llama Lucía» sin enseñar por qué le perseguían. Pregúntate: ¿se entiende el porqué? ¿La última frase cierra algo o abre otra cosa?
6. **Final**: si es una serie, en suspense con "SIGUE EN LA PARTE n". Si es suelto, en el clímax de la reacción o en bucle (el último plano enlaza con el primero).
7. **Duración, por red (9 dic)**: la normal para YouTube, de ≤45 s (mejor 10–35, nunca más de 60). Si la historia da para ello sin relleno, una versión `--larga` de 61–75 s para TikTok, Instagram y Facebook (TikTok solo paga vídeos de más de 1 min). Nunca dividir para alargar.
8. **Subtítulos revisados** con `fix-subs`: nombres propios, jerga y tacos censurados.
9. **Título y descripción** según §4.
10. **Clickbait real**: intriga, exageración y misterio valen ("…Y PASÓ ESTO", "acaba fatal 💀"), pero lo que se insinúa tiene que pasar en el clip y estar a la altura. Anota el segundo en que se cumple y pásalo con `--promesa SEG`. Prohibido prometer lo que no ocurre, inventar frases del streamer o afirmar hechos falsos. El crédito (@ y enlace al original) va siempre.
11. **Texto apto para TikTok**: gancho, título y descripción cuentan el chiste, no la violencia ni el sexo. Sin "huevos", "teta", "zorra", "muerte segura" ni "psicópata" como reclamo (TikTok deduce la intención del texto). "Una camioneta NO FRENA 💀" sí.

## 3. Arquetipos de gancho (`--hook-type`)
| Tipo | Fórmula | Ejemplo real del canal |
|---|---|---|
| `pregunta` | ¿SE PUEDE … EN GTA 6? | ¿SE PUEDE PASAR UN ARMA POR EL AEROPUERTO DE GTA 6? |
| `esto-pasa` | ESTO PASA SI … | ESTO PASA SI TIENES 6 ESTRELLAS EN GTA 6 |
| `curiosidad` | … Y PASÓ ESTO / … Y VOLVIÓ | PIDIÓ UN UBER EN GTA 6 Y PASÓ ESTO |
| `resultado` | el resultado, sin el cómo | SE ROBÓ UN AVIÓN EN GTA 6 |
| `pov` | POV: … | POV: EL GUARDIA YA NO TE AGUANTA |
| `llamada` | apela al fan del streamer | RUBIUS NO SE ESPERABA ESTO |
| `cita` | la frase del remate, que se oye al final | "OYE A MI NO ME GRITES" (referencia, 421 mil vistas) |

Las referencias ([ref 0/6]) no usan preguntas: `pregunta` queda como prueba A/B, no como norma.

Alterna el arquetipo entre shorts parecidos para aprender cuál retiene más. Queda anotado en `aprendizaje/shorts.jsonl`.
Los nombres de los arquetipos están inspirados en "Viral Hook Generator" de CreatorSkills (calebvbi/creator-skills-samples, CC BY 4.0), adaptados a clips.

## 4. Títulos, descripción y hashtags
- **Título**: el nombre del streamer y lo que hace, en presente, en 7–12 palabras, con 1–2 emojis al final. Ejemplo: "Rubius roba un caza de la base militar de GTA 6 ✈️💥" ([ref 12/15], [ref 13/14]). En las series se añade solo "(Parte n/m)".
- **Descripción**: se genera sola con el título, el crédito, "Vídeo completo: URL" (`--source`) y `#GTA6 #GTAVI #GTA #gaming #viral #<streamer>`. `#shorts` solo va en YouTube.
- **Series**: se publican en orden y seguidas. `publish.py` ya impide que salga la parte N antes que la N-1.

## 5. Partes (solo si hacen falta)
- Solo cuando la historia no cabe en ≤60 s sin perder el remate **y** cada parte tiene su propio mini-remate (el scout lo marca: 2 o más picos separados). Máximo 3. Si no, se recorta.
- Corta en un giro: lo persiguen, lo derriban, "tanque contra tanque".
- La parte siguiente empieza en ese punto, o 1–2 s antes para volver a enganchar.
- El gancho de la parte 2 en adelante resume la situación de ese momento ("LO DERRIBAN… Y SE SUBE A UN TANQUE").

## 6. Aprender de cada short
- Cada render registra sus rasgos en `aprendizaje/shorts.jsonl` (gancho, tipo, primer plano, cortes, variantes, puntuación del scout, likes del comentario…). Pasa `--hook-type`, `--first-shot`, `--scout-score` y `--comment-likes`.
- Con métricas (ver `PENDIENTES.md`):
  - retención a 3 s → fuerza del gancho;
  - % visto completo → ritmo y final;
  - puntos de caída → qué pasaba en ese segundo (aire muerto, corte, texto tapado).
  - Escribe o ajusta la regla en `aprendizaje/patrones.md` con su evidencia `[propio n=…]`.
- El feedback del usuario ("me gusta", "esto no") se guarda en `patrones.md` como `[usuario]`.
- **A/B, solo variantes sutiles**: zoom a la cara en el pico (`--punch-in`), barra de progreso (`--progress-bar`), cold open, tipo de gancho. Cambia una sola cosa por pareja de shorts parecidos y anótalo.
