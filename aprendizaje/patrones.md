# Patrones de enganche (reglas vivas)

Registro de la **evidencia** de cada regla. El resumen vigente de las reglas está en `SKILLS_GTA6_SHORTS.md` §1; si cambia una regla aquí, se actualiza allí. Mandan sobre lo genérico de la skill `enganche`. Cada regla lleva su evidencia:
- `[usuario]`: lo pidió o lo aprobó el usuario.
- `[ref a/b]`: visto en a de b shorts de referencia (`aprendizaje/referencias.md`).
- `[propio n=…]`: medido en nuestros shorts publicados.
- `[scout]`: comprobado al analizar vídeos con `scripts/scout.py`.
- `[hipótesis]`: todavía sin datos; hay que validarla.

Cuando haya datos que la contradigan, la regla se corrige (no se borra) y se anota en el historial.

## Momentos (qué cortar)
- [usuario] **Calidad antes que cantidad** (6 dic): mejor 3 buenos que 12 flojos; solo momentos con planteamiento, remate visible y reacción. El scout filtra con `--min-score` (40 % del mejor) y `--top 8`.
- [propio n=12, TikTok 6 dic] **Las historias sueltas rinden más que las partes**: uber (55 s) y excavadora (35 s), los 2 únicos sueltos, fueron los más vistos (~100). Muestra pequeña: confirmar con YouTube. Detalle en `aprendizaje/metricas/2026-12-06_tiktok.md`.
- [propio n=1, TikTok 9 dic] **rubius_uber pasa de 8.000 vistas** (el 6 dic tenía ~100): NPC + situación cotidiana que se tuerce, el minuto con el comentario más votado (466 likes), 55 s sin cortes y gancho de intriga real. Detalle en `aprendizaje/metricas/2026-12-09_tiktok.md`.
- [propio, 9 dic, 3 redes] **Cada red premia algo distinto:** TikTok, el NPC (Uber, >8 mil); YouTube, la física (excavadora, 56 de 88 vistas del canal); Instagram, reparto parejo con música (130–164 por reel). **Conversión casi nula:** 28 visitas al perfil y 0 comentarios con 12,2 mil vistas en TikTok. Detalle en `aprendizaje/metricas/2026-12-09_multired.md`.
- [propio, TikTok 10 dic] **Las versiones largas de IlloJuan despegan en <1 día**: excavadora 14 mil (7,2 % me gusta), cadáver 12 mil, carrera 8,3 mil (8,9 %). Más de 1 min no penaliza en TikTok y cuenta para Creator Rewards. Detalle en `aprendizaje/metricas/2026-12-10_tiktok.md`.
- [usuario 10 dic] **Descripción corta en TikTok**: título + una frase + `Créditos: @streamer` + los 6 hashtags, en una línea, sin enlace ni #shorts. Los hashtags son muy importantes: siempre `#GTA6 #GTAVI #GTA #gaming #viral #<streamer>`.
- [usuario 9 dic] **Objetivo: monetizar; público LATAM.** Optimizar seguidores, comentarios y duración apta para los programas de pago, no solo picos de vistas.
- [ref-gta6 9 dic] Estudio de 38 Shorts y 20 TikTok virales de GTA VI, más metadatos de 2.411 (`aprendizaje/referencias_gta6.md`):
  - **Familias que más se repiten:** Lucía y pareja (10/38 YT, 5/18 TT), realismo y física, NPC que se tuerce, vida real × juego, sustos con fauna. Radio, solo 2/38. Misiones e historia: 0.
  - **Gana el primero:** en 3 de 4 momentos repetidos, las copias de 1–2 días después sacaron entre 40 y 450 veces menos.
  - **Cara en el primer fotograma:** 26/28 en YT y 17/18 en TT. Texto de gancho desde el segundo 0 en 20/28, con 4,5 s de mediana. El remate llega a los 15 s de mediana.
  - **Cortes:** mediana de 0,76 cada 10 s. **Duración:** ningún Short del top 100 pasa de 60 s; en TikTok, los de 61–90 s rinden igual que los cortos.
  - **Redes:** TikTok gana en 18 de 31 clips que DjMaRiiO subió a las dos (reacción y sustos). YouTube gana con lo visual que se entiende sin sonido.
  - **Comentarios:** 0,18–0,31 por cada 1.000 vistas; las preguntas en la descripción sacaron 0; el comentario fijado sale en 7/28 virales y en 0/10 de los bajos. 13/28 virales son de canales con menos de 2.000 subs: los clips dan vistas, no seguidores.
  - **Clickbait:** real en 33/38. El único falso tuvo 12 mil.
