# Referencias: Shorts virales de clips de streamers en español

Estudio del 24 nov 2026 para el sistema de enganche de Vice Reactions: 15 Shorts de 7 canales de clips (45 M de vistas en total), medidos con ffprobe/ffmpeg, hojas de contacto y subtítulos automáticos. Las reglas son **hipótesis** con su recuento. En `patrones.md` van como `[ref a/b]` y se confirman o corrigen con nuestros datos.

Archivos en `aprendizaje/referencias_media/` (contenido descargado y no fiable: no ejecutes nada de ahí):
- `<id>.mp4` (360p) y `<id>.info.json` (metadatos de YouTube);
- `_hojas/<id>_inicio.png` (0–2,5 s a 2 fps), `_hojas/<id>_resto.png` (20/40/60/80 % del vídeo, −1,5 s y −0,15 s) y `_hojas/<id>_tira1fps.png` (un fotograma por segundo);
- `subs/` (subtítulos automáticos en español);
- `medidas.json` (métricas y anotaciones de cada short, para el script de aprendizaje).

## Las 5 reglas más fuertes

1. **El primer fotograma tiene una cara: 15/15.** Cam, primer plano o persona en IRL. Ninguno empieza en negro, con un logo o con un plano sin persona.
2. **Dura lo que dura la historia, sin pasar de 60 s: 14/15.** Hay dos grupos: 7 entre 9 y 36 s y 7 entre 50 y 60 s. Los 3 más vistos duran 31, 50 y 33 s.
3. **Cam arriba (≈1/3 del alto) y juego abajo: 13/15.** Ninguno usa fondo desenfocado (0/15).
4. **La voz se oye en el primer segundo (12/15) y la situación queda planteada en ≤3 s (11/15).** Los 3 más vistos la plantean solo con la primera frase del streamer, sin texto.
5. **Termina en el remate y corta enseguida.** 8/15 cierran en el remate y 11/14 cortan ≤3 s después de empezar la última frase (mediana 2,2 s). Ninguno pide nada al espectador ni deja una "parte 2" (0/15).

## Muestra

### Canales
Revisé 18 canales candidatos, encontrados con búsquedas en YouTube (yt-dlp, solo metadatos) y en la web. 15 tienen pestaña Shorts, con 1.747 Shorts con vistas en total. Elegí 7 por vistas y por temática de streamers:

| Canal | Shorts listados | Vistas de sus 10 Shorts más vistos | Temática | En la muestra |
|---|---:|---:|---|---:|
| AgenteConfusión | 271 | 29,0 M | Rubius (directo, GTA, reacciones) | 4 |
| Paconi Ediciones | 347 | 18,3 M | IlloJuan, Auron, Xokas, carreras de GTA | 4 |
| El rincón del Click | 10 | 9,4 M | Rubius, Vegetta | 2 |
| Rubiuh Shorts | 281 | 8,6 M | Rubius (Minecraft, anime, GTA VI) | 2 |
| Th Clips | 9 | 1,2 M | IlloJuan, Ibai | 1 |
| ClipsYoutuberos | 79 | 1,0 M | Nexxuz, Nia | 1 |
| Westconsin | 86 | 0,5 M | Westcol | 1 |

Fuera de la muestra por tener pocas vistas: XD XD XD (98 Shorts; 0,52 M en sus 10 más vistos), WestClips (13; 0,45 M), Pómulo Clips (149; 0,38 M), TWITCH CLIPS (22; 0,34 M), Vice Nexo (361; 0,07 M; el más centrado en GTA VI), TopsMoment Twitch (14; 0,04 M; Marbella Vice), Zeref1744 y Sr Chems. Sin pestaña Shorts: elrubius Clips, Marbella Vice CLIPS y Lil Cremes. Los clips cortos horizontales con más vistas de estos canales (p. ej. "Casi Banean a Rubius por esto…", 10,3 M) son vídeos normales en 16:9, no Shorts, y no entran.

