# Vice Reactions: manual del canal (shorts de GTA VI)

Canal **Vice Reactions** (`@vice_reactions`) en YouTube, TikTok, Instagram y Facebook. Clips de streamers jugando a GTA VI (ElRubius, DaniRep, Westcol, DjMaRiiO, Speed…).

**Este es el manual vigente: lo aprendido manda aquí.** Orden de lectura antes de hacer shorts:
1. este manual;
2. la skill `enganche` (checklist de cada short);
3. la skill `gta-shorts` (comandos y opciones).

`aprendizaje/patrones.md` guarda la evidencia de cada regla y su historial. Última actualización: **6 dic 2026**.

---

## 1. Reglas vigentes

### Calidad antes que cantidad
- **Mejor 3 shorts buenos que 12 flojos.** De cada vídeo fuente solo salen los momentos fuertes. `scout.py` ya filtra: por defecto deja como mucho 8 candidatos y solo los que tienen al menos el 40 % de la puntuación del mejor (`--top` y `--min-score`).
- **Lo primero, historias sueltas y completas de ≤60 s**: planteamiento → remate → reacción. Son las que mejor funcionaron (ver §2).
- **Partes solo si la historia no cabe sin perder el remate y cada parte tiene su propio mini-remate.** Nunca para alargar ni para sacar más vídeos. Máximo 3.
  - El scout lo indica: marca cada arco como `suelta` o `larga`. En los largos propone partes solo si encuentra 2 o más picos separados; si no, propone **recortar a ≤60 s**.
- Un candidato vale si en 1–2 s se entiende qué pasa, tiene escalada, el remate se ve en pantalla y la reacción del streamer está entera.

### Honestidad: sin clickbait
- **Lo que promete el título y el gancho tiene que verse en el vídeo.** Exagerar el tono vale ("la física de GTA 6 es DEMASIADO real"); prometer algo que no pasa, no.
- **Prueba del título honesto:** antes de renderizar, anota el segundo exacto en el que se ve la promesa y pásalo con `--promesa SEG`. Se guarda en `aprendizaje/shorts.jsonl` y el render avisa si cae fuera del clip. El scout da la "promesa" de cada candidato (su pico).
- Nada de títulos vagos tipo "Esto le pasa a…" si el vídeo no lo enseña claro. Mejor describir lo que pasa: "Rubius descubre la física más realista de GTA 6 con una excavadora 😳".
- Nunca inventar frases del streamer. El crédito va siempre: el @ en el vídeo y "Vídeo completo: URL" en la descripción.

### Cortes y final (lo que más le gustó al usuario, DjMaRiiO «Mandy, el fregadero»)
- Solo las frases del streamer que cuentan la historia, en orden: anticipa → avisa → reacciona. Todo lo demás fuera con `--keep` (5–9 tramos está bien), aunque la cinemática siga.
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
- Se oye la voz en ≤1 s y la situación queda planteada en ≤3 s. Lo ideal es empezar en la frase que la anuncia ("pídete un taxi", "¿qué pasa si…?").
- Gancho de texto: 2 líneas en MAYÚSCULAS, ≤28 caracteres por línea, durante 3 s. Plantea sin destripar el remate.
- El final llega ≤3 s después de que empiece la última frase citable, sin cortar palabras. En series, "SIGUE EN LA PARTE n".

### Título, descripción y hashtags
- **Título:** el nombre del streamer y lo que hace, en presente, 7–12 palabras, con 1–2 emojis al final. Nunca una pregunta.
- **Descripción:** una frase con lo que pasa y una cita del streamer (`--descripcion`), con gracia y sin prometer nada que no salga. Después se añade sola:
  - el título;
  - "Créditos: @streamer";
  - "Vídeo completo: URL";
  - `#GTA6 #GTAVI #GTA #gaming #viral #<streamer>`, y `#shorts` solo en YouTube (`publish.py` lo quita en las demás redes).

### Formato técnico
9:16 (1080x1920) a 60 fps. Facecam arriba (1080x640) y gameplay abajo (1080x1280). Los planos del editor sin cam salen a pantalla completa sobre fondo desenfocado. Audio a −14 LUFS y −2 dBTP en AAC 256k 48 kHz. Subtítulos karaoke en MAYÚSCULAS con los tacos censurados (J*DER). Contenido +18 siempre con `--censor --beep` y "censurado" en el título.

---

## 2. Resultados reales

| Fecha | Red | Qué se publicó | Resultado | Lección |
|---|---|---|---|---|
| 6 dic 2026 | TikTok | Los 12 de Rubius ("Conseguí 6 Estrellas"), todos a la vez y públicos, subidos a mano | Los más vistos fueron **uber** (NPC, 55 s) y **excavadora** (física, 35 s), con ~100 vistas cada uno | Las historias **sueltas** rinden más que las partes de una serie. La muestra es pequeña (1 día, cuenta nueva): hay que confirmarlo |
| 6 dic 2026 | YouTube | Los 12, públicos y en automático (`publish.py`) | Pendiente de métricas | La cuota diaria dio para 10 subidas; las 2 últimas, al día siguiente |

Detalle en `aprendizaje/metricas/`. Cada tanda nueva se apunta aquí y en `aprendizaje/patrones.md` como `[propio n=…]`.

---

## 3. Flujo de trabajo: del enlace al short publicado
1. **Enlaces:** el usuario los pega en `ENLACES.md`, en la sección de cada autor.
2. **Explorar sin descargar el vídeo:** `python scripts/scout.py --pendientes` → `creadores/<autor>/fuentes/<id>/momentos.md`.
   - Lee los subtítulos automáticos, los comentarios con minuto y el heatmap de YouTube.
   - Guarda los metadatos y comentarios en `info.json`, así que repetir no vuelve a pedirlos (`--refrescar` lo fuerza).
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
8. **Limpiar:** `python scripts/gta_shorts.py limpiar` (simula) → `limpiar --si`. Los vídeos ya publicados en todas sus redes se borran solos.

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
- **Interacciones con NPC** (taxi o Uber, guardias): el formato más fuerte hasta ahora.
- **Física, glitches y descubrimientos** ("la física es demasiado real"): enseñar el momento en el primer segundo.
- **Retos con remate visible** (6 estrellas): mejor en un solo short si cabe.
- **Radio y música:** la voz del streamer por encima y la canción muy baja (`--duck-db`), por Content ID.
- **+18:** censurado (`--censor --beep`) y nunca descrito en el título.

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