- [usuario] Historias completas: planteamiento → escalada → remate → reacción. Nunca cortar antes del remate.
- [scout] El comentario con minuto más votado marca el mejor momento. En Rubius: 8:43, 465 likes, el taxi que vuelca, que fue el short con la historia más redonda.
- [scout] Los comentarios con minuto también descubren categorías que la transcripción no ve: la frase de un NPC (17:31), un glitch visual (1:50), la banda sonora (13:41).
- [scout] El minuto citado suele ser el inicio del remate. El corte termina ≥8 s después.
- [hipótesis] Las interacciones con NPC (taxi, guardia) y los retos con remate visible (6 estrellas) retienen más que el paisaje o los menús.
- [hipótesis] Lo que dice el propio juego (avisos, trofeos, subtítulos de NPC, mensajes del chat en pantalla) da contexto sin explicar nada: dejarlo visible.
- [hipótesis] El editor del streamer marca el clímax con zooms, rótulos ("ELIMINADA") y memes. Si hay uno cerca, el remate está ahí.
- [propio, IlloJuan #9, 8 dic] En directos sin editar (6 h, sin heatmap), el scout solo encontró 2 de los 4 elegidos (inventor y cadáver). La carrera y la excavadora salieron de leer la transcripción entera. Descartados por remate débil o poca reacción: caimán (oscuro), gafas de Jason (chiste repetido), clon (habla poco), súplex del queso (casi todo NPC), Capri (1 min de diálogo antes de la acción).
- [propio] Los comentarios con minuto corrigen hechos ("no era un cadáver, era un M7 noqueado"). Leerlos antes de escribir el título.
- [propio, 9 dic] En los vídeos editados de Rubius (14 dic de antigüedad), el scout acierta los temas, pero el mejor momento lo da la imagen: el tigre de la furgoneta salía 6.º (comentario de 1 like). Con fauna, NPC que se tuerce y el influencer del tráiler, la elección coincide con las familias del estudio de virales.
- [propio, 9 dic] Antes de cortar se busca si ya existe el Short (`ytsearch`): ninguno de los 5 elegidos estaba subido, aunque los vídeos tenían 8 y 14 días.
- [propio, Auron #9 y #10, 14 dic] **El remate se mira a 4 fps antes de titular.** En «Jason, separémonos» Auron dice «aunque la haya matado», como si Lucía hubiera atropellado a Jason, pero los fotogramas muestran que lo arrolla otro coche al cruzar. El título cuenta lo que se ve («no dura ni 10 segundos»), no lo que cree el streamer.
- [propio, Auron, 14 dic] En los vídeos editados de Auron el scout no sacó ni el momento del título (la abducción del alien) ni el pico máximo del heatmap («separémonos», 1,0). Salieron de leer la transcripción entera y mirar los picos del heatmap con hojas de fotogramas.
- [propio, Auron, 14 dic] El comentario con minuto más votado (53 likes) era un **contraste entre dos minutos**: «hoy juego serio» (1:25) → atropella a Jason (12:32). Se monta con un solo corte y el gancho explica el salto («11 MINUTOS DESPUÉS»). Si los dos trozos están en tramos distintos, se unen antes en un archivo (ver `receta.sh` de ms1bhNLXJk4).

## Primer segundo y gancho
- [usuario] Gancho en 2 líneas, MAYÚSCULAS, entre la cam y el gameplay.
- [usuario] Tipos aprobados: pregunta ("¿SE PUEDE…?"), curiosidad ("…Y PASÓ ESTO", "…Y VOLVIÓ"), "ESTO PASA SI…", resultado ("SE ROBÓ UN AVIÓN").
- [ref 15/15] **Cara visible en el primer fotograma.** Corrige la hipótesis "acción > cara quieta": en las referencias, el grupo "cara" tiene la mediana más alta (6,0 M; acción 2,0 M; texto 1,4 M). Nunca abrir con un plano del editor sin cam: si la historia empieza en uno, adelantar un plano con cam.
- [ref 12/15] Se oye la voz en ≤1 s. [ref 11/15] La situación queda planteada en ≤3 s, en 5 de 6 casos con una frase de curiosidad del streamer ("me pasa algo…", "hay algo aquí que me preocupa"). Empezar el corte en esa frase.
- [ref 6/6] Cuando hay gancho de texto, dura ≥4 s (3/6 todo el vídeo), tiene una mediana de 6 palabras y va en la unión o en el centro. [ref 0/6] Ninguno es una pregunta. → A/B: `--hook-secs 5` frente a 3. Las preguntas quedan como prueba, no como norma.
- [ref 0/5] El top 5 no lleva gancho de texto: el gancho lo pone el momento elegido. Para un canal nuevo se mantiene y se mide con A/B.
- [ref 1/6] Tipo nuevo de gancho: la **cita del remate** (la frase que el streamer dirá al final, p. ej. "OYE A MI NO ME GRITES").

## Ritmo
- [usuario 6 dic, DjMaRiiO «Mandy, el fregadero»] **Cortes que le gustan:** se queda solo con las frases del streamer que cuentan la historia (anticipa → avisa → reacciona) y salta todo lo demás, incluso dentro del mismo tramo (`--keep` con 5–9 tramos). El final es **su frase**: "TikTok, ahora me estáis viendo a mí solo", "sabía que podrías comértela… ah, no, camelarlo". Pidió una parte 2 con el mismo estilo.
- [usuario 8 dic, IlloJuan] **Muchos cortes = sin continuidad:** descartó 2 shorts hechos con 7–8 tramos ("hay muchos cortes, no hay continuidad… que sean continuos y naturales"). Rehechos como un solo tramo continuo, con inicio y final en pausas reales. Regla vigente: continuidad primero, `--keep` solo para un bloque muerto claro.
- [usuario 6 dic] **Que no se note forzado:** rechazó una parte 2 con cortes a media palabra, una frase suelta de la escena anterior y un final en pregunta sin respuesta. Cortar en pausas, mantener la lógica del diálogo tras cada salto y cerrar con la respuesta (pregunta → remate).
- [usuario 6 dic] **La escena clave del juego se ve entera** (Mandy enfadándose y yéndose): descartó la versión que cortaba justo cuando se iba. Los cortes van en las reacciones de después, no dentro de la escena. Si así pasa de 60 s, vale (hasta 3 min).
- [usuario] Cortes en salto para quitar tiempos muertos (trayectos, despegues largos, silencios).
- [ref 10/15] Pocos cortes: mediana de 0,34 cortes/10 s. Manda la toma continua de la reacción; lo nuevo lo aportan la voz y el juego, no el montaje. → "Nada de ~4 s sin novedad" se refiere al contenido (frase o acción), no a hacer cortes.
- [ref 3/15] Zoom a la cara en el pico de la reacción (siempre en clips de Rubius) → A/B con `--punch-in`.

## Duración, final y partes
- [usuario 15 dic] **Ni muy corto ni cortado a medias.** Descartó el QR de Auron de 19 s («muy corta, métele chicha») y la huida de 57 s que acababa en «y me llama Lucía» sin enseñar por qué le perseguía la policía. Rehechos: el QR con los dos códigos (59 s) y la huida en 2 partes con su remate cada una (la pelea que lo provoca y la huida a nado). Antes de cerrar un clip: ¿se entiende el porqué? ¿La última frase cierra algo o abre otra cosa?
- [ref 14/15] ≤60 s, en dos grupos: 9–36 s y 50–60 s. Los 3 más vistos duran 31, 50 y 33 s. Un remate que se cuenta en 10–30 s no se rellena.
- [usuario 6 dic, corrige la regla del 24 nov] **Nada de partes para alargar.** Primero se recorta a ≤60 s. Solo hay partes (máx. 3, ≤59 s, "PARTE n/m" y "SIGUE EN LA PARTE n »") si la historia no cabe sin perder el remate y cada parte tiene su mini-remate (el scout lo marca con 2 o más picos).
- [ref 0/15] Partes, suspense o llamada a la acción en las referencias (las partes son el 0,5 % de 1.747 Shorts). En las 2 series de Rubiuh Shorts, la parte 2 tuvo más vistas que la 1. → Nuestras series son una apuesta propia: medir la parte 2 frente a la 1.
- [usuario] Cerrar en una frase citable del streamer ("Una estrella", "Se vienen seis, chicos", "RIP Lucía").
- [ref 8/15] Termina en el remate. [ref 11/14] Corta ≤3 s después de que empiece la última frase (mediana 2,2 s).
- [ref 0/15] Cold open (empezar por el remate) → solo como A/B (`--cold-open`).

## Títulos y descripción
- [usuario 6 dic] **Descripción con gracia:** una frase que cuente lo que pasa con una cita del streamer (`--descripcion`), no solo el título. Ejemplo: "Pausa el juego por unos «gritos»… Según él, solo se estaban comiendo «una tarta de queso» 🍰😂".
- [usuario 9 dic, corrige el 6 dic] **Clickbait real:** la intriga y la exageración valen para ganar visitas ("…Y PASÓ ESTO", "acaba fatal 💀"), pero lo que se insinúa tiene que pasar en el clip y estar a la altura. Prohibido prometer lo que no ocurre, inventar frases o afirmar hechos falsos. Se anota el segundo con `--promesa`.
- [ref 12/15] El título lleva el nombre del streamer (rinde más en 4 de 6 canales). [ref 13/14] Es una afirmación en presente de 7–12 palabras (los de ≤6 palabras rinden menos en 8 de 10 canales). [ref 0/15] Ninguno es una pregunta.
  - Formato: "Rubius roba un caza de la base militar de GTA 6 ✈️💥".
- [ref 9/15] 1–2 emojis al final y 2–3 hashtags (#streamer #gta6). Sin listas largas.
  - Hoy la plantilla pone 6 (`#GTA6 #GTAVI #GTA #gaming #viral #<streamer>`, más `#shorts` en YouTube). [hipótesis] Bajar a 3 → A/B cuando haya métricas.
- [prueba del usuario, 15 dic] **#react y #reaction** añadidos a mano en el último short de Auron que subió (los demás llevan solo los 6 de siempre). Medir a los 3–7 días frente a los otros de Auron: vistas, % desde Para Ti/búsqueda y seguidores ganados. Si gana, se añaden a la plantilla de `publish.py`.

## Formato
- [usuario 14 dic] **Mejor una cam más pequeña y nítida que una grande pixelada.** Con Auron (cam de ~300 px en origen) el usuario vio la franja estirada «muy pixelada» y eligió la cam al 65 % sobre fondo desenfocado (`cam_escala`) frente a solo limpiar y enfocar.
- [usuario] Facecam arriba y gameplay abajo, 60 fps, −14 LUFS; los planos del editor sin cam a pantalla completa sobre fondo desenfocado.
- [usuario] Subtítulos karaoke en MAYÚSCULAS con la palabra activa en amarillo y los tacos censurados (J*DER). Los de YouTube (`--subs-vtt`) fallan menos que Whisper "small", pero hay que revisarlos.
- [usuario] Crédito (@streamer) en la cam y el enlace al vídeo original en la descripción.

## Formato (referencias)
- [ref 13/15] Cam arriba (mediana 36 % del alto; la nuestra, 33 %) y juego abajo. [ref 0/15] Fondo desenfocado y barra de progreso: los dos son una diferencia propia y solo van en A/B. Nuestros planos del editor sobre fondo desenfocado nunca van en el primer segundo.
- [ref 4/15] Subtítulos, todos en minúsculas. 4 de los 5 más vistos no llevan. → Nuestro karaoke en MAYÚSCULAS (aprobado) se mantiene. Hipótesis: ayuda cuando el audio es confuso o hablan varios.
- [ref 5/5] El top 5 tiene la fuente a 60 fps (2/10 en el resto) → mantener los 60 fps.

## Referencias
Detalle completo en `aprendizaje/referencias.md`: 15 Shorts de 7 canales, 45 M de vistas, medidos el 24 nov 2026. 8 de los 15 son de Rubius y su entorno, y solo 2 de GTA. Los clips de GTA VI en español todavía no tienen un canal que domine.

## TikTok: fuera del Para Ti
- [usuario 11 dic] 4 vídeos subidos a TikTok sin recomendación ("no apto para el Para Ti"): yate (turistas en tanga + "zorra"/"putita"), influencer del puente (antesala de una caída mortal), inventor (disparar a un hombre en calzoncillos, "en los huevos") y Mandy (bikini + insinuación sexual). Cada uno choca con un apartado "FYF ineligible" de las normas 2026H2 (detalle y semáforo en `SKILLS_GTA6_SHORTS.md` §1). → Filtro TikTok al elegir el clip; `scout.py` marca la columna "TikTok ⚠".
- [propio] Los que sí se recomendaron (Uber, tigre, excavadora, carrera, cadáver) no tienen cuerpo, sexo, susto ni violencia en primer plano: el riesgo está en el tema del clip, no en el canal.
- [usuario 11 dic] "Caídas, accidentes y disparos son la esencia de GTA 6": se siguen haciendo. Solo se evita lo gráfico (sangre, ejecución a quemarropa), el suspense de "va a morir" sin chiste, los sustos con grito y el cuerpo o sexo. Tiros, choques y caídas con cachondeo = verde. Después, sobre las ejecuciones a quemarropa o con sangre y los sustos con grito: "déjalos, esa es la esencia de GTA" → se hacen y van a todas las redes (amarillo: cuidar el montaje y el texto). Solo el cuerpo o sexo y los insultos sexuales quedan en rojo para TikTok.

## Canales de clips (estudio del 13 dic, `aprendizaje/referencias_canales.md`)
- [ref 886 vídeos] Los **compartidos** son lo que más separa a los que despegan (×2,6); los comentarios no (×1,0). Pregunta al elegir: ¿se lo mandarías a un amigo?
- [ref] **Opinión sobre un tema caliente de GTA**: ×47 frente a jugar en el canal de Auron, y 321 mil de mediana en Twitchparida. [hipótesis] Probar 1 de cada 3.
- [ref] **48 h de vida** por vídeo en TikTok. «Parte N», 0,09× su cuenta (n=5).
- [propio n=23, 14 dic, corrige el 13 dic] **Nuestros clips no son planos: los aplana el montaje.** En DaniRep, 1,4 subidas fuertes cada 10 s en el original y 0,2 montado (virales, 0,7), porque `loudnorm` comprime al subir el volumen. **Aplicado el 14 dic (usuario):** ganancia fija a −16 LUFS + limitador a −2 dB; conserva 1,25 de 1,42 (antes, 0,56). [hipótesis] Más reacción audible = más retención y compartidos: comparar en TikTok los nuevos (`"audio": "ganancia_fija"`) con los de antes. Detalle en `aprendizaje/shorts_publicados.md`.
- [propio, 14 dic] IlloJuan es el que menos sube la voz (1,1 cada 10 s; Rubius, 1,9) y tiene 3 de nuestros 4 mejores TikToks: más gritos no es más vistas.
- [ref] Un seguidor cuesta ~3.600 vistas en un canal de clips. Convierten mejor los que siguen la historia de una persona (n=3).

## Publicación
- [usuario 12 dic] **YouTube, 1–2 al día** en vez de tandas: 38 Shorts subidos hasta de 10 en 10 suman 126 vistas, cuando los mismos clips hacen 8–14 mil en TikTok. [hipótesis] Que la tanda sea la causa: se mide comparando las vistas a los 3 días de los espaciados con los anteriores.

- [propio, 14 dic] **YouTube sigue parado:** 0 vistas en los 9 Shorts salidos desde el 11 dic, también en el primero espaciado (casi 7 h después). Falta mirar las impresiones en YouTube Studio.

## Historial
- 2026-11-24: creado con lo aprendido en los 9 shorts de ElRubius ("Conseguí 6 Estrellas en GTA 6") y la primera pasada del scout.
- 2026-11-25: añadidas las reglas `[ref]` del estudio de referencias. Corrige "acción > cara" (gana la cara) y deja como A/B el gancho de ≥4 s, las preguntas, el cold open, la barra y las partes.
- 2026-12-06 (noche): tanda de DjMaRiiO (8 shorts aprobados de 10). Aprendido: cortes con solo las frases que cuentan la historia y final en su frase, descripciones con cita, foto de quien nombra (`--imagen`), y que la cam del streamer cambia de sitio (`--facecam`, `--cam-tramo`). Los de música (Pepas, Anuel, Bad Bunny) le gustan pese al riesgo de Content ID.
- 2026-12-06: primera métrica propia (TikTok: los sueltos ganan a las partes) y feedback del usuario: calidad antes que cantidad, sin clickbait, nada de partes para alargar. Corrige la regla de partes del 24 nov.
- 2026-12-08 (noche): IlloJuan GTA VI #9 (6 h), revisado entero (transcripción, 357 comentarios y 16 previas). Salen 4 sueltos, como mucho con un corte cada uno: cadáver (39 s), inventor (47 s), carrera (59 s, radio) y excavadora (68 s, sin cortes). Pendiente del visto bueno del usuario.
- 2026-12-09: el Uber pasa de 8.000 vistas en TikTok. El usuario cambia la regla: clickbait sí, pero real. Se lanza un estudio de clips virales de GTA 6 (TikTok y YouTube).
- 2026-12-09 (tarde): estudio de clips virales de GTA VI (YouTube y TikTok). Gancho de 4,5 s por defecto, §8 ampliado (Lucía, realismo, fauna, rapidez, comentario fijado, originalidad) y duración por red pendiente de decisión.
- 2026-12-09 (noche): dos versiones por short (`--larga`). Los 4 de IlloJuan quedan con la normal para YouTube (38–47 s) y la larga para TikTok (68–75 s).
- 2026-12-09 (noche): 3 vídeos más (Rubius ×2, Vegetta). Salen 5 shorts, 4 de ellos con versión larga: tigre, rango psicópata, influencer del puente, bebé alien y cangrejo gigante. Primer short de Vegetta777 (cam calibrada).
- 2026-12-10: los 4 de IlloJuan (largos) pasan de 8–14 mil en TikTok en <1 día; descripción corta para TikTok/IG/FB en publish.py.
- 2026-12-10 (noche): recopilación "IlloJuan día 11" de Paconi Ediciones. Salen 4: helicóptero aplastado por una camioneta (21 s, sin larga), portal a Vice City, esqueleto de leviatán y ritual con Lucía (los 3 con larga). Easter eggs y sustos (§8). Nuevo: `--facecam paconi`, `--cam-umbral 30` y `--completo` para la cam ampliada por el editor, y ganchos partidos tras "…".
- 2026-12-11: normas de TikTok leídas (2026H2). 4 vídeos fuera del Para Ti por cuerpo/sexo, violencia de ficción, antesala de accidente e insultos sexuales. Nuevo semáforo en SKILLS §1 y columna "TikTok ⚠" en `scout.py`. El ritual (pendiente de revisión) es rojo por el susto.
- 2026-12-11 (noche): primeros de DaniRep (2 vídeos editados). Del robo del Pegassi Infernus sale la primera serie de 3 partes desde el 6 dic (cada parte con su remate: salto desde la comisaría, el coche vuelca, lo endereza «a lo bestia»), y del Modo Historia #24, Jason humillado en el aeropuerto (debate del "aura" en comentarios). Descartado el «LO DIJO: GRAND THEFT AUTO» (comentario más votado) porque DaniRep no reacciona. YouTube bloqueó con "no eres un bot" hasta usar las cookies de Opera GX (el usuario lo cerró).
- 2026-12-12: el chat del directo entra en `scout.py`. Probado en el día 1 de DjMaRiiO (12 h, 247 mil mensajes): el 55 % de los minutos citados en comentarios cae en el 10 % más alto del chat (al azar, 10 %), y Pepas, Anuel, Mandy p1, Bad Bunny y la escena tapada están en el 1 % superior. Fallan Mandy p2 y el club (percentil 87–90). Los comentarios con minuto mandan; el chat encuentra lo que nadie citó. Las respuestas a comentarios casi no aportan minutos (6 en 3 vídeos): no se leen.
- 2026-12-12: métricas de YouTube (126 vistas en 38 Shorts) y reparto a 1–2 al día. DaniRep "Primer atraco millonario": 4 sueltos con remate de NPC (borracho en el Lamborghini 23 s, «no creo que explote» 43/66 s, joyería con la policía al lado 37/62 s, «¡Gracias! ¡Nos vemos!» 32 s). Sin partes: cada atraco es una historia cerrada.
- 2026-12-13: el usuario aprueba los 4 del atraco, pero pide **alargar un poco** «no creo que explote» (43 s, con un salto de 17 s de la tienda al coche). Rehecho a 59 y 74 s: se añade el planteamiento irónico de antes («otra cosa es que alguien dispare contra el cristal») y la tensión de en medio («vienen, vienen, vienen»). [usuario] No recortar hasta los ≤45 s si por el camino se pierde planteamiento o tensión: hasta 60 s en YouTube.
- 2026-12-13: el usuario pregunta cómo ganar seguidores y aprueba probar un formato propio: «mismo momento, 3 streamers». Nº 1: el ritual de Lucía con Willyrex, IlloJuan y Vegetta (29 s; larga, 62 s), con el susto sincronizado. [hipótesis] dará más comentarios y visitas al perfil que un clip suelto. Pendiente del visto bueno.
- 2026-12-14: resumen de los 43 shorts publicados en `aprendizaje/shorts_publicados.md` (fichas, lecciones y cómo rehacerlos) y borrado de sus vídeos. Al medir los originales aparece que `loudnorm` aplana los picos.
- 2026-12-14: primer autor nuevo desde DaniRep: **AuronPlay** (GTA 6 #9 y #10, editados, 1–1,2 M de vistas). 4 shorts: la abducción del alien (59/71 s), el salto del puente (52/65 s), «separémonos» (33 s) y «un poquito de seriedad» → atropella a Jason (52 s). Un insulto sexual en mitad de la abducción se quitó con un corte en el destello (silenciarlo tapaba la voz de Jason). La cam ampliada por el editor no se detectaba: `--cam-umbral 38`.
- 2026-12-15: **TikTok, 8–14 dic** (captura del usuario): 69,3 mil vistas (+566 %), 5,8 mil me gusta (8,4 %), 131 compartidos, 21 comentarios (0,3/1.000), 386 visitas al perfil (5,6/1.000, antes 2,3), **125 seguidores** en total, $0 de recompensas. Picos: 10 dic ~28 mil (largas de IlloJuan) y 12 dic ~18 mil; los días sin tanda ya no bajan de ~7 mil. [propio] **El perfil convierte (~32 % de las visitas al perfil siguen); falla el paso del vídeo al perfil.** Palancas: series de 2 partes, comentario fijado con pregunta y repetir streamer. Seguimiento en `road_to_10k.md`.
- 2026-12-17: estudio de IlloJuan, DaniRep y Auron en YouTube (sus canales y los Shorts de quienes los recortan) → `estudio_streamers.md`. A 4 semanas del lanzamiento, lo que más rinde de cada uno es **su opinión sobre GTA 6** (GOTY, «¿13 años para esto?», GTA 5 vs 6: 30–150 mil), los **fallos con remate inmediato** y las **recopilaciones numeradas de varios streamers**; las «primeras veces» ya no despegan. Cada vídeo largo tiene 5–15 canales recortándolo en 24–48 h: llegar pronto. Nuevas categorías: `opinion`, `fallo`, `recopilacion`.
- 2026-12-17 (tarde): herramientas para ir del enlace al clip: `scripts/clip.py` (novedades de cada streamer, transcripción por bloques o palabras, hojas de fotogramas con el minuto del vídeo, Whisper, unir tramos, sugerir `--cam-umbral`) y el scout añade comentarios más votados, picos del heatmap sin candidato (habría encontrado «separémonos», 51:21), opiniones sobre el juego y `transcripcion.txt`. Guía: `de_enlace_a_clips.md`.
- 2026-12-17 (noche): primera prueba de las herramientas con IlloJuan GTA VI #11 (7 h 42). Era el mismo directo que el «Día 11» de Paconi, del que ya habían salido 4 shorts: lo nuevo sale de los comentarios con minuto. Serie de 2 «el easter egg maldito» (`--category fallo`): el helicóptero que le cae encima (55/66 s) y, una hora después, el helicóptero «de la suerte» que se estrella en los cables (59/67 s). [propio] Un comentario-lista de 6 minutos con 74 likes inflaba 6 candidatos y les ponía el aviso de drogas («cocazo»): el scout ahora reparte su peso y solo usa su línea.
- 2026-12-17 (noche): el usuario pide más clips del GTA VI #1 de IlloJuan (3 h 54, 5,1 M). Repasado con el scout nuevo: lo que queda es admirar el juego sin remate. [propio] **Los «detalles» que señala el streamer no sirven si no se ven en el móvil**: la gaviota, el perro o Jason tapándose el sol se descartaron porque van lejos o con el juego en pausa. Sale una recopilación de la radio latina (6 trozos con `clip.py juntar`; el propio juego enseña la emisora y la canción al cambiar de radio). El «Grand Theft Auto, ¡lo dijo!» (2:37:10) se descartó: no se oye quién lo dice; mejor como formato de varios streamers.
