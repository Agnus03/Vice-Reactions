# Vice Reactions: manual del canal (shorts de GTA VI)

Canal **Vice Reactions** (`@vice_reactions`) en YouTube, TikTok, Instagram y Facebook. Clips de streamers jugando a GTA VI (ElRubius, DaniRep, Westcol, DjMaRiiO, Speed…).

**Este es el manual vigente: lo aprendido manda aquí.** Orden de lectura antes de hacer shorts:
1. este manual;
2. la skill `enganche` (checklist de cada short);
3. la skill `gta-shorts` (comandos y opciones);
4. `aprendizaje/estudio_streamers.md`: qué sacar de cada streamer (IlloJuan, DaniRep, Auron), qué formatos rinden ahora en los Shorts de GTA 6 y sus vídeos pendientes.
5. `aprendizaje/de_enlace_a_clips.md`: guía paso a paso desde que llega un enlace (según su tipo) hasta la cola, con `scripts/clip.py` (texto, hojas, Whisper, unir tramos, cam, novedades) y los problemas conocidos.

`aprendizaje/patrones.md` guarda la evidencia de cada regla y su historial. Última actualización: **17 dic 2026**.

---

## 1. Reglas vigentes

### Calidad antes que cantidad
- **Mejor 3 shorts buenos que 12 flojos.** De cada vídeo fuente solo salen los momentos fuertes. `scout.py` ya filtra: por defecto deja como mucho 8 candidatos y solo los que tienen al menos el 40 % de la puntuación del mejor (`--top` y `--min-score`).
- **Lo primero, historias sueltas y completas de ≤60 s**: planteamiento → remate → reacción. Son las que mejor funcionaron (ver §2).
- **Duración por red** (estudio del 9 dic):
  - **YouTube:** ≤45 s, mejor 10–35 s, y nunca más de 60. De los 100 Shorts de GTA VI más vistos, ninguno pasa de 60 s, y los de 61–90 s rinden 0,30 veces la mediana de su canal.
  - **TikTok:** admite 61–90 s sin pérdida (mediana relativa 1,00), y solo lo que pasa de 1 min cuenta para Creator Rewards. Si la historia da para ello sin relleno, versión de 61–75 s para TikTok; si no, la corta.
  - **Dos versiones por short (el usuario lo aprobó el 9 dic):**
    1. Primero la normal: `render … --queue`. Crea el `.json` y va a YouTube.
    2. Después la larga, con el mismo `--name` y `--larga` (sus propios `--start/--end/--keep`). Se guarda como `<name>_larga.mp4`, con su `.ass` `<name>_larga.ass`, y se enlaza en el `.json` como `video_larga`.
    3. `publish.py` sube la larga a las redes de `version_larga_en` (`publish_config.json`: TikTok, Instagram y Facebook) y la normal a YouTube.
    4. `carpeta` deja la larga numerada para subirla a mano y la normal en `youtube_auto/`. Al publicarse se borran las dos.
    5. `revisar` muestra las dos.
  - La larga no se rellena: se gana con el planteamiento completo (p. ej. la venta antes del "Crimen denunciado") o con un cierre extra ("le he dado en la pierna y ha muerto"). Si la historia no da para más de 60 s, no se hace.
- **Partes solo si la historia no cabe sin perder el remate y cada parte tiene su propio mini-remate.** Nunca para alargar ni para sacar más vídeos. Máximo 3.
  - El scout lo indica: marca cada arco como `suelta` o `larga`. En los largos propone partes solo si encuentra 2 o más picos separados; si no, propone **recortar a ≤60 s**.
- Un candidato vale si en 1–2 s se entiende qué pasa, tiene escalada, el remate se ve en pantalla y la reacción del streamer está entera.

### Clickbait real (usuario, 9 dic 2026: "está bien para ganar visitas, pero que sea un clickbait real")
- **Se permite y se busca el clickbait, siempre que se cumpla.** Vale la intriga ("…Y PASÓ ESTO", "acaba fatal 💀", "NADIE SE ESPERABA EL FINAL"), la exageración, el misterio y la emoción fuerte. El short más visto del canal (Rubius y el Uber, >8.000 vistas en TikTok) usa justo eso: gancho "PIDIÓ UN UBER EN GTA 6 Y PASÓ ESTO" y título "…y acaba fatal 💀".
- **Clickbait real = lo que se insinúa pasa de verdad en el clip**, y el remate está a la altura de la intriga. Si el gancho dice "y pasó esto", lo que pasa tiene que ser fuerte.
- **Prohibido el clickbait falso:**
  - prometer algo que no ocurre o que ocurre en otro clip;
  - inventar frases del streamer;
  - afirmar como hecho lo que es falso (el "cadáver" que era un M7 noqueado va entre comillas, como palabra suya).
- **Prueba:** antes de renderizar, anota el segundo en el que se cumple la intriga y pásalo con `--promesa SEG`. Se guarda en `aprendizaje/shorts.jsonl` y el render avisa si cae fuera del clip. El scout da la "promesa" de cada candidato (su pico).
- El crédito va siempre: el @ en el vídeo y "Vídeo completo: URL" en la descripción.

### Normas de TikTok: que el clip pueda salir en el Para Ti (usuario, 11 dic 2026)
**Por qué:** 4 vídeos subidos a TikTok no se recomendaron nada ("no apto para el feed Para Ti"): `rubius_psicopata_yate`, `rubius_influencer_puente`, `il_inventor_rodilla` y `dj_mandy_fregadero`. No se borran ni penalizan la cuenta, pero solo los ven los seguidores. Fuente: Normas de la Comunidad de TikTok (versión 2026H2, en vigor desde el 24 sep 2026) y sus apartados "FYF INELIGIBLE": tiktok.com/community-guidelines/en/ (Sensitive and Mature Themes, Safety and Civility, Mental and Behavioral Health, Integrity and Authenticity, Regulated Goods).