### Selección y método
- **Selección:** los 2–4 Shorts más vistos de cada canal grande y el más visto de cada canal pequeño, más el Short de GTA más visto de Paconi (carreras de GTA V). Como mucho 4 por canal, para no copiar el estilo de uno solo.
- **Cortes:** `ffmpeg -vf "select='gt(scene,0.3)',metadata=print"` sobre el fotograma entero, con 0,25 s de separación mínima. "1er corte" es el primer cambio por encima de 0,3. Como el layout partido diluye los cambios, repetí la detección en la franja de arriba (40 %) y en la de abajo (60 %) por separado: es `cp10_reg` en `medidas.json`. Revisé los cortes con las tiras de 1 fps.
- **Primer segundo, gancho, layout, subtítulos y final:** lectura manual de las hojas de contacto, más la primera y la última frase de los subtítulos automáticos.
- **Voz:** inicio del primer y del último subtítulo automático.
- **Títulos:** además de los 15, comparé rasgos del título en los 1.747 Shorts listados. Dentro de cada canal, comparé la mediana de vistas con y sin el rasgo, solo en canales con ≥5 Shorts en cada grupo.

### Límites
- Las vistas son acumuladas: los Shorts de 2021–2022 han tenido más tiempo.
- 8 de 15 son de Rubius o de su entorno. Sus canales de clips dominan las vistas y tienen un público que ya lo conoce.
- Solo 2 de 15 son de GTA, más 1 de un NPC en otro juego. En Shorts de clips en español, el GTA tiene pocas vistas fuera de esos.
- 3 de 15 (Paconi, 2022) son vídeos de TikTok resubidos con la marca de agua.
- El detector también cuenta los cortes del propio contenido (anime, tráiler) y no ve los saltos dentro del mismo plano.
- "Remate", "tipo de gancho" y "primer segundo" los clasifiqué a mano.

## Tabla

"Cortes/10 s" se mide con escena > 0,3 en el fotograma entero; "—" significa que no hay ningún corte. "Voz" significa que se oye a alguien hablar en el primer segundo. En el gancho de texto, la cifra es el número de palabras y después va el tipo.

