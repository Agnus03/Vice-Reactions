# Patrones de enganche (reglas vivas)

Estas reglas mandan sobre lo genérico de la skill `enganche`. Cada regla lleva su evidencia:
- `[usuario]`: lo pidió o lo aprobó el usuario.
- `[ref a/b]`: visto en a de b shorts de referencia (`aprendizaje/referencias.md`).
- `[propio n=…]`: medido en nuestros shorts publicados.
- `[scout]`: comprobado al analizar vídeos con `scripts/scout.py`.
- `[hipótesis]`: todavía sin datos; hay que validarla.

Cuando haya datos que la contradigan, la regla se corrige (no se borra) y se anota en el historial.

## Momentos (qué cortar)
- [usuario] Historias completas: planteamiento → escalada → remate → reacción. Nunca cortar antes del remate.
- [scout] El comentario con minuto más votado marca el mejor momento. En Rubius: 8:43, 465 likes, el taxi que vuelca, que fue el short con la historia más redonda.
- [scout] Los comentarios con minuto también descubren categorías que la transcripción no ve: la frase de un NPC (17:31), un glitch visual (1:50), la banda sonora (13:41).
- [scout] El minuto citado suele ser el inicio del remate. El corte termina ≥8 s después.
- [hipótesis] Las interacciones con NPC (taxi, guardia) y los retos con remate visible (6 estrellas) retienen más que el paisaje o los menús.
- [hipótesis] Lo que dice el propio juego (avisos, trofeos, subtítulos de NPC, mensajes del chat en pantalla) da contexto sin explicar nada: dejarlo visible.
- [hipótesis] El editor del streamer marca el clímax con zooms, rótulos ("ELIMINADA") y memes. Si hay uno cerca, el remate está ahí.

## Primer segundo y gancho
- [usuario] Gancho en 2 líneas, MAYÚSCULAS, entre la cam y el gameplay.
- [usuario] Tipos aprobados: pregunta ("¿SE PUEDE…?"), curiosidad ("…Y PASÓ ESTO", "…Y VOLVIÓ"), "ESTO PASA SI…", resultado ("SE ROBÓ UN AVIÓN").
- [ref 15/15] **Cara visible en el primer fotograma.** Corrige la hipótesis "acción > cara quieta": en las referencias, el grupo "cara" tiene la mediana más alta (6,0 M; acción 2,0 M; texto 1,4 M). Nunca abrir con un plano del editor sin cam: si la historia empieza en uno, adelantar un plano con cam.
- [ref 12/15] Se oye la voz en ≤1 s. [ref 11/15] La situación queda planteada en ≤3 s, en 5 de 6 casos con una frase de curiosidad del streamer ("me pasa algo…", "hay algo aquí que me preocupa"). Empezar el corte en esa frase.
- [ref 6/6] Cuando hay gancho de texto, dura ≥4 s (3/6 todo el vídeo), tiene una mediana de 6 palabras y va en la unión o en el centro. [ref 0/6] Ninguno es una pregunta. → A/B: `--hook-secs 5` frente a 3. Las preguntas quedan como prueba, no como norma.
- [ref 0/5] El top 5 no lleva gancho de texto: el gancho lo pone el momento elegido. Para un canal nuevo se mantiene y se mide con A/B.
- [ref 1/6] Tipo nuevo de gancho: la **cita del remate** (la frase que el streamer dirá al final, p. ej. "OYE A MI NO ME GRITES").

## Ritmo
- [usuario] Cortes en salto para quitar tiempos muertos (trayectos, despegues largos, silencios).
- [ref 10/15] Pocos cortes: mediana de 0,34 cortes/10 s. Manda la toma continua de la reacción; lo nuevo lo aportan la voz y el juego, no el montaje. → "Nada de ~4 s sin novedad" se refiere al contenido (frase o acción), no a hacer cortes.
- [ref 3/15] Zoom a la cara en el pico de la reacción (siempre en clips de Rubius) → A/B con `--punch-in`.

## Duración, final y partes
- [ref 14/15] ≤60 s, en dos grupos: 9–36 s y 50–60 s. Los 3 más vistos duran 31, 50 y 33 s. Un remate que se cuenta en 10–30 s no se rellena.
- [usuario] Si la historia pasa de 59 s, partes ≤59 s con "PARTE n/m" y "SIGUE EN LA PARTE n »".
- [ref 0/15] Partes, suspense o llamada a la acción en las referencias (las partes son el 0,5 % de 1.747 Shorts). En las 2 series de Rubiuh Shorts, la parte 2 tuvo más vistas que la 1. → Nuestras series son una apuesta propia: medir la parte 2 frente a la 1.
- [usuario] Cerrar en una frase citable del streamer ("Una estrella", "Se vienen seis, chicos", "RIP Lucía").
- [ref 8/15] Termina en el remate. [ref 11/14] Corta ≤3 s después de que empiece la última frase (mediana 2,2 s).
- [ref 0/15] Cold open (empezar por el remate) → solo como A/B (`--cold-open`).

## Títulos y descripción
- [ref 12/15] El título lleva el nombre del streamer (rinde más en 4 de 6 canales). [ref 13/14] Es una afirmación en presente de 7–12 palabras (los de ≤6 palabras rinden menos en 8 de 10 canales). [ref 0/15] Ninguno es una pregunta.
  - Formato: "Rubius roba un caza de la base militar de GTA 6 ✈️💥".
- [ref 9/15] 1–2 emojis al final y 2–3 hashtags (#streamer #gta6). Sin listas largas.

## Formato
- [usuario] Facecam arriba y gameplay abajo, 60 fps, −14 LUFS; los planos del editor sin cam a pantalla completa sobre fondo desenfocado.
- [usuario] Subtítulos karaoke en MAYÚSCULAS con la palabra activa en amarillo y los tacos censurados (J*DER). Los de YouTube (`--subs-vtt`) fallan menos que Whisper "small", pero hay que revisarlos.
- [usuario] Crédito (@streamer) en la cam y el enlace al vídeo original en la descripción.

## Formato (referencias)
- [ref 13/15] Cam arriba (mediana 36 % del alto; la nuestra, 33 %) y juego abajo. [ref 0/15] Fondo desenfocado y barra de progreso: los dos son una diferencia propia y solo van en A/B. Nuestros planos del editor sobre fondo desenfocado nunca van en el primer segundo.
- [ref 4/15] Subtítulos, todos en minúsculas. 4 de los 5 más vistos no llevan. → Nuestro karaoke en MAYÚSCULAS (aprobado) se mantiene. Hipótesis: ayuda cuando el audio es confuso o hablan varios.
- [ref 5/5] El top 5 tiene la fuente a 60 fps (2/10 en el resto) → mantener los 60 fps.

## Referencias
Detalle completo en `aprendizaje/referencias.md`: 15 Shorts de 7 canales, 45 M de vistas, medidos el 24 nov 2026. 8 de los 15 son de Rubius y su entorno, y solo 2 de GTA. Los clips de GTA VI en español todavía no tienen un canal que domine.

## Historial
- 2026-11-24: creado con lo aprendido en los 9 shorts de ElRubius ("Conseguí 6 Estrellas en GTA 6") y la primera pasada del scout.
- 2026-11-25: añadidas las reglas `[ref]` del estudio de referencias. Corrige "acción > cara" (gana la cara) y deja como A/B el gancho de ≥4 s, las preguntas, el cold open, la barra y las partes.