**Lo que deja un vídeo fuera del Para Ti aunque sea ficción.** GTA 6 es fotorrealista y la moderación automática no distingue bien juego de realidad.
| Tema | Qué dice la norma (FYF ineligible) | Ejemplo nuestro |
|---|---|---|
| Cuerpo y sexo | Exposición corporal significativa (bikini tipo tanga, ropa interior), "encuadre sexualizado" (la cámara se centra en culo, pechos o entrepierna), actos o insinuaciones sexuales. En ficción, en algunas regiones. Lenguaje sexual explícito | Turistas en tanga en el yate, con planos de culo; Mandy en bikini con "niños, iros, que sé cómo acaba esto"; inventor en calzoncillos |
| Violencia gráfica de ficción | "Fictional graphic incidents, violence, or injury": disparar a alguien indefenso, ejecuciones, sangre, cadáveres en primer plano | Disparar a un hombre en calzoncillos con las manos en alto |
| Antesala de un accidente | "The build-up to a serious injury or accident, even if the injury itself isn't shown": el suspense de alguien a punto de morir. No es el choque o la caída en sí (el caos cómico se recomienda sin problema) | El influencer colgando "a cinco centímetros de una muerte segura" hasta que se cae |
| Sustos | "Content that may shock users due to visual and/or audio effects (e.g. jump scare)" | El grito y Lucía poseída del ritual (`il_ritual_lucia`) |
| Insultos y lenguaje hostil | Lenguaje hostil y soez dirigido a una persona ("zorra", "putita"), y comentarios sobre partes del cuerpo | "¿Quién ha sido la zorra…?", "¡ve a que tu madre te dé teta, p*tita!" |
| Actividades peligrosas | Retos o acrobacias de no profesionales con riesgo de daño (en ficción, si parece que lo promueve) | El influencer haciendo el reto por una foto |
| Armas y drogas | Mostrar o promocionar armas de fuego y drogas (la ficción se permite si no da acceso real) | Riesgo bajo, salvo que el arma o la droga sean el tema del clip |
| Contenido no original | "Reused or unoriginal content without creative edits", "clips that show someone else's watermark or logo" | Lo cubre nuestro montaje (cam + juego, gancho, subtítulos). Nunca dejar la marca de agua de otro editor ni la interfaz de TikTok LIVE |

**La violencia es la esencia de GTA y se sigue haciendo toda** (usuario, 11 dic: "es divertido, es la esencia del GTA 6… déjalos"): tiros, caídas, accidentes, ejecuciones a quemarropa, sangre y sustos con grito. Se eligen igual y van a todas las redes. Riesgo asumido: TikTok puede dejar alguno fuera del Para Ti (la norma nombra la violencia gráfica de ficción, la antesala de un accidente y los jumpscares). El montaje lo reduce.

**Semáforo al elegir el clip** (`scout.py` marca la columna **TikTok ⚠** con las palabras del tramo; es un aviso para cuidar el montaje, no un veto):
- 🟢 **Verde:** caídas, choques y atropellos con cachondeo (el helicóptero aplastado, el Uber que "acaba fatal"), tiroteos y persecuciones, explosiones, NPC que la lía, realismo y física, fauna, easter eggs, radio, glitches, Lucía y la pareja sin insinuación. El Uber (>8.000 vistas) y los IlloJuan del 9 dic (8–14 mil) son verdes.
- 🟡 **Amarillo, se hace pero cuidando el montaje:** ejecuciones a quemarropa, sangre, sustos con grito, alguien a punto de morir, drogas nombradas, tacos (ya van censurados). Para que TikTok lo recomiende:
  - el primer segundo es la cara o la situación, no la sangre ni el susto;
  - que la cámara no se quede en el herido o el cuerpo: se pasa enseguida a la reacción del streamer;
  - el clip acaba en la reacción (la risa, el "¿qué es este juego?"), no en el cadáver;
  - el texto cuenta el chiste, no la violencia ("una camioneta NO FRENA 💀" sí; "disparar en los huevos", "muerte segura" o "psicópata" como reclamo, no).
- 🔴 **Rojo, solo YouTube o recortar lo que lo provoca:** cuerpo o sexo como tema o como plano (tanga, culos, ropa interior, insinuación sexual) e insultos sexuales como frase clave ("zorra", "p*tita"). Es lo único que no es esencia de GTA y lo que más corta el alcance.
- **Texto:** sin palabras sexuales en gancho, título y descripción ("huevos", "teta", "zorra"). TikTok usa el texto para deducir la intención.
- **Si ya está subido y sale "no apto para Para Ti":** en TikTok, Estado de la cuenta → el vídeo → **Apelar**, diciendo que es ficción de un videojuego. Si lo rechazan, se deja (no se resube igual).

### Continuidad primero (IlloJuan, 8 dic 2026: el usuario descartó los 2 shorts por "muchos cortes, no hay continuidad")
- **Por defecto, un solo tramo continuo, sin cortes dentro**, como hace gta6-clipper: empieza en la frase que plantea la historia y acaba justo después del remate, las dos veces en una pausa real del audio (mirar el RMS cada 100 ms y no solo el VTT). Margen: unos −0,25 s antes de la primera palabra y +0,3 s después de la última.
- `--keep` solo para quitar **un** bloque muerto claro (más de 5 s sin nada) o una interrupción ajena a la historia. Nunca 7–8 tramos para quedarse con "las mejores frases": el resultado se nota a saltos.
- Las pausas cortas (1–3 s) de nervios o mientras pasa algo en pantalla se quedan: son naturales.
- Con música con derechos (radio), el tramo continuo tiene que caber en ≤60 s. Si no cabe, se elige otro inicio y no se recorta por dentro.
- **Antes de elegir tiempos, comprobar que la sección está sincronizada** (§3, casos especiales): un desfase de 7–10 s hizo que todos los cortes cayeran a media frase.