| # | Canal | Título (con hashtags) | Vistas | Dur. (s) | 1er corte (s) | Cortes/10 s | 1er segundo | Gancho de texto | Layout | Subtítulos | Final | Serie |
|---|---|---|---:|---:|---:|---:|---|---|---|---|---|---|
| 1 | AgenteConfusión | Vegetta se olvida de apagar el directo | 11.953.925 | 30,7 | 2,5 | 0,33 | Cara en primer plano + voz | No | Zoom a la cara → cam arriba + pantalla | No | Remate | No |
| 2 | El rincón del Click | RUBIUS reacciona a la peculiar donación que le hicieron a VEGETTA #clipsvegetta #vegetta777 #rubius | 6.892.228 | 50,2 | — | 0,00 | Dos caras + subtítulo + voz | No | Cam arriba + vídeo | Blancos, minúsculas, palabra a palabra, abajo | Remate | No |
| 3 | AgenteConfusión | Son Todas Enanas 🤏 | 6.013.053 | 33,2 | 15,1 | 1,51 | Cara + foto + voz | No | Cam arriba (división móvil) + foto | No | Remate + fundido a negro | No |
| 4 | Rubiuh Shorts | EL WARDEN me parece un BOBO #minecraft | 3.722.990 | 58,8 | 1,3 | 1,70 | Cara + acción + voz | No | Cam arriba (27 %) + juego; zooms a la cara | Solo rótulo final | Remate (zoom + rótulo) | No |
| 5 | AgenteConfusión | 😶 | 3.134.599 | 9,5 | 4,4 | 2,12 | Cara + acción (sin voz) | No | Cam arriba + juego | No | Remate mudo (se ve en bucle) | No |
| 6 | Paconi Ediciones | IlloJuan TENIENDO MUCHA CALOH en la Velada 2 🥵🤣 #illojuan #masi #veladadelaño2 | 2.836.871 | 22,0 | 5,3 | 0,46 | Acción + texto + voz | "IlloJuan tiene mucha caloh 🥵" (4 · situación) | Vertical a pantalla completa (IRL) | Amarillos, minúsculas, abajo | Remate (frase citable) | No |
| 7 | Paconi Ediciones | Noni ROLEANDO hasta en AMONG US 🤣🔥 #noni #axozer | 2.678.996 | 60,0 | 23,7 | 0,83 | Cara + acción + texto + voz | "NONI ROLEANDO HASTA EN AMONG US 🤣🤣🤣" (6 · situación) | Cam arriba + juego | No | Reacción sin cierre (corta a mitad de frase) | No |
| 8 | Paconi Ediciones | Xokas reacciona a CÓMO MATAR una ARAÑA CHETADA del Minecraft Extremo (tutorial de Auron) 🤣🔥 | 2.096.359 | 59,0 | 1,1 | 0,17 | Cara + texto + voz | "XOKAS REACCIONA A CÓMO MATAR A LAS ARAÑAS CHETADAS DE MINECRAFT EXTREMO 🥷😳" (12 · situación) | Cam arriba + pantalla | No | Corte seco | No |
| 9 | AgenteConfusión | Rubius Descubre un Error en el Tráiler de Gta 6 😱 #shorts | 1.791.523 | 53,0 | — | 0,00 | Cara + tráiler + voz | No | Cam arriba + tráiler de GTA VI | Una palabra, blanco, minúsculas, en la unión | Remate (risa) | No |
| 10 | Rubiuh Shorts | MENCIONAN a RUBIUS en un ANIME 😮 #shorts #anime #rubius | 1.398.192 | 159,5 | 3,1 | 3,20* | Cara en primer plano + voz | No | Cara a pantalla completa ↔ cam arriba + anime | No | Cierre natural | No |
| 11 | El rincón del Click | VEGETTA explica lo que pasa cuando se enoja y se queda callado 😶🤬 #vegetta777 #vegetta #clipsvegetta | 957.452 | 58,8 | 4,5 | 0,34 | Cara + acción + voz | No | Cam arriba + juego | No | Corte seco | No |
| 12 | Th Clips | ILLOJUAN HACE LLORAR A UN NPC EN FAR CRY 6 \| Th Clips | 752.876 | 35,7 | — | 0,00 | Cara + acción + texto (música) | "ILLOJUAN HACE LLORAR A UN NPC" (6 · resultado), todo el vídeo | Cam arriba + juego | No | Reacción sin cierre | No |
| 13 | Paconi Ediciones | DaniRep VA ÚLTIMO y dice esto a Auron y demás... 🤣🔥 #carrerasgta #danirep #aurongames | 421.150 | 26,0 | 16,1 | 0,38 | Cara + acción + texto + voz | "OYE A MI NO ME GRITES 🫤" (6 · cita del remate), todo el vídeo | Cam arriba + GTA V | Amarillos, con el nombre de quien habla, en la cam | Remate = la frase del gancho | No |
| 14 | Westconsin | Blessd le pregunta a Westcol por Aida y dijo esto #shorts | 229.182 | 57,1 | — | 0,00 | Dos caras + texto | "BLESSD ME PREGUNTA POR AIDA" (5 · POV), todo el vídeo | Directo de Instagram a dos | No | Corte seco | No |
| 15 | ClipsYoutuberos | NIA ve la FOTO de KENFLOW XDD #nexxuz #shorts | 182.618 | 23,5 | — | 0,00 | Cara + acción + voz | No | Cam arriba + juego | No | Reacción sin cierre | No |

\* En el 10, casi todos los cortes son del propio anime.

## Reglas (hipótesis con evidencia)

### R1. El primer fotograma enseña una cara: 15/15
Los 15 tienen una cara desde el fotograma 0: la cam, un primer plano o la persona en IRL.
Si se clasifica el primer fotograma por su elemento dominante, salen 3 grupos:
- cara (1, 2, 3, 9, 10): mediana de 6,0 M vistas;
- acción (4, 5, 11, 15): 2,0 M;
- texto (6, 7, 8, 12, 13, 14): 1,4 M.

Eso **contradice** la hipótesis de `patrones.md` "acción > cara quieta > menú". Ojo: el grupo "cara" es casi todo Rubius.
- Aplicar: nunca abrir con un plano del editor sin cam. Si la historia empieza en uno, adelantar un plano con cam.
- Medir: `first_shot` en `shorts.jsonl`.

### R2. Se oye la voz en el primer segundo: 12/15
El primer subtítulo automático empieza a ≤0,8 s en 12/15. En 8 de ellos empieza a ≤0,1 s: el clip arranca a mitad de una frase.
Las excepciones son 3:
- el 14, con la voz a los 1,7 s;
- el 12, que arranca con música y tiene la voz a los 3 s;
- el 5, que no tiene voz y dura 9 s.

Apoya la hipótesis "primera frase hablada en ≤1,5 s" (12/15).

### R3. La situación queda planteada en los 3 primeros segundos: 11/15
Se plantea con texto en pantalla (6) o con la primera frase del streamer (6). El 8 usa las dos cosas. Los 3 más vistos (11,9 M, 6,9 M y 6,0 M) solo usan la voz, sin texto:
- "Se le olvidó a Vegetta apagar el directo";
- "Cuando una mujer se compra un vibrador…";
- "Me pasa algo, me choca mucho esto…".

5 de las 6 frases iniciales son de **curiosidad**: anuncian que pasa algo sin decir qué ("Hay algo aquí que he detectado que me preocupa", "Me tenéis que explicar una cosita"). La sexta es una promesa ("os voy a enseñar cómo se mata"). Los 4 que no plantean nada (4, 5, 11 y 15) arrancan con acción en pantalla.
- Aplicar (scout): empezar el corte en la frase con la que el streamer anuncia algo, no en el contexto anterior.

### R4. Cuando hay gancho de texto, es corto, va en 2 líneas en la unión y dura ≥4 s: 6/15 lo usan
De los 6:
- longitud: mediana de 6 palabras (4–12); 4/6 en 2 líneas (1 en una línea y 1 en tres);
- posición: 6/6 entre el 35 y el 58 % del alto, en la unión cam/juego o en el centro;
- estilo: 5/6 en mayúsculas y 4/6 con un emoji al final;
- contenido: 5/6 dicen lo mismo que el título.

Ninguno dura solo 3 s: 3/6 se quedan todo el vídeo y 3/6 desaparecen a los 4–6 s. 0/6 son preguntas y 0/6 llaman al fan.

Tipos:
- situación, 3 ("IlloJuan tiene mucha caloh");
- resultado, 1 ("ILLOJUAN HACE LLORAR A UN NPC");
- cita del remate, 1 ("OYE A MI NO ME GRITES", que el streamer dice al final);
- POV, 1 ("BLESSD ME PREGUNTA POR AIDA").

- Coincide con nuestro gancho (2 líneas, mayúsculas, en la unión).
- Para probar: dejarlo ≥5 s o fijo como título, y añadir el tipo "cita del remate".
- Las preguntas ("¿SE PUEDE…?") no aparecen en las referencias.

### R5. El gancho de texto no es imprescindible: 0/5 del top 5
Ninguno de los 5 más vistos (3,1–12 M) lleva texto, frente a 6 de los 10 restantes. Los canales grandes de Rubius confían en la cara y en la primera frase.
- Un canal nuevo no tiene un público que reconozca al streamer. Mantener el gancho y medirlo con A/B, no quitarlo.

### R6. Layout: cam arriba (≈1/3) y juego abajo, sin fondo desenfocado: 13/15
- 13/15 ponen la cam arriba y el contenido abajo.
- 1/15 es vertical IRL a pantalla completa.
- 1/15 es un directo de Instagram a dos.

La cam ocupa del 27 al 46 % del alto (mediana 36 %; la nuestra, 33 %). Hay 0/15 con fondo desenfocado y 0/15 con barra de progreso.
- Nuestros planos del editor sobre fondo desenfocado no tienen referencia: son una diferencia propia. No deben ir en el primer segundo (R1).
- La barra de progreso (`--progress-bar`) tampoco tiene referencia: solo A/B.

### R7. Ritmo: pocos cortes; manda la toma continua de la reacción: 10/15 con ≤0,5 cortes/10 s
- La mediana es 0,34 cortes/10 s, unos 1 cada 30 s. 5/15 no tienen ningún corte.
- Solo 4/15 pasan de 1,5 cortes/10 s. En 2 de esos los cortes son del propio contenido o del cambio de tamaño de la cam.
- Contando la cam y el juego por separado, la mediana sube a 0,65.
- Cuando hay corte (10/15), el primero llega entre los 1,1 y los 23,7 s (mediana 4,5 s).