### Cortes y final (lo que más le gustó al usuario, DjMaRiiO «Mandy, el fregadero»)
- Solo las frases del streamer que cuentan la historia, en orden: anticipa → avisa → reacciona. Funcionó con DjMaRiiO en una cinemática larga (`--keep` con 5–9 tramos), pero **con IlloJuan el usuario lo rechazó por falta de continuidad**: mira «Continuidad primero» y recorta por dentro solo si de verdad hace falta.
- **La escena clave del juego se ve entera, sin cortes** (el usuario descartó una parte 2 que cortaba cuando Mandy se iba). Los cortes, solo en las reacciones de antes y después. Si así pasa de 60 s, se acepta (YouTube admite hasta 3 min sin música con derechos).
- **Que no se note forzado** (el usuario rechazó una versión así):
  - cada corte cae en una pausa real, nunca a media palabra (mirar los tiempos de palabra del VTT);
  - tras un salto, la frase siguiente tiene que seguir la lógica del diálogo ("¿por qué no te gusto?" → "tienes que decírmelo");
  - si alguien pregunta algo, el final responde ("¿puedo saber el por qué?" … "porque entra por Mandy");
  - el render ya funde 40 ms el audio en cada corte.
- **El final es su frase**, la más citable ("ahora me estáis viendo a mí solo", "ah, no, camelarlo"). Sin colas.
- Si la historia sigue y el usuario quiere más, parte 2 con el mismo estilo (`--series X --part 2 --parts 2`), y la parte 1 se re-renderiza como 1/2 con "SIGUE EN LA PARTE 2".

### Gancho, primer segundo y final
- La cara del streamer se ve en el primer fotograma. Nunca abrir con un plano del editor sin cam, un menú o negro.
- **La situación se entiende en el segundo 0**, por el gancho de texto o por la imagen, y la voz llega en ≤1 s si se puede. Lo ideal es empezar en la frase que la anuncia ("pídete un taxi", "¿qué pasa si…?"). En los virales de GTA VI, 20/28 llevan texto desde el segundo 0, aunque el remate llega a los 15 s de mediana.
- Gancho de texto: 2 líneas en MAYÚSCULAS, ≤28 caracteres por línea, **durante 4,5 s** (el render lo hace por defecto; mediana de los virales de GTA VI). Si es un POV o una etiqueta, puede ir fijo todo el vídeo.
  - **Lo que funciona:** nombrar la situación ("TIENE QUE DISPARARLE EN LOS HUEVOS") o el resultado ("UN RETROVISOR MATA A RUBIUS"), una promesa de prueba ("COMPRUEBA EL REALISMO…"), un POV que se entienda solo, o la pregunta de un personaje citada.
  - **Lo que no funciona:** la curiosidad vaga, salvo que el título la resuelva, y las preguntas al espectador que no tienen que ver con el clip (12 mil vistas).
- El final llega ≤3 s después de que empiece la última frase citable, sin cortar palabras. En series, "SIGUE EN LA PARTE n".

### Título, descripción y hashtags
- **Título:** el nombre del streamer y lo que hace, en presente, 7–12 palabras, con 1–2 emojis al final. Nunca una pregunta.
- **Descripción:** una frase con lo que pasa y una cita del streamer (`--descripcion`), con gracia y sin prometer nada que no salga. Después se añade sola:
  - el título;
  - "Créditos: @streamer";
  - "Vídeo completo: URL";
  - `#GTA6 #GTAVI #GTA #gaming #viral #<streamer>`, y `#shorts` solo en YouTube (`publish.py` lo quita en las demás redes).

### Formato técnico
9:16 (1080x1920) a 60 fps. Facecam arriba (1080x640) y gameplay abajo (1080x1280). Los planos del editor sin cam salen a pantalla completa sobre fondo desenfocado. Audio a −16 LUFS con **ganancia fija** y limitador a −2 dB, en AAC 256k 48 kHz. Nada de `loudnorm` ni compresores: aplastan los gritos y los golpes, que son la reacción (14 dic, `aprendizaje/shorts_publicados.md`). Subtítulos karaoke en MAYÚSCULAS con los tacos censurados (J*DER). Contenido +18 siempre con `--censor --beep` y "censurado" en el título.

---

## 2. Resultados reales

| Fecha | Red | Qué se publicó | Resultado | Lección |
|---|---|---|---|---|
| 6 dic 2026 | TikTok | Los 12 de Rubius ("Conseguí 6 Estrellas"), todos a la vez y públicos, subidos a mano | Los más vistos fueron **uber** (NPC, 55 s) y **excavadora** (física, 35 s), con ~100 vistas cada uno | Las historias **sueltas** rinden más que las partes de una serie. La muestra es pequeña (1 día, cuenta nueva): hay que confirmarlo |
| 6 dic 2026 | YouTube | Los 12, públicos y en automático (`publish.py`) | Pendiente de métricas | La cuota diaria dio para 10 subidas; las 2 últimas, al día siguiente |
| 9 dic 2026 | TikTok | Los mismos 12, 3 días después | **rubius_uber pasa de 8.000 vistas**: el que más revuelo ha tenido en el canal | Lo que tiene: interacción con NPC, el momento que la comunidad ya había votado (comentario con 466 likes), un solo tramo sin cortes de 55 s y gancho de intriga real ("PIDIÓ UN UBER EN GTA 6 Y PASÓ ESTO" / "…y acaba fatal 💀") |
| 9 dic 2026 | TikTok (cuenta) | 2–8 dic | 12,2 mil vistas (pico el 7 dic), **28 visitas al perfil, 0 comentarios**, 350 me gusta, 8 compartidos | Ven el vídeo, pero no van al perfil ni comentan: sin seguidores no se monetiza. Hay que trabajar la conversión |
| 9 dic 2026 | Instagram | IlloJuan billar y 4 de DjMaRiiO, a mano el 8 dic | 130–164 vistas cada uno en 1 día; Anuel, 4 (¿música bloqueada?) | Reparto parejo; la música funciona |
| 9 dic 2026 | YouTube | Canal, 28 días | 88 vistas, 0 suscriptores; top: excavadora (56) | YouTube apenas reparte. Ahí gana la física, no el Uber |
| 10 dic 2026 | TikTok | Los 4 de IlloJuan, versión larga (68–75 s), el 9 dic por la noche | Excavadora 14 mil, cadáver 12 mil, carrera 8,3 mil en <1 día; me gusta 4–9 % | Las largas de >1 min funcionan en TikTok. Descripción corta (título + 1 frase + crédito + 6 hashtags) |
| 12 dic 2026 | YouTube | Canal entero, 38 Shorts | 126 vistas, 0 suscriptores; 21 Shorts con 0 vistas. Sueltos 5,1 de media y partes 1,2 | Los mismos clips hacen 8–14 mil en TikTok: falla el reparto, no el clip. Con estas cifras, YouTube aún no dice qué tema gana. Probar 1–2 subidas al día en vez de tandas |

Detalle en `aprendizaje/metricas/`. Cada tanda nueva se apunta aquí y en `aprendizaje/patrones.md` como `[propio n=…]`.

---

## 3. Flujo de trabajo: del enlace al short publicado
1. **Enlaces:** el usuario los pega en `ENLACES.md`, en la sección de cada autor.
2. **Explorar sin descargar el vídeo:** `python scripts/scout.py --pendientes` → `creadores/<autor>/fuentes/<id>/momentos.md`.
   - Lee los subtítulos automáticos, los comentarios con minuto y el heatmap de YouTube.
   - Guarda los metadatos y comentarios en `info.json`, así que repetir no vuelve a pedirlos (`--refrescar` lo fuerza).
   - Desde el 17 dic también lista los **comentarios más votados**, los **picos del heatmap sin candidato** y las **opiniones sobre el juego**, y guarda `transcripcion.txt` (bloques de 10 s). Herramientas para el resto: `scripts/clip.py` (ver `aprendizaje/de_enlace_a_clips.md`).
   - **Los comentarios con minuto crecen con los días:** en el directo de IlloJuan `CVw3rkHNZ2M` había 24 el 8 dic y 72 el 12 dic. Si un vídeo se analizó recién subido, merece un `--refrescar` días después.
   - **Chat del directo (12 dic):** si el vídeo fue un directo en YouTube (DjMaRiiO, Vegetta), lee también el chat repetido y puntúa los picos de asombro, risas y mensajes (señal `Ch`). Al final de `momentos.md` sale **"Picos del chat que no están arriba"**: momentos que casi nadie citó en los comentarios, con lo que escribía la gente. Mirar 20–30 s antes del pico.
     - Tarda ≈1,5 min por hora de directo y se guarda en `chat.json` (solo cuentas y frases, sin nombres). `--sin-chat` lo salta.
     - Los vídeos subidos (IlloJuan, DaniRep, Rubius editado, recopilaciones) no tienen chat: ahí siguen mandando comentarios, heatmap y transcripción.
     - Son miles de peticiones: de uno en uno, y si YouTube pide "no eres un bot", parar y seguir otro día.
3. **Elegir:** primero las `suelta`, cada una con su promesa. Pasa la checklist de `enganche`.
4. **Descargar solo los tramos elegidos:** el comando está al final de `momentos.md` (un tramo por candidato, ±8 s, fusionando los que se solapan). Nunca el VOD entero.
5. **Renderizar:**
   ```
   python scripts/gta_shorts.py render creadores/<autor>/fuentes/<id>/sec_XXXX.mp4 --streamer <autor> --start … --end … --hook "…" --title "…" --promesa 21.5 --subs-vtt …/subs.es.vtt --vtt-offset XXXX --queue
   ```
   - Usa la GPU de forma automática; `--cpu` lo evita.
   - `--queue` **mueve** el short a la cola.
   - Revisa los subtítulos con `fix-subs` y vuelve a renderizar con `--subs-file`. Va rápido gracias a la caché.
6. **Revisar:** `python scripts/publish.py revisar --abrir` abre una página con los vídeos para marcar ✅/❌. El usuario pega el resultado y se ejecuta `publish.py approve …`.
7. **Guardar para subir luego:** `python scripts/publish.py carpeta --autor X <nombres en orden> --abrir` → `~/Videos/Vice Reactions/para_subir/<autor>_<fecha>/`.
8. **Publicar:** YouTube sale en automático (y Meta, cuando esté conectado). TikTok lo sube el usuario a mano (§6).
9. **Limpiar:** `python scripts/gta_shorts.py limpiar` (simula) → `limpiar --si`. Los vídeos ya publicados en todas sus redes se borran solos.

### Casos especiales (IlloJuan, 8 dic 2026)
- **Vídeos +18 (restricción de edad), solo con permiso del usuario:**
  - `scout.py … --cookies-from-browser "opera:C:/Users/andre/AppData/Roaming/Opera Software/Opera GX Stable"`; el comando de descarga de `momentos.md` ya lleva las cookies.
  - **Opera GX tiene que estar cerrado del todo**; si no, sale "Could not copy Chrome cookie database". Se le pide al usuario que lo cierre, nunca se le cierra el navegador.
  - Si lee las cookies pero sigue diciendo "age-restricted", hay que actualizar yt-dlp (`winget upgrade yt-dlp.yt-dlp`): con versiones viejas falla el reto JS de YouTube.
  - Estos vídeos no tienen heatmap: hay que usar `--comments 3000 --min-score 0.2` para ver más candidatos y luego filtrarlos leyendo la transcripción.