El zoom a la cara para marcar el pico (`--punch-in`) aparece en 3/15: el 1, el 4 y el 10, todos clips de Rubius. Lo usan al principio, en el remate o en cada reacción.
- No contradice nuestros cortes en salto para quitar tiempos muertos. Pero no hace falta cortar cada 2–4 s: lo nuevo lo aportan la voz y el juego, no el montaje.
- Si "nunca más de ~4 s sin algo nuevo" se mide con cortes, las referencias no lo cumplen.

### R8. Duración: la de la historia, sin pasar de 60 s: 14/15
Hay dos grupos: 7/15 entre 9 y 36 s y 7/15 entre 50 y 60 s. La mediana es 50 s (Q1 = 26 s; Q3 = 59 s), y los 3 más vistos duran 31, 50 y 33 s.

Las vistas son parecidas en los dos grupos: mediana de 2,8 M en los de ≤36 s y de 2,1 M en los de 50–60 s. Solo el 10 pasa de 60 s: dura 159 s, es de septiembre de 2026 y lleva 1,4 M.
- Apoya cortar por historia. Un remate que se cuenta en 10–30 s no necesita relleno hasta los 59 s.

### R9. Termina en el remate y corta enseguida: 8/15 acaban en el remate; 11/14 cortan ≤3 s después de la última frase
Tipos de final:
- remate, 8 (frase citable, chiste o cara de reacción);
- reacción sin cierre, 3;
- corte seco a mitad de frase, 3;
- cierre natural, 1.

Desde el inicio de la última frase hasta el final pasan entre 0,7 y 4,5 s (mediana 2,2 s).
- 0/15 tienen llamada a la acción y 0/15 terminan en suspense o con "parte 2".
- 0/15 hacen un bucle visual: el parecido entre el primer y el último fotograma es ≤0,61 de SSIM.
- 1/15 (el 13) cierra con la misma frase que usó de gancho. El 5 dura tan poco que se ve en bucle.

Apoya "cerrar en una frase citable". Después del remate, dejar ≤2–3 s de reacción y terminar. En las referencias no hay cold open (`--cold-open`, 0/15): lo más parecido es el 13, que pone la frase del remate como texto.

### R10. Casi nadie publica series por partes: 0/15; 7 de 1.747 Shorts (0,4 %)
En los 1.747 Shorts listados, solo dos canales numeran partes: Rubiuh Shorts (2 series) y TopsMoment Twitch (1 serie, de Marbella Vice).
- En las 2 de Rubiuh, la parte 2 tuvo más vistas que la 1: 28 mil frente a 9,6 mil, y 93 mil frente a 34 mil.
- En la de TopsMoment tuvo menos: 223 frente a 413.

Nuestro "PARTE n/m" no tiene referencia en este nicho: es una apuesta propia.
- Medir las vistas y la retención de la parte 2 respecto a la 1.

### R11. El título dice quién y qué hace, en presente: 12/15 con el nombre del streamer; 13/14 en presente; 0/15 preguntas
La mediana es de 9 palabras (0–15). Tipos:
- situación o acción, 7 ("Vegetta se olvida de apagar el directo");
- "X reacciona a Y", 2;
- hueco de curiosidad, 3 ("…y dice esto a Auron", "…y dijo esto", "explica lo que pasa cuando…");
- cita en primera persona, 2 ("Son Todas Enanas", "EL WARDEN me parece un BOBO");
- solo un emoji, 1 ("😶").

10/15 usan MAYÚSCULAS: 9 en 1–4 palabras clave y 1 en todo el título.

Comparación en los 1.747 Shorts (mediana de vistas con y sin el rasgo, dentro de cada canal):
- los títulos de ≤6 palabras rinden menos en 8 de 10 canales;
- con el nombre del streamer rinden más en 4 de 6;
- las MAYÚSCULAS no muestran señal (3 de 6);
- las preguntas solo están en el 5 % y tampoco muestran señal (3 de 5).