- **Las secciones descargadas empiezan ANTES de lo pedido.** `--download-sections` corta en el fotograma clave anterior; con AV1/VP9 la diferencia fue de −6,9 s y −9,9 s. Con el desfase, los subtítulos iban por detrás de la voz y todos los cortes elegidos con el VTT caían a media frase. El final sí es exacto. Por eso:
  - el comando de `momentos.md` nombra los archivos `sec_INICIO_FIN`;
  - `gta_shorts.py` calcula el inicio real (FIN − duración), lo usa como `--vtt-offset` y avisa;
  - `--start`/`--end`/`--keep` son **tiempos del archivo**: los tiempos de palabra se sacan con el inicio real, no con el nominal;
  - comprobación rápida: comparar una frase del VTT con lo que se oye (o con Whisper) en el render.
- **Menús de consola o textos que hay que leer** (Eliminar, descarga de 82 minutos): `--game 0,0,1920,1080 --game-fit` muestra la pantalla entera bajo la cam, sobre fondo desenfocado. Si la cam cambia de sitio en los menús, se usa otra entrada de `facecams` (`--facecam menu`).
- **El remate se comprueba en la imagen, no solo en el audio.** IlloJuan dice "mi primer billar ganado" 16 s antes de meter la negra; el short termina en la pantalla real de VICTORIA.
- **Canciones de la radio:** los subtítulos automáticos y Whisper transcriben mal la letra (Whisper, además, se desfasa con música). Esas líneas se corrigen o se quitan en el `.ass` antes del render final.

### Directos largos (IlloJuan GTA VI #9, 6 h, 8 dic 2026)
- **"Sign in to confirm you're not a bot"**: YouTube bloquea yt-dlp desde esta IP aunque el vídeo no sea +18. Se usan las mismas cookies de Opera GX (con Opera cerrado y el permiso del usuario).
- **Cómo se revisa un directo de 6 h sin bajarlo entero:**
  1. `scout.py --comments 3000 --min-score 0.2`, con todos los comentarios volcados y ordenados por likes;
  2. leer la transcripción **entera** en tramos de 30 s y 5 s (aquí, el scout solo acertó 2 de los 4 elegidos);
  3. previas a 360p de solo los candidatos (16 tramos, ~190 MB, en el scratchpad);
  4. hojas de contacto, RMS y Whisper;
  5. 1080p60 solo de los elegidos.
- **Los comentarios corrigen al streamer:** "no tenía ningún cadáver, sino el miembro del M7 noqueado". El título no puede afirmar lo que él cree: "con alguien en el maletero", y "cadáver" va entre comillas, como palabra suya.
- **Avisos del juego fuera del recorte** ("Crimen denunciado", dinero, estrellas, a la derecha): se añaden como línea `JUEGO:` con `subs_add.py`. Con `--game-fit` el texto queda demasiado pequeño.
- **Diálogos de NPC que se solapan con la voz del streamer:** con `subs_add.py` y después bajarlos a `\pos(540,1250)\fs58`. Los subtítulos del juego quedan en los ~400 px de abajo, tapados por la interfaz de TikTok y Shorts.
- **Whisper "small" alucina sobre voces en inglés** ("¡Aquí! ¡Aquí!" durante 15 s). Ahí manda el VTT, y Whisper solo completa las palabras que le faltan al VTT ("oportunidades", "rozarte").
- **La radio del coche** sale como `[música]` en el VTT minutos antes. Si el clip va en coche y la radio estaba puesta, el tramo continuo tiene que caber en ≤60 s.

### Vídeos editados de YouTube (Rubius y Vegetta, 9 dic 2026)
- **La cam cambia de sitio de un vídeo a otro del mismo canal.** Rubius: en "Rango PSICÓPATA" arriba, en "Secretos turbios" a media altura. Se guarda cada posición con nombre en `facecams` (`--facecam arriba`, `--facecam alta`) y se calibra con un fotograma 1080p con rejilla (`drawgrid`) antes de renderizar.
- **El editor mete memes, rótulos y zooms a la cam.** El render los detecta y los pone a pantalla completa sobre fondo desenfocado, pero hay que comprobar que **el primer fotograma no sea uno de ellos** (el mono de 30:35 en el tigre).
- **`render` se niega si al tramo le falta audio** (13 dic: la parte 3 del Infernus para TikTok salió muda los últimos 9 s por no comprobarlo). Se arregla con el audio de la previa.
- **Comprobar el audio de cada tramo descargado** (`ffprobe -show_entries stream=codec_type,duration`). Bajando 3 a la vez, uno salió con el audio cortado (43 s de 74). Arreglo sin volver a descargar: el audio de la previa a 360p es la misma pista ("ba") y empieza en el mismo segundo exacto (`-ss` = inicio del tramo − inicio de la previa).
- **En vídeos con música de fondo del editor, el RMS no marca las pausas.** Se cortan en los tiempos de palabra del VTT (−0,25 s / +0,3 s) y se revisa el `.ass`.
- **El VTT a veces transcribe la voz en inglés de los NPC** ("WHAT ARE YOU DOING UP THERE?"). Se borra del karaoke y se pone como línea de NPC con el subtítulo en español del juego.
- **Vegetta comenta poco y abre el modo foto** en medio del remate. Sus momentos valen por lo visual (cangrejo gigante), sobre todo para YouTube; en vídeos así basta con la versión normal.

### Formato propio: «mismo momento, 3 streamers» (13 dic 2026, en prueba)
- **Para qué:** dar un motivo para seguir al canal y no solo al streamer. Los clips sueltos dan vistas pero no seguidores (estudio del 9 dic), y comparar a 3 streamers no lo puede ofrecer ninguno de ellos. Además es más original para las normas de monetización.
- **Cómo se elige:** una escena del juego **igual para todos** (cinemática, easter egg, misión) y reacciones **distintas**. Se busca con `ytsearch` (`<streamer> gta 6 <escena>`), se leen los subtítulos para dar con el minuto y se bajan solo esos tramos.
- **Estructura (≈30 s):** las 3 caras a la vez con el gancho → cada uno en grande antes del momento → **el momento, sincronizado en los 3** → cada reacción en grande, la más graciosa al final → las 3 caras con «¿Quién…? Comenta 1, 2 o 3». La larga (61–75 s) alarga el antes y el después.
- **Sincronizar:** `python scripts/comparar.py --sync A.mp4@SEG B.mp4@SEG` compara el sonido del juego (fiable con nitidez > 12).
- **Montar:** `scripts/comparar.py receta.json [--larga] --queue`; ejemplo completo en `creadores/varios/fuentes/ritual_lucia/receta.sh`. Los volúmenes se igualan solos y queda en `creadores/varios/cola` (`carpeta --autor varios`).
- El número y el color de cada streamer no cambian en todo el short. Crédito a los tres, con los tres enlaces.
- **Qué medir:** comentarios y visitas al perfil por cada 1.000 vistas frente a los clips sueltos (en TikTok, ~2 visitas al perfil).

### Recopilaciones de terceros (Paconi Ediciones, IlloJuan día 11, 10 dic 2026)
- **El canal no es del streamer**: `scout.py` lo manda a `_otros`. Se repite con `--streamer illojuan` (y se copian `info.json` y los `.vtt` para no volver a pedir los comentarios). El crédito sigue siendo del streamer (@IlloJuan); "Vídeo completo" enlaza a la recopilación.
- **Pocos comentarios (33)**: el scout puntúa casi solo con la transcripción. Se lee entera y se buscan los tipos de §8 (easter eggs, sustos, NPC que la lía). En una recopilación los momentos ya vienen filtrados: cada 1–3 min hay uno.
- **Cam distinta a la del directo** (`--facecam paconi`) y el editor la amplía a menudo con colores casi iguales: la detección normal (4× la mediana) no lo ve. `--cam-umbral 30` lo detecta y `--completo A-B` fuerza a mano un tramo. La referencia de "cam en su sitio" sale ahora del archivo del tramo entero, no solo del clip.
- **Voces del juego en inglés con subtítulo en español en pantalla** (Lucía, Jason, Cal, Kent Paul): ni el VTT ni Whisper las recogen; se ponen con `subs_add.py` leyendo el subtítulo del juego en la hoja de contactos a 1 s.
- **Easter eggs con cinemática** (portal a Vice City): 15–17 s sin voz pero con espectáculo. Se dejan: es el remate visual.

### DaniRep (vídeos editados, 11 dic 2026)
- **Canal "DaniRep | +6 Vídeos Diarios…" (@TheDaniRep)**: el crédito va a @TheDaniRep. Cam grande arriba a la izquierda con marco; el juego se recorta algo a la derecha del centro (`streamers.json`).
- **Sus vídeos de Modo Historia son casi todo cinemáticas** con poca reacción. Una cinemática sin reacción no es un clip, aunque sea el comentario más votado («LO DIJO: GRAND THEFT AUTO»): sin las 4 cosas del checklist (planteamiento, escalada, remate, reacción), no se hace.
- **Lo suyo es la desesperación cómica** ("Dani a veces es desesperante verte, pero entretienes", 50 likes): misiones que se tuercen una y otra vez. De ahí salen series de 3 partes con un remate cada una (robo del Pegassi Infernus).
- **El remate lo pone muchas veces el NPC** y Dani ni se entera (habla por encima): «¿Cuándo he sido yo inteligente?» / «¡Más imbécil y no naces!», el policía que le dice «¡Este vehículo, que circule!» con el botín dentro, el borracho dormido en su coche. Ni el VTT ni el scout lo ven: en cada candidato, hoja de fotogramas a ~1 s y leer el subtítulo del juego. Los comentarios con minuto dan la pista ("justo cuando lo dice el NPC le responde").
- **Insultos por discapacidad** (YouTube los deja en `[__]`; comprobar con Whisper qué palabra es): se corta antes de la frase, no se censura.
- **Los comentarios discuten si Jason "tiene aura"**: un clip que toca ese debate genera comentarios (para el comentario fijado: "¿Jason tiene aura o no? 👇").
- **YouTube pide "no eres un bot" tras varias descargas seguidas**: con el permiso del usuario y Opera cerrado, `--cookies-from-browser "opera:C:/Users/andre/AppData/Roaming/Opera Software/Opera GX Stable"` (scout y yt-dlp). Bajar todo en una sola tanda para que el usuario cierre Opera una vez.

### AuronPlay (vídeos editados del canal Auron, 14 dic 2026)
- **Crédito @auronplay** (el canal de YouTube es «Auron»; en LATAM se le conoce como AuronPlay, así que el título dice «AuronPlay»).
- **Cam cuadrada con marco a la izquierda, a media altura**, y el editor la amplía a menudo con colores parecidos (cortina azul o pared rosa). Sin `--cam-umbral 38` esos planos no se detectan y arriba sale la cortina en vez de la cara. Para tener la cara grande en un plano ampliado: `--cam-tramo ampliada=A-B` (`facecams` en `streamers.json`).
- **Cam pixelada** (usuario, 14 dic): en origen mide ~300×180 px y YouTube no da más de 1080p (comprobado en la página del vídeo), así que estirada a la franja se pixela. Con `"cam_escala": 0.65` en `streamers.json` la cam ocupa el 65 % de la franja, limpia (`hqdn3d`) y enfocada (`cas`), sobre su propia copia desenfocada. Sirve para cualquier streamer con la cam muy pequeña (menos de ~350 px de ancho en origen).
- **Dos trozos de tramos distintos en un short** (planteamiento en 1:25, remate en 12:33): se unen antes con ffmpeg (`trim` + `concat`, recodificado para que cuadren los tiempos) y se desplaza el `.vtt` igual. Así el render ve un solo archivo con un solo corte.
- **Insultos sexuales en mitad del remate** (rojo en TikTok): si silenciarlos tapa la voz de los personajes, se quitan con un corte en un plano que no cuente (destello, pantalla en negro).