- Aplicar: el título, como afirmación en presente con el nombre y de 7–12 palabras. Una pregunta, solo como A/B.

### R12. Emoji y hashtags en el título: emoji en 9/15; hashtags en 10/15
- Emojis: 1–2, al final (🤣🔥, 😱, 😮, 🥵). En los 1.747 Shorts los usa el 75 %, y rinden más en 6 de 7 canales.
- Hashtags en el título: de 1 a 3, del streamer y del juego; #shorts en 4/15. En los 1.747 Shorts no rinden más (2 de 6 canales).
- En la descripción hay de 0 a 79 hashtags; El rincón del Click mete listas de spam.
- Aplicar: 1–2 emojis al final y 2–3 hashtags (#streamer #gta6), sin listas largas.

### R13. Los subtítulos son opcionales, y los que hay van en minúsculas: 4/15
4/15 subtitulan lo que se dice, todos en minúsculas. 2 los ponen palabra a palabra. Por posición:
- 2 abajo (78–86 % del alto);
- 1 en la unión;
- 1 dentro del panel de la cam, con el nombre de quien habla.

11/15 no llevan subtítulos, entre ellos 4 de los 5 más vistos.
- Nuestro karaoke en MAYÚSCULAS no tiene referencia directa, ni a favor ni en contra.
- Hipótesis: ayuda cuando el audio es confuso o hablan varios (como en el 13) y sobra si llena la pantalla de texto.

### R14. Los más vistos tienen la fuente a 60 fps: 5/5 del top 5, frente a 2/10 del resto
En el top 5 la fuente llega a 50–60 fps; en el resto, 8 de 10 están a 30 fps. Esto se mezcla con el canal y con el año: los de 30 fps son casi todos de 2021–2023.
- Apoya nuestros 60 fps.

## Contexto de GTA VI (no son reglas)
- En la muestra solo hay 2 de GTA: el tráiler de GTA VI (9; 1,8 M) y unas carreras de GTA V (13; 0,42 M). Hay además 1 NPC de Far Cry 6 (12; 0,75 M). El 9 es el Short de GTA más visto de todos los listados.
- Los Shorts de GTA VI que estos canales subieron en la semana de salida (18–23 nov 2026) llevan de 1,7 a 7,9 mil vistas (6 medidos), y 5 de 6 duran más de 60 s (125–179 s en Rubiuh Shorts). Los clips de GTA VI en español todavía no tienen un canal que domine.
- Rubiuh Shorts ya sube Shorts de 2–3 min. Nosotros seguimos con partes de ≤59 s por el bloqueo de Content ID (ver `SKILLS_GTA6_SHORTS.md`).
- 3/15 (Paconi, 2022) son vídeos de TikTok resubidos con la marca de agua: no imitarlo.

## Para pasar a `patrones.md`
- [ref 15/15] Cara visible en el primer fotograma. [ref 5 cara / 4 acción / 6 texto] El grupo "cara" tiene la mediana más alta: revisar "acción > cara quieta".
- [ref 12/15] Voz en ≤1 s. [ref 11/15] Situación planteada en ≤3 s; en 5 de 6 casos con una frase de curiosidad del streamer.
- [ref 6/6] Gancho de texto en la unión o el centro; [ref 4/6] en 2 líneas; mediana de 6 palabras; [ref 6/6] dura ≥4 s; [ref 0/6] preguntas.
- [ref 0/5] Gancho de texto en el top 5: el gancho lo pone el momento elegido.
- [ref 13/15] Cam arriba con ~1/3 del alto; [ref 0/15] fondo desenfocado; [ref 0/15] barra de progreso; [ref 3/15] zoom a la cara en el pico.
- [ref 10/15] ≤0,5 cortes/10 s (mediana 0,34).
- [ref 14/15] ≤60 s; dos grupos: 9–36 s y 50–60 s.
- [ref 8/15] Final en el remate; [ref 11/14] corte ≤3 s después de la última frase; [ref 0/15] llamada a la acción, suspense o partes.
- [ref 0/15] Partes (0,4 % de los 1.747 Shorts).
- [ref 12/15] Nombre del streamer en el título; [ref 13/14] verbo en presente; [ref 0/15] preguntas; ≤6 palabras rinde menos (8 de 10 canales).

## Anexo: detalle por short
Las vistas son las del 24 nov 2026. "fps" es la tasa máxima de la fuente en YouTube. Los hashtags se cuentan en el título y la descripción juntos.

1. `rWeRkLol3DE` (2024-09-07; 60 fps; 0 hashtags). Empieza con "Se le olvidó a Vegetta apagar el directo" y un zoom a la cara durante 2,4 s. Cierra con un chiste ("está corriendo por toda la casa en calzoncillos para llegar al setup y apagarlo") y una sonrisa, 3,6 s después de empezar la última frase.
2. `8L0mWgByAAI` (2024-05-19; 60 fps; 79 hashtags). Empieza con el vídeo del donante: "Cuando una mujer se compra un vibrador es visto como algo natural…". Cierra con "Dale tus datos a la policía un segundito, por si acaso. Pero es verdad, ¿sabes?". Subtítulos palabra a palabra en todo el vídeo.
3. `P2jF_UjB9pE` (2024-06-09; 60 fps). Empieza con "Me pasa algo, me choca mucho esto…". Cierra con "son botones, tío… no me lo esperaba para nada" y un fundido a negro. La cam crece cuando Rubius se levanta.
4. `mkJZWNnVXSg` (2024-05-26; 50 fps). Comentario de juego sin planteamiento. Zooms a la cara a los 13 y 46–49 s; termina con la cara a pantalla completa y el rótulo "MUCHAS GRACIAS CLEPA".
5. `gFfOlG1hbn0` (2024-10-12; 60 fps). Sin voz. Dura 9 s y el título es solo "😶". Cierra con la cara seria de Rubius.
6. `Svy0R0NZc8M` (2022-06-27; 30 fps; resubido de TikTok). Gancho amarillo de 0 a 4 s. Cierra con "quiero salir de allí, beberme una cerveza y está fresquito".
7. `bbXC3amjfCs` (2022-11-17; 30 fps; resubido de TikTok). Gancho de 0 a 6 s. Corta en el segundo 60, a mitad de "me han pillado como un mapache en mitad de la autopista con las luces…".
8. `eqhSaJq-WWY` (2023-01-19; 30 fps). Gancho de 3 líneas de 0 a 5 s, que sale con un barrido. Voz: "os voy a enseñar cómo se mata". Corta a mitad de la explicación.
9. `ZpdEgmFkTgs` (2023-12-05; 30 fps; 6 hashtags, entre ellos #gta6 y #gtavi). Empieza con "Hay algo aquí que he detectado que me preocupa un poco". Subtítulos de una palabra cada vez. Cierra con "Irina está jugando al Fortnite, chicos" y risas.
10. `0R4Tyqs34Sg` (2026-09-23; 60 fps; 159 s). Empieza con "Me tenéis que explicar una cosita". Alterna la cara a pantalla completa con la cam arriba y el anime abajo. Cierra con "Eso me parece bonito… no sé".
11. `7b2J8Wzq_eQ` (2024-05-23; 60 fps). La anécdota empieza en el segundo 22. Corta a mitad: "…con la sonrisita de 'buah, la que le acabo de liar'".
12. `ZXyMnpaJWhc` (2021-10-07; 30 fps). Rótulo naranja fijo durante todo el vídeo. Música al inicio y voz a los 3 s ("Perdón, hermano… me siento mal"). Corta mientras el NPC llora.
13. `7_QOuRK5m3I` (2022-04-24; 30 fps; resubido de TikTok). El gancho es la frase final de Auron ("Oye, a mí no me grites"). Subtítulos con el nombre de quien habla y una pantalla negra con "JJJJ 😂" a los 15 s.
14. `Bn9x1Hg-hOs` (2023-01-13; 30 fps). Directo de Instagram a dos con un rótulo fijo en una caja blanca. La voz entra a los 1,7 s. Corta a mitad de la charla.
15. `9AXFPT3fwJ8` (2025-06-25; 30 fps; 4 hashtags). Nia en Rust: "¿Dónde andas? Cierra la puerta trasera". Termina con risas y música.