---

## 4. Eficiencia (CPU y disco)
Equipo: Ryzen 5 6600H, RTX 3050 Laptop de 4 GB, 15 GB de RAM. OneDrive gratis tiene 5 GB.

**Medido con el short de la excavadora (34,5 s), 6 dic 2026:**

| | Antes | Ahora |
|---|---|---|
| Tamaño | 69,8 MB (16,6 Mbps) | **40,9 MB (9,7 Mbps), −41 %** |
| CPU media durante el render | 60 % | **42 %** |
| Tiempo | 33 s | 32 s; **28 s** al repetir, gracias a la caché |
| Calidad | — | La misma a simple vista (SSIM Y 0,989) |

Reglas:
- **Decodificar con la GPU:** `-hwaccel cuda` (NVDEC lee el AV1 de YouTube). Si falla, el render prueba `d3d11va` y después la CPU. `GTA_NO_HWDEC=1` lo desactiva.
- **Codificar con la GPU** (NVENC) por defecto: `-cq 21`, con techo de 10 Mbps. Las redes recodifican, así que más bitrate solo engorda el archivo. `--cq` lo ajusta.
- **Caché** en `fuentes/<id>/cache.json`: los planos sin cam y la sonoridad no se recalculan al repetir un render.
- **Temporales** en `%TEMP%`: se borran aunque el render falle. El intermedio de `--keep` va a cq 16.
- **Subtítulos:** primero los de YouTube (`--subs-vtt`, sin coste). Whisper `small` en CPU (`int8`) solo cuando no hay VTT. No se instalan las librerías CUDA (~1,5 GB).
- **Descargas:** solo los tramos de los candidatos elegidos, nunca el VOD entero ni tramos que se solapen.
- **Sin duplicados:** cada short existe una sola vez (en la cola) y se borra al publicarse en todas sus redes (`borrar_tras_publicar` en `publish_config.json`).

---

## 5. Disco: dónde vive cada cosa y cuándo se borra

| Qué | Dónde | Cuándo se borra |
|---|---|---|
| Tramos descargados (`sec_*.mp4`) | `creadores/<autor>/fuentes/<id>/` | Con `limpiar`, cuando no queda ningún short suyo pendiente de revisión |
| `momentos.md/json`, `subs.*.vtt`, `info.json`, `cache.json`, `receta.sh` | Ídem | Nunca: pesan KB y permiten repetir o volver a bajar un tramo |
| Short terminado (`.mp4`) | `creadores/<autor>/cola/` | Al publicarse en todas sus redes |
| Shorts que esperan a Meta | `C:\Users\andre\Videos\Vice Reactions\espera_meta\<autor>\`, fuera de OneDrive | Al publicarse en Instagram y Facebook |
| Subtítulos editables (`.ass`) | `creadores/<autor>/shorts/` | Nunca (KB) |
| Ficha de cada short (`.json`: títulos, enlaces, resultados) | `cola/` → `publicados/` | Nunca: es lo que se cruza con las métricas |

---

## 6. Publicación por red

| Red | Cómo | Estado |
|---|---|---|
| YouTube Shorts | YouTube Data API v3 (OAuth, gratis), automático con `publish.py run` | ✅ Conectado. Las subidas salen públicas |
| TikTok | **A mano**. Su API no aprueba apps de uso privado y los borradores del Sandbox no llegan a la app. El usuario sube los shorts desde TikTok Studio; `publish.py tiktok-semana --abrir` prepara una carpeta con vídeos, textos y horas si quiere programarlos | ✅ A mano |
| Instagram y Facebook | Graph API de Meta (`scripts/auth.py meta`, guía en `secrets/LEEME.md`) | ⏳ Pendiente: Meta bloqueó el registro por demasiados intentos. Mientras tanto, `run` salta estas redes sin contarlo como fallo |
| Las 4 a la vez | Upload-Post (de pago, ya integrado) | Descartado por ahora |

- **Cuota de YouTube:** el 6 de diciembre dio para **10 subidas en un día**. Si se agota, `run` lo dice (`[cuota]`), no lo cuenta como fallo y sigue cuando se reinicia, a las 03:00 hora de Colombia.
- **YouTube, 1–2 al día** (usuario, 12 dic; antes se subían hasta 10 de golpe): `run` sube toda la tanda y le da a cada Short la siguiente hora libre (12:00 o 19:00, `youtube.horas` en `publish_config.json`). YouTube lo publica solo, aunque el PC esté apagado. `run --ya` publica en el momento, para un momento muy reciente que haya que sacar el primero. Es una prueba: comparar las vistas con las tandas anteriores.
- **El permiso de YouTube caduca a los 7 días** mientras la app de Google siga en «Prueba». Renovado el 13 dic (caduca hacia el 20 dic). `run` avisa con `[permiso]` y no gasta intentos; se renueva con `python scripts/auth.py youtube` (el usuario acepta en su navegador). Para que no caduque hay que publicar la app, y Google exige antes rellenar la página de marca (web y política de privacidad; textos en `docs/auditorias.md`). Los vídeos ya programados salen aunque el permiso caduque.
- Las series se publican en orden **en cada red**.
- Tareas de Windows: `scripts/programar.ps1` crea "Vice Reactions 12h/19h" (1 short por ejecución, sin ventana, con registro en `logs/publicar.log`). Todavía no están creadas: el usuario publica en tandas.
- Claves y tokens: solo en `secrets/`, los escribe el usuario. Nunca contraseñas.

---

## 7. Herramientas y skills
- **Instaladas:** FFmpeg (build de gyan.dev, con NVENC/NVDEC), yt-dlp, Python 3.12, faster-whisper (modelo `small`), numpy.
- **Skills propias:** `gta-shorts` (render) y `enganche` (retención), en `.claude/skills/`.
- **Skills externas revisadas, no instaladas.** Son código de terceros sin verificar y más genéricas que nuestro pipeline. Ninguna hace facecam y gameplay con recorte por streamer, 60 fps y loudnorm. Las ideas útiles ya están en nuestras skills:
  - [ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill): plantillas por plataforma;
  - [ffmpeg-video-editor](https://skills.sh/aaaaqwq/claude-code-skills/ffmpeg-video-editor): de lenguaje natural a FFmpeg;
  - [claude-code-video-toolkit](https://skills.sh/digitalsamba/claude-code-video-toolkit/ffmpeg): comprobaciones de dimensiones, sincronía y tamaño;
  - [OpenShorts](https://github.com/mutonby/openshorts) y [claude-shorts](https://github.com/AgriciDaniel/claude-shorts): detección de momentos y estilo de subtítulos.
- **Para editar a mano:** DaVinci Resolve o CapCut. Para revisar: mpv/VLC y ffprobe.

---

## 8. Tipos de contenido que funcionan
Orden por peso en 38 Shorts y 18 TikTok virales de GTA VI (estudio del 9 dic, `aprendizaje/referencias_gta6.md`):
- **Lucía, la pareja y las relaciones**, incluida la vida real del streamer: la familia más repetida, con 10/38 en YouTube (mediana 750 mil) y 5/18 en TikTok. Ejemplos: los Outfits de Lucía (9,3 M) y Noe pilla a DjMaRiiO con Mandy (4,8 M en TikTok).
- **Realismo, detalle y física** (pies negros, flotador, excavadora): igual o más que los NPC. En YouTube es la que mejor funciona, también en nuestro canal.
- **Interacciones con NPC que se tuercen** (Uber, torre, engaño): mediana de 587 mil. En TikTok es nuestro mejor resultado.
- **Vida real × juego** (QR real, la pareja frente a Mandy), **easter eggs con remate visual** y **fallos épicos** (borrar el juego).
- **Sustos con fauna** (cocodrilos de DjMaRiiO, 4,5 M en TikTok): sobre todo en TikTok.
- **Retos con remate visible** (6 estrellas): mejor en un solo short si cabe. Engancha la reacción física del streamer, no la persecución.
- **Radio y música (baja prioridad):** solo 2/38 en la muestra y riesgo de Content ID. Voz del streamer por encima y canción muy baja (`--duck-db`).
- **+18:** censurado (`--censor --beep`) y nunca descrito en el título.
- **No funcionan:** misiones de la historia y charlas largas (0/28 virales).

**Por red:** TikTok premia la emoción del streamer (gritos, sustos, NPC, pareja); en 31 clips de DjMaRiiO en las dos redes, TikTok ganó en 18. YouTube premia lo que se entiende sin sonido y se ve en bucle (Lucía, realismo, curiosidades).

**Rapidez:** gana el primero que lo sube. En 3 de 4 momentos repetidos, las copias de 1–2 días después sacaron entre 40 y 450 veces menos. Publicar en ≤24–48 h desde el directo y, antes de cortar, buscar con `yt-dlp "ytsearch8:<streamer> gta 6 <momento>"` si ya está subido. Si 2 o más canales pasan de 100 mil, se descarta o se busca otro ángulo.

**Comentarios y perfil:**
- Casi nadie comenta (0,18–0,31 por cada 1.000 vistas).
- Las preguntas en la descripción no funcionan (0 de 2).
- **Fijar un comentario con un truco, un dato o un chiste** (lo fijan 7/28 virales y 0/10 de los bajos). Lo fija el usuario a mano.
- Comentan más los momentos de identidad latina (acentos, países, artistas), los "históricos" y los que invitan a corregir.
- Para que vayan al perfil: **sagas con personajes recurrentes** (capítulos cerrados en días distintos), no partes.

**Originalidad (monetización):**
- TikTok, YouTube, Facebook (marzo de 2026) e Instagram (30 abril 2026) castigan el contenido "no original". Instagram deja de recomendar las cuentas agregadoras.
- Cada short tiene que aportar algo propio y visible: gancho y título propios, subtítulos editados, textos del juego o de NPC, cortes con criterio.
- Nunca resubir con marcas de agua ajenas. La voz en off narrando no salva (12 mil).

---

## 9. Riesgos
- **Derechos:** el contenido es de los streamers y de Rockstar. Hay que pedir permiso o entrar en sus programas de clippers, acreditar siempre y aportar edición propia.
- **Content ID:** la música de la radio, y en YouTube los Shorts de más de 1 min con reclamación se bloquean en todo el mundo (por eso ≤60 s).
- **+18:** aunque esté censurado, puede reducir el alcance.

---

## 10. Estructura de carpetas
```
Videos/
├─ SKILLS_GTA6_SHORTS.md  este manual (reglas vigentes)
├─ ENLACES.md          bandeja: pega aquí los vídeos, por autor
├─ creadores/<autor>/  elrubius, westcol, danirep, djmariio, speed…
│   ├─ fuentes/<id>/   tramos, subtítulos, info.json, cache.json, momentos.md, receta.sh
│   ├─ shorts/         .ass editables (los .mp4 pasan a la cola)
│   ├─ cola/           shorts pendientes o aprobados (+ .json)
│   └─ publicados/     .json de lo ya publicado (enlaces y resultados)
├─ aprendizaje/        patrones.md (evidencia), shorts.jsonl (rasgos de cada short), metricas/, referencias
├─ FotosPerfil/        identidad del canal
├─ docs/               textos de auditorías
├─ scripts/            gta_shorts.py, scout.py, publish.py, auth.py, programar.ps1
├─ secrets/            claves y tokens (solo los escribe el usuario)
└─ streamers.json      facecam, gameplay y canales de cada streamer
```
