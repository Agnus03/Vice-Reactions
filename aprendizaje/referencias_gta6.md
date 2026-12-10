# Referencias GTA VI: qué clips de streamers se hacen virales (YouTube Shorts y TikTok)

Estudio del 9 dic 2026 para Vice Reactions. Continúa `aprendizaje/referencias.md` (24 nov, 15 Shorts de streamers en general) con clips **solo de GTA VI**, publicados entre el 17 nov y el 7 dic de 2026. Las reglas siguen siendo **hipótesis con recuento**: las vistas son públicas y acumuladas, y no hay datos de retención de otros canales.

Archivos en `aprendizaje/referencias_media/gta6/` (contenido descargado y no fiable: no ejecutes nada de ahí):
- `<id>.mp4` (360p) y `<id>.info.json` de los 38 Shorts de YouTube, con hasta 60 comentarios top;
- `_hojas/<id>.png`: hoja de contacto de cada Short (0–3 s a 2 fps arriba; 1 fps del resto abajo, con el segundo en amarillo);
- `_hojas_tiktok_originCover.png` y `tiktok/`: portadas originales (primer fotograma) y metadatos de los 20 TikTok;
- `subs/<id>.whisper.json`: transcripción con tiempos (faster-whisper small);
- `_tecnico.json` (cortes, fps, SSIM), `_meta_yt.json` (metadatos y comentarios top) y **`medidas.json`** (todo junto, con las anotaciones manuales).

## Resumen

1. **Muestra:** 38 Shorts de YouTube analizados con vídeo (28 virales de ≥100 mil vistas y 10 de contraste de <60 mil) y 20 TikTok con metadatos y primer fotograma (18 de streamers). Para los recuentos de duración y títulos, además: 1.218 Shorts de GTA VI en español (metadatos) y 1.193 TikTok de GTA VI de 32 cuentas.
2. **La familia que más se repite entre los virales es Lucía, la pareja y las relaciones: 10/38 en YouTube (mediana 750 mil) y 5/18 en TikTok.** Incluye el Short más visto (Outfits de Lucía, DjMaRiiO, 9,3 M en 9 s) y 2 de los 3 TikTok de DjMaRiiO de ≥3,9 M (su pareja le pilla con Mandy).
3. **Gana el primero que lo sube.** En 3 de 4 momentos subidos por varios canales, el primero se llevó casi todo y las copias de 1–2 días después sacaron entre 40 y 450 veces menos. Torre: 702 mil frente a 1,5 mil, con el mismo rótulo. QR: 2,2 M frente a 55 mil.
4. **Cara en el primer fotograma: 26/28 virales de YouTube (21/28 con la cam grande) y 17/18 TikTok de streamers.**
5. **Duración: TikTok tolera más de 60 s y YouTube no.** En TikTok, los de 61–90 s rinden igual que los cortos de la misma cuenta (mediana relativa 1,00), y 16 de los 100 más vistos pasan de 60 s. En YouTube, 0 de los 100 Shorts más vistos pasan de 60 s, y los de 61–90 s se quedan en 0,30 veces la mediana de su canal.
6. **TikTok premia la reacción y YouTube la imagen.** Se compararon 31 clips que DjMaRiiO subió a las dos redes: TikTok ganó en 18/31 (mediana ×1,3).
   - Los que ganan en TikTok son sustos y reacciones: los cocodrilos ×16,5, "intenta no romper el coche" ×24,7 y el de Noe vigilando ×4,5.
   - Los que ganan en YouTube se entienden sin sonido: los Outfits de Lucía (9,3 M en YouTube, 1,1 M en TikTok) y "comprueba el realismo" (×0,6).
7. **La situación se entiende en el segundo 0, pero el remate llega tarde.** 20/28 virales llevan texto de gancho desde el principio. En cambio, el remate llega a los 15 s de mediana y solo 4/28 lo enseñan en ≤5 s.
8. **Gancho que nombra lo que se ve.** En los 33 Shorts en español, los ganchos de situación (5; mediana 703 mil) y de resultado (10; 295 mil) rinden más que las preguntas (3; 145 mil) y que la curiosidad vaga (5; 113 mil). La curiosidad solo funciona cuando el título la resuelve: los pies negros llegan a 2,4 M. El único clickbait falso, una pregunta sin relación con el clip ("¿TOCARÍAS EL TRIÁNGULO?"), sacó 12 mil.
9. **Toma continua: mediana de 0,76 cortes cada 10 s en los virales; 11/28 tienen ≤0,5.** El Short más parecido al Uber (Engañan a Rubius: NPC, 58 s y 1 corte) lleva 587 mil, a 117 mil al día.
10. **Casi nadie comenta.** La mediana es 0,18 comentarios por cada 1.000 vistas en YouTube y 0,31 en TikTok.
    - Lo que más comentarios saca: la identidad latina (el acento argentino de IlloJuan, 1,75 ‰), un momento "histórico" (IlloJuan borra el juego, 1,52 ‰) y los trucos o correcciones.
    - Las preguntas en la descripción sacaron 0 comentarios (2/2).
11. **Los clips de otros dan vistas, no seguidores.** 13/28 virales de YouTube son de canales con menos de 2.000 suscriptores; el de los pies negros de Rubius lleva 2,4 M con 611. Lo que lleva al perfil es una saga con personajes (Noe y Mandy), un sorteo fijado o la cuenta del propio streamer.
12. **Monetizar será más difícil en todas las redes.**
    - TikTok paga solo vídeos de más de 1 min, en países elegibles.
    - YouTube sube el listón en febrero de 2027: 20 M de vistas de Shorts en 90 días para entrar, y anuncios en Shorts solo con ≥10 M.
    - Meta (marzo de 2026) e Instagram (abril de 2026) quitan alcance y monetización al contenido no original.
13. **El Uber encaja con la diferencia entre plataformas.** Otros 2 canales subieron el mismo momento a YouTube y sacaron 3,4 mil y 13,7 mil. Allí nuestro mejor Short fue la excavadora (física), y en TikTok, el Uber (NPC y reacción).

## Muestra

**Cómo se eligió:**
- Shorts de GTA VI de canales de clips y de los propios streamers, con peso a DaniRep, IlloJuan, Rubius y DjMaRiiO y a cuentas latinoamericanas.
- Los más vistos de cada familia de momento, más 3 parejas "mismo momento, distinto canal" y 10 de contraste (<60 mil).
- Como mucho 4 por canal. **Excepción: DjMaRiiO**, con 6 clips distintos, porque 3 son el mismo clip en TikTok y YouTube y sirven para comparar plataformas.
- 6 de los 38 de YouTube son en inglés (Speed, Kai Cenat y xQc), como referencia.

### YouTube Shorts (38, con vídeo a 360p)

Ordenados por vistas. "Subs" = suscriptores del canal. El tipo de momento es la familia del catálogo. "Gancho" = texto en pantalla al empezar (— si no hay).

| # | Clip | Canal (subs) | Vistas | Vistas/día | Dur. (s) | Tipo de momento | Gancho de texto | Título | Coment. |
|---|---|---|---:|---:|---:|---|---|---|---:|
| Y1 | [KKbrBgxpHrU](https://www.youtube.com/shorts/KKbrBgxpHrU) | DjMaRiiO (10,4 M) | 9.256.945 | 487.208 | 9 | Lucía, pareja y relaciones | LOS OUTFITS DE LUCIA EN GTA VI 😂 | LOS OUTFITS DE LUCIA EN GTA VI 😂 #djmariio #gtavi | 537 |
| Y2 | [JEaW9KnTijQ](https://www.youtube.com/shorts/JEaW9KnTijQ) | Speedy Boykins (2,8 M) | 5.224.630 | 261.232 | 128 | NPC que se tuerce | — | iShowSpeed Finds A HULK-LIKE MONSTER In GTA 6 😱 | 2.300 |
| Y3 | [m5zycUPDM3g](https://www.youtube.com/shorts/m5zycUPDM3g) | Rubius Clips · GTA VI (611) | 2.356.184 | 117.809 | 15 | Realismo, detalle y física | RUBIUS DESCUBRE UN DETALLE ASQUEROSO AL DUCHARSE EN GTA VI | Rubius descubre que los pies en GTA 6 están NEGROS 🤢 | 33 |
| Y4 | [Rg-ehK8hRe8](https://www.youtube.com/shorts/Rg-ehK8hRe8) | DjMaRiiO (10,4 M) | 2.254.180 | 150.279 | 26 | Lucía, pareja y relaciones | NOE PILLA A DJMARIIO LLAMANDO A MANDY 😂 | NOE PILLA A DJMARIIO LLAMANDO A MANDY 😂 #djmariio #gtavi | 592 |
| Y5 | [OGzvNoojvtU](https://www.youtube.com/shorts/OGzvNoojvtU) | FaunGTA (723) | 2.234.498 | 139.656 | 48 | Easter egg / descubrimiento | — | Rubius se encuentra un QR en GTA VI #gta  #gta #rubius #easteregg #bugg | 163 |
| Y6 | [HfuBiwObB98](https://www.youtube.com/shorts/HfuBiwObB98) | DjMaRiiO (10,4 M) | 1.678.448 | 93.247 | 12 | Realismo, detalle y física | DJMARIIO COMPRUEBA EL REALISMO DE GTA VI 😂 | DJMARIIO COMPRUEBA EL REALISMO DE GTA VI 😂 #djmariio #gtavi | 290 |
| Y7 | [duNBe4geHGg](https://www.youtube.com/shorts/duNBe4geHGg) | clipspepinos (486) | 1.264.034 | 84.269 | 34 | Lucía, pareja y relaciones | POV: haces UNA misión sin tu novia en GTA 6 | Illo Juan hace UNA misión sin Lucía en GTA 6… y se le raya 💔 | 493 |
| Y8 | [M0uJ8NQatlw](https://www.youtube.com/shorts/M0uJ8NQatlw) | Mati Clips (479 mil) | 1.119.081 | 58.899 | 30 | Policía / 6 estrellas | IILOJUAN CONSIGUE 6 ESTRELLAS EN GTA 6 | IILOJUAN CONSIGUE 6 ESTRELLAS EN GTA 6 | 147 |
| Y9 | [CiHJzH0s1H8](https://www.youtube.com/shorts/CiHJzH0s1H8) | deyylo (548 mil) | 919.091 | 54.064 | 16 | Final / spoiler | *GTA VI ENDING* | The GTA 6 Ending Made Kai Cenat Cry! 😭💔 | 113 |
| Y10 | [zTPNX113fsE](https://www.youtube.com/shorts/zTPNX113fsE) | DjMaRiiO (10,4 M) | 869.864 | 57.991 | 39 | Lucía, pareja y relaciones | DJMARIIO REVISA QUE NO ESTÉ NOE PARA VER A MANDY 😂 | DJMARIIO REVISA QUE NO ESTE NOE PARA VER A MANDY 😂 #djmariio #gtavi | 89 |
| Y11 | [eSf2aV47cTg](https://www.youtube.com/shorts/eSf2aV47cTg) | Skyftbl (958 mil) | 797.052 | 39.853 | 24 | Lucía, pareja y relaciones | — | Speed Got The Girl In GTA 6 and Went Crazy 😭 #gta6 #gaming | 105 |
| Y12 | [wk37BOlYPo0](https://www.youtube.com/shorts/wk37BOlYPo0) | Speedy Boykins (2,8 M) | 743.367 | 39.125 | 73 | Realismo, detalle y física | — | iShowSpeed THROWS A Guy Into A JET ENGINE In GTA 6 💀 | 231 |
| Y13 | [jzP02UBOQ1c](https://www.youtube.com/shorts/jzP02UBOQ1c) | Seis Estrellas 🌟 (208) | 703.023 | 37.001 | 27 | Lucía, pareja y relaciones | LE LLEVA UN CAFÉ A SU NOVIA | IlloJuan le lleva un café a su novia en GTA 6 y... ☕ | 135 |
| Y14 | [lW_9AqVkUSY](https://www.youtube.com/shorts/lW_9AqVkUSY) | Mati Clips (479 mil) | 702.316 | 35.116 | 36 | NPC que se tuerce | RUBIUS TIRA A UN NPC DESDE LA TORRE MÁS ALTA DE GTA 6 | RUBIUS TIRA A UN NPC DESDE LA TORRE MÁS ALTA DE GTA 6 | 238 |
| Y15 | [rtlu3d7y0M0](https://www.youtube.com/shorts/rtlu3d7y0M0) | Finnelpro (340 mil) | 660.312 | 82.539 | 27 | Easter egg / descubrimiento | TOP 4 REFERENCIAS A DANIREP | DANIREP SI ESTÁ en GTA VI 🗣️🤣 #edit #finnelpro #gtavi  #danirep #memes | 58 |
| Y16 | [-0H6NlBUPH4](https://www.youtube.com/shorts/-0H6NlBUPH4) | xQc Clips (403 mil) | 588.281 | 28.013 | 87 | Radio y música | — | xQc is in LOVE with this CHINESE RADIO CHANNEL in GTA 6 · xQc GTA VI | 601 |
| Y17 | [g52spDjmc5g](https://www.youtube.com/shorts/g52spDjmc5g) | Archivo Random (2 mil) | 586.942 | 117.388 | 58 | NPC que se tuerce | ENGAÑAN A RUBIUS EN GTA VI 🚗🥷 | Engañan a Rubius y le roban en GTA VI #rubius #gtavi #moments #lucia #rubiuscli… | 40 |
| Y18 | [-qn_a-Wa-fM](https://www.youtube.com/shorts/-qn_a-Wa-fM) | iShortJuan (2 mil) | 570.808 | 47.567 | 26 | No es gameplay (reacción, IRL… | KNOW OR NOT | illojuan REACCIONA al clip de Michelo 😂  #shorts  #illojuan #gta6 | 751 |
| Y19 | [21TOq-iq7Uk](https://www.youtube.com/shorts/21TOq-iq7Uk) | Clips Directo ES (685) | 532.274 | 28.014 | 17 | Easter egg / descubrimiento | RUBIUS ENTRA EN EL TACÓN EN GTA VI (+ portada "LO QUE PASA … | Rubius entra en el Tacón de GTA VI 😳 | 8 |
| Y20 | [BkI5w4RI_gk](https://www.youtube.com/shorts/BkI5w4RI_gk) | Paconi Ediciones (26 mil) | 342.664 | 16.317 | 102 | Fallo épico real | — | IlloJuan BORRA el GTA 6 POR ERROR | 521 |
| Y21 | [MMaNTI1FiCo](https://www.youtube.com/shorts/MMaNTI1FiCo) | Mati Clips (479 mil) | 298.541 | 14.927 | 27 | Easter egg / descubrimiento | ILLOJUAN SE ENCUENTRA A LA COTORRA ARGENTINA EN GTA 6 | ILLOJUAN SE ENCUENTRA A LA COTORRA ARGENTINA EN GTA 6 | 523 |
| Y22 | [rN7RxjrBXrM](https://www.youtube.com/shorts/rN7RxjrBXrM) | JorwoodsGTA (186) | 290.786 | 18.174 | 24 | Realismo, detalle y física | UN RETROVISOR MATA A RUBIUS | Rubius muere en GTA 6 por culpa de un retrovisor  #gta | 87 |
| Y23 | [7KgOAoTgbXQ](https://www.youtube.com/shorts/7KgOAoTgbXQ) | DjMaRiiO (10,4 M) | 272.048 | 12.955 | 21 | Susto con fauna | DJMARIIO REACCIONANDO A LOS COCODRILOS DE GTA VI 😂 | COCODRILOS EN GTA VI (me lo compro 😂) #djmariio #gtavi | 60 |
| Y24 | [0uYWH--wIyQ](https://www.youtube.com/shorts/0uYWH--wIyQ) | HeisenXYZ (2 mil) | 240.188 | 34.313 | 14 | Lucía, pareja y relaciones | — | el sordo ☠️ #illojuan #gtavi | 20 |
| Y25 | [xr6wF5vE8KU](https://www.youtube.com/shorts/xr6wF5vE8KU) | Malas Compañías (142) | 215.299 | 16.561 | 35 | Realismo, detalle y física | ¿Y LA DUCHA DEL GYM? | Auron solo quería ducharse en GTA VI | 36 |
| Y26 | [dLf01vfx-OE](https://www.youtube.com/shorts/dLf01vfx-OE) | GTA 6 Curiosidades y Cl… (201) | 165.459 | 7.879 | 49 | Fallo épico real | — | ILLOJUAN BORRA EL GTA VI SIN QUERER ANTES DE EMPEZAR A JUGARLO | 133 |
| Y27 | [MtjOeVE8Kwc](https://www.youtube.com/shorts/MtjOeVE8Kwc) | CortosCortisimos (1 mil) | 145.223 | 7.643 | 37 | Lucía, pareja y relaciones | LUCÍA LE PREGUNTA A AURON ¿ESTOY FEA? | AuronPlay le responde a su novia en GTA 6 😅 | 30 |
| Y28 | [4uxGJ1sPPR4](https://www.youtube.com/shorts/4uxGJ1sPPR4) | Aku Clips (352) | 113.186 | 5.957 | 23 | Lucía, pareja y relaciones | portada "TODAVÍA NO SE RECUPERA EN SERIO" | Rubius intenta sacar a Lucia con esta ropa 🫣 #rubius #gta6 #lucia | 4 |
| Y29 | [11WYr7Ek5uk](https://www.youtube.com/shorts/11WYr7Ek5uk) | Mati Clips (479 mil) | 55.398 | 3.693 | 23 | Easter egg / descubrimiento | — | RUBIUS ENCUENTRA UN QR EN GTA 6 Y LO ESCANEA EN LA VIDA REAL👀 | 13 |
| Y30 | [1Ba_U8Mr3dE](https://www.youtube.com/shorts/1Ba_U8Mr3dE) | SixStar (2 mil) | 38.092 | 2.930 | 12 | Lucía, pareja y relaciones | spreen intenta ligar en un callejón de GTA 6 y le sale mejo… | spreen intenta ligar en un callejón de GTA 6 y le sale mejor de lo que esperaba… | 4 |
| Y31 | [TIYLv7rwA_A](https://www.youtube.com/shorts/TIYLv7rwA_A) | WestCol FM (16 mil) | 38.004 | 2.000 | 21 | Radio y música | Westcol escucha una canción de Feid en GTA 6 y sale corrien… | Westcol escucha una canción de Feid en GTA 6 y sale corriendo del carro 😭 | 12 |
| Y32 | [1MHF6QYm1dQ](https://www.youtube.com/shorts/1MHF6QYm1dQ) | Clipazo (50) | 34.037 | 17.018 | 22 | No es gameplay (reacción, IRL… | KAPPAH INTENTA COMPRAR UN COCHE DE 400.000€ EN EL GTA VI DE… | Kappah intenta comprar un coche de 400.000€ en el GTA VI de Ibai #shorts | 0 |
| Y33 | [OwTnRTj805A](https://www.youtube.com/shorts/OwTnRTj805A) | ZonaGTA6 (36) | 27.334 | 1.367 | 10 | Fallo épico real | — | ¿Qué ha hecho Illojuan? ¡Ha BORRADO GTA 6! #Shorts | 2 |
| Y34 | [5ldKxeCJrCM](https://www.youtube.com/shorts/5ldKxeCJrCM) | WestCol FM (16 mil) | 23.799 | 1.587 | 21 | Susto con fauna | ¡El susto de Westcol cuando un cocodrilo le salió en la pla… | El susto de Westcol cuando un cocodrilo le salió en la playa de GTA 6 🤣 | 1 |
| Y35 | [-0E_Vf-IOf8](https://www.youtube.com/shorts/-0E_Vf-IOf8) | OnlyLoop Spanish (4 mil) | 12.328 | 725 | 20 | Narrado (voz en off) | ¿TOCARÍAS EL TRIÁNGULO? | Rubius es el PEOR copiloto de GTA 6 🚤😂 | 0 |
| Y36 | [ObELPK7dl5Q](https://www.youtube.com/shorts/ObELPK7dl5Q) | El Jake Clips (51) | 3.373 | 225 | 36 | NPC que se tuerce | Rubius pidió un UBER en GTA 6 y… 💀 | Rubius pidió un UBER en GTA 6 y… 💀 #gta6 | 0 |
| Y37 | [0O7PsvFrDW8](https://www.youtube.com/shorts/0O7PsvFrDW8) | Gta Universe HUB (64) | 1.624 | 90 | 34 | Easter egg / descubrimiento | GTA VI TIENE UNA COTORRA ARGENTINA | IlloJuan descubre una cotorra argentina en GTA VI #Shorts | 1 |
| Y38 | [hA2076kmL-E](https://www.youtube.com/shorts/hA2076kmL-E) | boloclips (798) | 1.546 | 77 | 33 | NPC que se tuerce | RUBIUS TIRA A UN NPC DESDE LA TORRE MÁS ALTA DE GTA 6 (mism… | rubius tira a npc desde la torre más alta #gta6 #elrubius #gta #gtaclips #viral | 1 |

### TikTok (20, solo metadatos y primer fotograma)

"Texto 1er fotograma" es lo que se lee en la portada original (originCover). "Par YT" = el mismo clip en YouTube dentro de la muestra.

| # | Clip | Cuenta | Vistas | Vistas/día | Dur. (s) | Tipo de momento | Texto 1er fotograma | Descripción | Coment. | Compart. | Par YT |
|---|---|---|---:|---:|---:|---|---|---|---:|---:|---|
| T1 | [532566](https://www.tiktok.com/@ohnepixel/video/7709548549083532566) | @ohnepixel | 8.700.000 | 414.286 | 42 | Realismo, detalle y física | Getting dr*nk on GTA 6 😳 | insane drinking physics 😳 #gta6 | 1.168 | 33.800 | — |
| T2 | [029330](https://www.tiktok.com/@juaniquilador/video/7712673557658029330) | @juaniquilador | 5.100.000 | 425.000 | 18 | Realismo, detalle y física | ¿Qué probabilidad había? XD | Esto solo me pasa a mi en GTA 6. #paratiiii #fyp #juansguarnizo | 1.394 | 53.300 | — |
| T3 | [379990](https://www.tiktok.com/@djmariioplus/video/7711810899115379990) | @djmariioplus | 4.800.000 | 320.000 | 25 | Lucía, pareja y relaciones | NOE PILLA A DJMARIIO LLAMANDO A MANDY 😂 | NOE PILLA A DJMARIIO LLAMANDO A MANDY 😂 #djmariio #gtavi | 2.318 | 88.200 | Y4 |
| T4 | [088342](https://www.tiktok.com/@djmariioplus/video/7709476694096088342) | @djmariioplus | 4.500.000 | 214.286 | 21 | Susto con fauna | DJMARIIO REACCIONANDO A LOS COCODRILOS DE GTA VI 😂 | COCODRILOS EN GTA VI (me lo compro 😂) #djmariio #gtavi | 1.356 | 31.800 | Y23 |
| T5 | [685462](https://www.tiktok.com/@ohnepixel/video/7709853112558685462) | @ohnepixel | 4.300.000 | 215.000 | 15 | Fallo épico real | GTA VI has NO Autosave 😳 | GTA VI forgot autosave 😳 #gta6 | 1.833 | 14.900 | — |
| T6 | [330390](https://www.tiktok.com/@besticlipsss/video/7709959856186330390) | @besticlipsss | 4.000.000 | 200.000 | 21 | No es gameplay (reacción, IRL… | No hay un solo momento en GTA6 con una diezmilésima pa… | No hay un solo momento en GTA6 con una diezmilésima parte de la perso… | 2.009 | 60.900 | — |
| T7 | [063318](https://www.tiktok.com/@djmariioplus/video/7711820504927063318) | @djmariioplus | 3.900.000 | 260.000 | 38 | Lucía, pareja y relaciones | DJMARIIO REVISA QUE NO ESTÉ NOE PARA VER A MANDY 😂 | DJMARIIO REVISA QUE NO ESTE NOE PARA VER A MANDY 😂 #djmariio #gtavi | 886 | 20.600 | Y10 |
| T8 | [398230](https://www.tiktok.com/@danirepclips/video/7710498255670398230) | @danirepclips | 3.800.000 | 211.111 | 23 | Realismo, detalle y física | — | Un túnel en GTA 6!! | 284 | 6.633 | — |
| T9 | [833486](https://www.tiktok.com/@overtime/video/7714528962029833486) | @overtime | 3.500.000 | 500.000 | 55 | No es gameplay (reacción, IRL… | Nick Eh 30 ends his GTA 6 marathon ❤️ | Now back to Family Friendly 🥺 @Nick Eh 30 #gta6 #gta #nickeh30 #stream | 3.613 | 36.100 | — |
| T10 | [399830](https://www.tiktok.com/@danirepclips/video/7709719466405399830) | @danirepclips | 3.100.000 | 155.000 | 26 | Realismo, detalle y física | — | Mi primera mega rampa en GTA 6 🥹 | 1.337 | 57.900 | — |
| T11 | [695894](https://www.tiktok.com/@djmariioplus/video/7710306001827695894) | @djmariioplus | 2.500.000 | 131.579 | 45 | Easter egg / descubrimiento | DJMARIIO ENCUENTRA EASTER EGG LA LLORONA GTA VI | DJMARIIO ENCUENTRA EL EASTER EGG DE LA LLORONA EN GTA VI 👀 #djmariio … | 1.415 | 36.500 | — |
| T12 | [998230](https://www.tiktok.com/@besticlipsss/video/7710645619919998230) | @besticlipsss | 2.200.000 | 122.222 | 11 | No es gameplay (reacción, IRL… | Este es el clip de GTA 6 más gracioso que he visto has… | Este es el clip de GTA 6 más gracioso que he visto hasta ahora #gta6 … | 1.046 | 36.200 | — |
| T13 | [411222](https://www.tiktok.com/@danirepclips/video/7710142003203411222) | @danirepclips | 1.800.000 | 94.737 | 49 | Realismo, detalle y física | — | robando un caza en GTA 6 | 580 | 17.400 | — |
| T14 | [723138](https://www.tiktok.com/@twitchparida/video/7712214956233723138) | @twitchparida | 1.700.000 | 121.429 | 52 | No es gameplay (reacción, IRL… | AURONPLAY le ENTRA un TROYANO por JUGAR GTA VI a 60 FPS | AURONPLAY le ENTRA un TROYANO por JUGAR GTA VI a 60 FPS #auronplay #t… | 383 | 5.718 | — |
| T15 | [985876](https://www.tiktok.com/@clispcats/video/7709229370312985876) | @clispcats | 1.500.000 | 68.182 | 62 | Lucía, pareja y relaciones | Hoy duerme en el sofá | #elrubius #elrubiusomg #lucia #gta6 #reaction | 501 | 3.254 | — |
| T16 | [484232](https://www.tiktok.com/@majozazaa/video/7709800604918484232) | @majozazaa | 1.500.000 | 75.000 | 12 | Lucía, pareja y relaciones | El bebé de Jason y Lucía 😭 | Me da tristeza y sentimiento 😭 JAJAJAAJAJJAJAJAA #gta #elmariana #elm… | 214 | 9.626 | — |
| T17 | [036980](https://www.tiktok.com/@juaniquilador/video/7713024635931036980) | @juaniquilador | 1.400.000 | 127.273 | 8 | Realismo, detalle y física | LO BUENO ES QUE YA APRENDIÓ XD | Soy el peor jugador de GTA 6 #paratiiii #fyp #juansguarnizo | 467 | 10.600 | — |
| T18 | [736854](https://www.tiktok.com/@rubi_clips/video/7708454475043736854) | @rubi_clips | 208.900 | 9.083 | 17 | Lucía, pareja y relaciones | Se golpeaba con la puerta intentando abrir a Lucía | Rubius se golpea la cabeza con la puerta de Lucia #rubius #gta #gta6 … | 20 | 450 | — |
| T19 | [855240](https://www.tiktok.com/@katthe.clips/video/7710062267705855240) | @katthe.clips | 159.300 | 7.965 | 40 | Susto con fauna | Cómo se asusta por pisarle la cola 😂😂 | como salta del susto #westcol #gta6 #susto #cocodrilos #parati | 11 | 240 | Y34 |
| T20 | [820161](https://www.tiktok.com/@e.liud/video/7715190664253820161) | @e.liud | 41.700 | 6.950 | 42 | NPC que se tuerce | BUSCANDO… (cortado) | Gta 6 el NPC INMORTAL ☠️ #flypシ #gta6 | 20 | 33 | — |

## Catálogo de momentos virales de GTA VI

Ordenado por peso en la muestra. "Remate" es el segundo del clip en que se cumple lo que promete el gancho.

| Familia | Clips en la muestra (mediana de vistas) | Ejemplos (remate) |
|---|---|---|
| **1. Lucía, pareja y relaciones** | YT 10 (750 mil) · TT 5 (1,5 M) | Y1 Outfits de Lucía (9,3 M; 9 s): corte a la cara seria de DjMaRiiO a los 3,6 s y vuelta a los outfits, así que se ve en bucle. T3/Y4 Noe pilla a DjMaRiiO llamando a Mandy (4,8 M TT): a los 9 s salta a la cámara de su cuarto y entra su pareja; remate a los 13 s ("estoy roleando") y cierre con "wasted". Y7 IlloJuan hace una misión sin Lucía (1,3 M): el propio juego avisa a los 0–3 s de que la relación ha bajado, y ella le escribe "¿Qué haces?" a los ~20 s |
| **2. Realismo, detalle y física** | YT 5 (743 mil) · TT 6 (3,5 M) | Y3 Rubius y los pies negros (2,4 M; 15 s): remate a los 10,5 s. Y6 DjMaRiiO dispara a un flotador para comprobar el realismo (1,7 M; 12 s): remate a los 10 s con zoom a su cara gritando. T1 OhnePixel y la física de beber (8,7 M). T2 JuanSGuarnizo, "¿Qué probabilidad había?" (5,1 M; 18 s). Y22 Un retrovisor mata a Rubius (291 mil): a los 11 s y luego "ELIMINADA" |
| **3. NPC que se tuerce** | YT 5 (587 mil) · TT 1 | Y14 Rubius tira a un NPC desde la torre (702 mil): lo lanza a los 19 s y el juego le da "nivel psicótico" a los 29 s. Y17 Engañan a Rubius (587 mil; 58 s; 1 corte): salta con una NPC al agua a los 13–15 s y le roban el coche. Y2 Speed contra un "Hulk" (5,2 M; 128 s; horizontal, en inglés) |
| **4. Vida real × juego** | Dentro de la 1 y la 5 | T3/T7 Noe (su pareja real) frente a Mandy (la del juego). Y5 Rubius escanea con su móvil real un QR del juego (2,2 M): remate a los 40 s, con la web "intervenida". Y15 Referencias a DaniRep en el juego, con la foto de su BMW real (660 mil) |
| **5. Easter egg o descubrimiento con remate visual** | YT 6 (415 mil) · TT 1 (2,5 M) | Y21 La cotorra argentina de IlloJuan (299 mil): ficha del animal a los 5 s e IlloJuan imitando el acento. Y19 Rubius entra en El Tacón (532 mil). T11 La Llorona, de DjMaRiiO (2,5 M): un mito latinoamericano |
| **6. Susto con fauna** | YT 2 (148 mil) · TT 2 (2,3 M) | T4/Y23 Cocodrilos de DjMaRiiO (4,5 M en TT, 272 mil en YT): grito y zoom a la cara a los 4 s ("me lo compro"). T19/Y34 Westcol pisa un cocodrilo (159 mil en TT, 24 mil en YT): a los 13 s |
| **7. Fallo épico real** | YT 3 (165 mil) · TT 1 (4,3 M) | Y20/Y26 IlloJuan borra GTA 6 nada más empezar (343 mil y 165 mil; el TikTok de Movistar eSports, 848 mil). T5 OhnePixel descubre que no hay autoguardado (4,3 M) |
| 8. Policía y 6 estrellas | YT 1 | Y8 IlloJuan consigue 6 estrellas (1,1 M). El comentario más votado (1,9 mil likes) cita que los dos se inclinan en cada giro: engancha la reacción física, no la persecución |
| 9. Final o spoiler | YT 1 | Y9 Kai Cenat llora con el final (919 mil; 16 s; etiqueta "*GTA VI ENDING*") |
| 10. Radio y música | YT 2 (313 mil) | Y16 xQc y una radio china (588 mil; horizontal). Y31 Westcol y una canción de Feid (38 mil). DjMaRiiO con Suzuki (2,1 M en TT) y "temazo" (1,2 M en YT). Tienen el riesgo de Content ID |
| Sin gameplay (reacción, IRL, noticia o meme) | YT 2 · TT 4 | Funcionan en TikTok (2,9 M de mediana), pero no son clips del juego |

Ningún viral es una misión de la historia ni una charla larga: 0/28 en YouTube y 0/18 en TikTok. El único que pasa en un menú es IlloJuan borrando el juego, y ahí el error es el remate.

### Mismo momento, distinto resultado
Son las comparaciones más limpias de la muestra:

| Momento | Ganador | Perdedores | Qué cambia |
|---|---|---|---|
| Rubius tira a un NPC de la torre | Mati Clips, 18 nov: **702 mil** | boloclips, 19 nov: **1,5 mil** (×455 menos) | Es el mismo vídeo con el mismo rótulo. Solo cambian el día y el canal |
| Rubius y el QR | FaunGTA, 23 nov: **2,2 M** (48 s; sin gancho; acaba en la web real) | Mati Clips, 24 nov: 55 mil (23 s; corta antes del remate real, en una repetición) | El ganador llega primero y enseña el remate completo |
| La cotorra argentina de IlloJuan | Mati Clips, 19 nov: **299 mil** (cam grande; descubrimiento a los 5 s) | chita clips, mismo día: 21 mil. Gta Universe HUB, 21 nov: **1,6 mil** (cam en caja pequeña; descubrimiento a los 15 s) | Llega primero, enseña el descubrimiento antes y pone la cara grande |
| IlloJuan borra GTA 6 | Paconi, 18 nov: **343 mil** (102 s; horizontal) | 5 canales el mismo día o el siguiente: de 165 mil a 2 mil | Aquí gana el canal con más historial (26 mil subs), no el primero |
| **El Uber de Rubius (el nuestro)** | **TikTok de Vice Reactions: >8 mil en 3 días** | En YouTube: ModoCaos (26 nov) 13,7 mil; El Jake Clips (24 nov, empieza por el remate y cierra con "¿QUERÉS MÁS? SEGUIME") 3,4 mil | En YouTube nadie lo hizo despegar. Es un momento de reacción, del tipo que funciona en TikTok |

## Fórmulas de gancho y título que funcionan (clickbait real)

| Fórmula | Ejemplo real (texto en pantalla → título) | Vistas | ¿Se cumple? |
|---|---|---:|---|
| **Intriga en el gancho y respuesta en el título** | "RUBIUS DESCUBRE UN DETALLE ASQUEROSO AL DUCHARSE EN GTA VI" → "Rubius descubre que los pies en GTA 6 están NEGROS 🤢" | 2,4 M | Sí, a los 10,5 s |
| **STREAMER + verbo de resultado + objeto concreto** | "RUBIUS TIRA A UN NPC DESDE LA TORRE MÁS ALTA DE GTA 6" | 702 mil | Sí, a los 19 s |
| Resultado corto con giro | "UN RETROVISOR MATA A RUBIUS" | 291 mil | Sí, a los 11 s |
| Resultado en pasiva o víctima | "ENGAÑAN A RUBIUS EN GTA VI 🚗🥷" | 587 mil | Sí, a los 15 s |
| **Promesa de prueba** | "DJMARIIO COMPRUEBA EL REALISMO DE GTA VI 😂" | 1,7 M | Sí, a los 10 s |
| **POV relatable** | "POV: haces UNA misión sin tu novia en GTA 6" (fijo) → "…y se le raya 💔" | 1,3 M | Sí |
| Dos personajes, IRL | "NOE PILLA A DJMARIIO LLAMANDO A MANDY 😂" | 4,8 M TT · 2,3 M YT | Sí, a los 13 s |
| Pregunta de un personaje, citada | "LUCÍA LE PREGUNTA A AURON ¿ESTOY FEA?" | 145 mil | Sí: remate de Lucía a los 32 s |
| Streamer reaccionando a algo concreto | "DJMARIIO REACCIONANDO A LOS COCODRILOS DE GTA VI 😂" | 4,5 M TT | Sí, a los 4 s |
| Primera persona (solo en la cuenta del streamer) | "Esto solo me pasa a mi en GTA 6." · "Mi primera mega rampa en GTA 6 🥹" | 5,1 M · 3,1 M TT | — |
| ✗ Pregunta al espectador sin relación con el clip | "¿TOCARÍAS EL TRIÁNGULO?", con narrador | 12 mil | **No: clickbait falso** |
| ✗ Intriga vaga | Portada "TODAVÍA NO SE RECUPERA EN SERIO" | 113 mil | Dudoso |

En los 1.218 Shorts de GTA VI en español, los 100 más vistos frente al resto:
- MAYÚSCULAS en 3 o más palabras: 49 % frente a 24 %;
- emoji: 77 % frente a 58 %;
- "…" o "y…": 4 % frente a 9 %;
- preguntas: 2 % frente a 7 %.

En YouTube el título que gana **dice qué pasa**; la intriga va en el gancho de texto. En TikTok, la intriga del Uber ("Y PASÓ ESTO" / "acaba fatal 💀") sí funcionó.

## Qué hace que la gente se quede y qué la echa
No hay retención pública. Esto sale de comparar virales con bajos y de los pares de arriba.

**Lo que tienen los que retienen:**
- **La situación se entiende en el segundo 0**, por el texto de gancho (20/28 virales) o por la imagen. Que haya voz no es imprescindible:
  - en "DjMaRiiO revisa que no esté Noe" (3,9 M en TT) casi no habla;
  - en los pies negros, Rubius empieza a hablar a los ~5 s.
- **Una sola toma con la reacción entera.** Mediana de 0,76 cortes cada 10 s. Cuando hay cortes, son zooms a la cara en el pico: Y1, Y6, Y23.
- **Remate visible y corte ≤2,5 s después.** La mediana entre la última frase y el final es 2,48 s.
- **Clips muy cortos que se ven en bucle.** 5 de los 28 virales duran ≤16 s, entre ellos el más visto (9 s, vuelve al principio).
- **Finales:**
  - remate, frase o remate mudo: 9/28;
  - reacción: 6/28;
  - corte seco: 11/28;
  - cierre natural: 1/28;
  - bucle: 1/28;
  - llamadas a la acción: 0/28.

**Lo que tienen los de pocas vistas (10 de contraste):**
- copias tardías del mismo momento (4/10);
- cam pequeña o sin cara (4/10);
- planteamiento lento (la cotorra tarda 15 s, frente a 5);
- pregunta sin relación más narrador (12 mil);
- empezar por el remate y una tarjeta final de "SEGUIME" (3,4 mil);
- cortar antes del remate real (QR de Mati, 55 mil);
- IRL sin juego (Kappah, 34 mil).

## TikTok frente a YouTube Shorts

Mismo clip de DjMaRiiO en las dos redes (31 pares):

| Gana en TikTok (×TT/YT) | Gana en YouTube (×TT/YT) |
|---|---|
| Intenta no romper el coche y pasa esto (×24,7) | Los outfits de Lucía (×0,1: 9,3 M en YT) |
| Cocodrilos en GTA VI, "me lo compro" (×16,5) | Pack opening (×0,1) |
| Se tira al agua y aparece un cocodrilo (×7,4) | ¿Qué hay en el cielo? (×0,3) |
| Iguana, pelícano, embarazada (×4,6–5,1) | Un perro le persigue · prueba la 1.ª persona · físicas y realismo (×0,5) |
| Revisa que no esté Noe (×4,5) · Noe le pilla llamando a Mandy (×2,1) | Comprueba el realismo (×0,6) |

**Lectura:**
- **TikTok premia la emoción del streamer:** gritos, sustos con animales, accidentes y la vida real (su pareja).
- **YouTube Shorts premia lo que se entiende sin sonido y en bucle:** Lucía, curiosidades visuales y realismo.
- En los 1.193 TikTok y los 1.218 Shorts:
  - TikTok admite 61–90 s sin pérdida (rendimiento relativo 1,00); YouTube los castiga (0,30).
  - La mediana del top 100 dura 30 s en TikTok y 22,5 s en YouTube.
- En TikTok mandan las cuentas de los propios streamers. Mediana por vídeo de GTA VI:
  - JuanSGuarnizo, 348 mil; DjMaRiiO, 281 mil; DaniRep, 249 mil;
  - cuentas de clips en español: rubi_clips, 64 mil; clispcats, 45 mil; chibiclips2000, 5,6 mil; katthe.clips, 4 mil. La excepción es twitchparida (298 mil).
- En YouTube Shorts, en cambio, canales de clips pequeños llegan a millones (punto 11 del resumen).
- Nuestros datos van en la misma línea: Uber (NPC y reacción) en TikTok y excavadora (física) en YouTube.

## Monetización y conversión

### Nuestras métricas (9 dic) frente a la muestra

| Métrica | Vice Reactions | Muestra |
|---|---|---|
| Comentarios | 0 en 12,2 mil vistas de TikTok | Mediana de 0,31 por cada 1.000 vistas en TikTok y 0,18 en YouTube. Con nuestras vistas, lo esperable serían unos 4 en TikTok. Tener 0 es poco, pero cabe en el ruido |
| Visitas al perfil | 28 (0,23 % de las vistas) | Sin dato público para comparar. Los canales de clips pequeños tienen ratios de vistas por suscriptor de miles a 1 (ver abajo) |
| YouTube | 88 vistas en 28 días; gana la excavadora | El mismo Uber, subido por otros 2 canales, sacó 3,4 mil y 13,7 mil. Los momentos de física y realismo son los que despegan en YouTube |

### Qué provoca comentarios
Comentarios por cada 1.000 vistas (‰), de más a menos:
- **Identidad latina o nacional.** La cotorra argentina: 1,75 ‰, con comentarios sobre el acento, el más votado con 2,3 mil likes. IlloJuan y Michelo (Venezuela): 1,32 ‰.
- **Momento "histórico".** IlloJuan borra GTA 6: 1,52 ‰ (comentarios del tipo "yo estuve aquí"). Hay otra versión con 0,80 ‰.
- **Música.** xQc y la radio: 1,02 ‰.
- **Trucos y correcciones.** El comentario más votado del QR (3,3 mil likes) explica cómo hacer la misión. Los de Kai Cenat explican cómo conseguir el final bueno.
- **Debate sobre el realismo** ("¿no querías realismo?"): 0,39 ‰.
- **Doble sentido** con Lucía ("sí, sí, las físicas"): 0,30 ‰.
- **Lo que no funcionó:**
  - las preguntas en la descripción ("¿Cuántas estrellas le das? 👇", "¿Qué hace él?"): 0 comentarios en 2/2;
  - una pregunta fijada en inglés: 0,13 ‰, por debajo de la mediana.

### Qué lleva al perfil
- **Comentario fijado:** 7/28 virales lo usan y 0/10 de los bajos.
  - DjMaRiiO fija sorteos ("Seguidme para códigos de GTA 6…").
  - Otros canales piden la suscripción o fijan un chiste.
- **Sagas con personajes recurrentes, no partes de un mismo clip.** Las dos mejores cifras de DjMaRiiO en TikTok (4,8 M y 3,9 M) son capítulos de la saga Noe y Mandy: varios clips en días distintos, cada uno cerrado.
- **Las "partes" no funcionan.** "El easter egg alienígena – PARTE 4" sacó 25 mil en YT y 33 mil en TT, y 0 virales llevan "parte".
- **Seguidores frente a vistas en YouTube:** 13/28 virales son de canales con menos de 2.000 suscriptores:
  - Rubius Clips | GTA VI: 611 subs, 2,4 M;
  - FaunGTA: 723 subs, 2,2 M;
  - clipspepinos: 486 subs, 1,3 M;
  - Seis Estrellas: 208 subs, 703 mil.

  El algoritmo reparte el clip, pero la gente sigue al streamer, no a quien lo corta.
- **Seguidores frente a vistas en TikTok** (capturas de buscador, sin verificar):
  - @djmariioplus: ~1,5 M de seguidores;
  - @danirepclips: ~2,3 M;
  - @juaniquilador: ~11 M;
  - @twitchparida: ~81 mil, con un clip de 2,7 M;
  - @clispcats: ~19 mil, con uno de 1,5 M.

### Duración y Creator Rewards (TikTok)
- En 1.193 TikTok de GTA VI de 32 cuentas (desde el 17 nov), el 26,5 % pasa de 60 s: 20,8 % entre 61 y 90 s y 5,7 % de más de 90 s.
- De los 101 con ≥1 M, 16 pasan de 60 s; de los 100 más vistos, 16 (10 de ellos de 61–90 s).
- **Dentro de cada cuenta, los de 61–90 s rinden igual que los de ≤60 s.** La mediana relativa a su cuenta es 1,00 en los dos grupos, y el 31 % dobla la mediana de su cuenta, frente al 28–34 % de los cortos.
- Hay cuentas que publican casi todo por encima de 60 s, probablemente por Creator Rewards: chibiclips2000 (99 %), clispcats (79 %) y elsamjiro (100 %).
- **En YouTube no:** los de 61–90 s rinden 0,30 veces la mediana de su canal, y además se exponen al bloqueo por Content ID de más de 1 min.

### Requisitos y política de contenido no original (a diciembre de 2026)

| Red | Requisitos | Contenido de otros | Fuente |
|---|---|---|---|
| **TikTok** (Creator Rewards) | 10.000 seguidores, 100.000 vistas en 30 días, 18+, vídeos **de más de 1 min** y originales. Solo en algunos países: las listas de 2026 citan EE. UU., Reino Unido, Alemania, Japón, Corea del Sur, Francia y Brasil. **Comprueba en la app si tu país es elegible** | No pagan las resubidas, las ediciones mínimas ni el contenido con marca de agua ajena, que tampoco entra en el "Para ti". Hay quejas de descalificaciones por "contenido no original" sin explicación (mayo de 2026) | Fuentes secundarias de 2026: [ttcalculator](https://ttcalculator.net/learn/creator-rewards-program/), [timetopost](https://timetopost.co/blog/tiktok-creator-rewards-requirements-2026/), [findclout](https://findclout.com/blog/tiktok-creator-rewards-reposted-clips), [opus.pro](https://www.opus.pro/blog/tiktoks-new-algorithm-2026). La página oficial de Creator Academy no cargó, y las normas del "Para ti" ([publicadas el 25 ago 2026, vigentes desde el 24 sep](https://www.tiktok.com/community-guidelines/en/fyf-standards)) no mostraron ese apartado |
| **YouTube** (YPP, Shorts) | Hoy: 1.000 suscriptores y 10 M de vistas de Shorts en 90 días, o 4.000 horas. **Desde el 1 feb 2027:** las solicitudes nuevas necesitarán 20 M de vistas de Shorts en 90 días o 8.000 horas en 365, y **los anuncios en Shorts solo se activarán con ≥10 M de vistas de Shorts en 90 días**. Los miembros actuales mantienen el acceso | No generan ingresos los "Shorts no originales": clips sin editar, resubidas de otros creadores y recopilaciones sin contenido original añadido | [Tubefilter, 10 ago 2026](https://www.tubefilter.com/2026/08/10/youtube-partner-program-ad-eligibility-requirements-shorts/) · [Política de monetización de Shorts](https://support.google.com/youtube/answer/12504220?hl=en) (sin fecha; ©2026) |
| **Facebook** | Programa de monetización de contenido de Meta | Desde julio de 2025, quien reutiliza contenido ajeno de forma repetida pierde monetización y alcance. **En marzo de 2026 lo amplían:** "mirar a la vez", reaccionar con gestos, juntar clips o narrar lo que ya se ve sin aportar nada cuentan como no original. Las cuentas que publican sobre todo eso pueden dejar de recomendarse y perder la monetización | [Meta, mar 2026](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/) · [TechCrunch, 14 jul 2025](https://techcrunch.com/2025/07/14/following-youtube-meta-announces-crackdown-on-unoriginal-facebook-content) |
| **Instagram** | — | **Desde el 30 abr 2026**, las cuentas agregadoras (que republican sobre todo contenido ajeno) dejan de salir en recomendaciones, aunque sus seguidores siguen viéndolas. Lo valoran por ventanas de 30 días. Marcas de agua o recortes mínimos no cuentan como originales; las ediciones que aportan algo de verdad, sí. Si hay duplicados, solo se recomienda el original | [Instagram Creators](https://creators.instagram.com/blog/rewarding-original-creators-on-instagram) · [TechCrunch, 30 abr 2026](https://techcrunch.com/2026/04/30/instagram-restricts-reach-of-content-aggregators-in-new-crackdown/) · [Tubefilter, 30 abr 2026](https://tubefilter.com/2026/04/30/instagram-removes-algorithm-recommendations-repost-content-aggregator) |

**Campañas de clipping de pago:**
- No encontré campañas públicas de DaniRep, IlloJuan, Rubius, DjMaRiiO, Westcol ni Spreen.
- El mercado general paga por cada 1.000 vistas verificadas, alrededor de 1 US$. La mediana que publica Content Rewards es de 1,09 US$ en 707 campañas (10 nov 2026), según un resumen de buscador sin verificar.
- El rango va de 0,2 a 6 US$. Exigen la aprobación del clip y tienen presupuestos finitos: [Content Rewards](https://contentrewards.com/articles/how-much-do-clippers-make), [cut.pro, 23 ago 2026](https://cut.pro/es/blog/economia-clipping-pago-dolar-por-mil-views-2026).
- En Kick hay streamers que pagan a redes de clippers: N3on dice haber gastado 1,4 M US$ en 5 semanas ([Streams Charts, 21 may 2026](https://streamscharts.com/news/manufactured-virality-how-paid-clipping-networks-became-streamer-marketings-hidden-engine)).
- **Pendiente:** buscar a nuestros streamers por nombre en Content Rewards, Whop y Ssemble, o preguntar en sus Discord. Para un canal de clips, una campaña oficial es la forma más directa de cobrar sin depender de la política de contenido no original.

## Comparación con las reglas actuales y con el Uber

| Regla actual | En los virales de GTA VI | Veredicto |
|---|---|---|
| R1. Cara en el primer fotograma | 26/28 YT · 17/18 TT | **Se confirma** |
| R2. Voz en ≤1 s | 19/28 (Whisper; puede contar ruido del juego). En Noe (3,9 M TT) casi no hay voz y en los pies negros llega a los 5 s | **Matizar:** lo imprescindible es que la *situación* se entienda en ≤1 s, por texto o por imagen |
| R3. Planteada en ≤3 s | 20/28 con texto desde el segundo 0 | Se confirma |
| R4. Gancho de ≥4 s, en la unión, ~6 palabras | Mediana de 4,5 s; 3/20 fijos todo el vídeo (POV, etiqueta, lista); de 5 a 12 palabras | **Se confirma, y contradice nuestros 3 s** |
| R5. El gancho no es imprescindible | 20/28 lo llevan, pero 2 del top 5 no (Speed y el QR) | Se mantiene |
| R6. Cam arriba (~1/3) | 21/28; 1 invertido (juego arriba; 2,4 M); 5 horizontales (3 en inglés y 2 de IlloJuan borrando el juego en el menú de la PS5) | Se confirma |
| R7. Pocos cortes | Mediana de 0,76 cortes cada 10 s; 11/28 con ≤0,5 | Se confirma, igual que la continuidad sin cortes |
| R8. ≤60 s | YT: 24/28 (los 4 de más son horizontales y de canales grandes); top 100 de 1.218: 0 | **YouTube: se confirma. TikTok: lo contradice** (61–90 s rinden igual) |
| R9. Final en el remate y corte ≤3 s | Cola mediana de 2,48 s. Remate, frase o reacción: 15/28; corte seco: 11/28 | Se confirma lo del corte. El corte seco también funciona si el remate ya pasó |
| R10. Sin partes | 0/28 virales; "PARTE 4" de DjMaRiiO: 25–33 mil | **Se confirma.** Mejor sagas que partes |
| R11. Título con nombre, en presente, sin preguntas | 97 % llevan nombre; preguntas: 2 % del top 100 frente a 7 % del resto | Se confirma |
| R13. Subtítulos opcionales | 14/28 virales (en el estudio del 24 nov, 4/15). Hay karaoke en MAYÚSCULAS en Y3, Y7, Y9 e Y27 | **Apoya nuestro karaoke** |
| R14. 60 fps | Fuente a ≥50 fps: 18/28 virales frente a 5/10 bajos | Apoyo débil |
| Clickbait real | Real en 33/38. El único falso tuvo 12 mil | **Se confirma** |
| §8 Tipos: NPC lo primero | NPC: mediana de 587 mil. Lucía y relaciones es más frecuente; realismo y física rinden igual o más | **Ampliar §8** |

**El Uber frente a lo encontrado:**
- **Se confirma:**
  - interacción con un NPC, un solo tramo de ~1 min y gancho de intriga que se cumple: el Short de YouTube más parecido (Engañan a Rubius) lleva 587 mil;
  - el comentario más votado marca el mejor momento: en casi todos los virales, el top cita el remate.
- **Se matiza:** el Uber es un momento de reacción y en YouTube no despegó con nadie. Además, se subió semanas después de que otros canales lo publicaran.

### Propuestas de cambio de reglas (solo propuesta; no se ha editado nada)

1. **Duración por plataforma.**
   - YouTube: ≤45 s, mejor de 10 a 35, y nunca más de 60.
   - TikTok: si la historia da para más, una versión de **61–75 s sin relleno**, que es la que podría entrar en Creator Rewards si el país es elegible. Si no da, la corta. La cifra mágica no es 60.
2. **Publicar en ≤24–48 h desde el directo.**
   - Prioridad a los VOD del día.
   - Si un momento ya lo han subido 2 o más canales con más de 100 mil vistas, descartarlo o buscar otro ángulo. Las copias tardías sacan entre 40 y 450 veces menos.
3. **Ampliar §8 con las familias que más se repiten:**
   - Lucía, pareja y relaciones (incluida la vida real del streamer);
   - realismo, detalle y física;
   - susto con fauna;
   - vida real × juego;
   - easter egg con remate visual;
   - fallo épico.

   La radio y la música bajan: hay riesgo de Content ID y solo 2/38 en la muestra.
4. **Elegir la plataforma según el momento.**
   - Grito, susto, NPC o pareja → TikTok primero.
   - Imagen que se entiende sin sonido (Lucía, realismo, curiosidad) → YouTube primero, en ≤20 s y que pueda verse en bucle.
5. **Gancho de 4–5 s** (hoy son 3), o fijo todo el vídeo si es POV o etiqueta.
   - Tipos que funcionan: situación, resultado, promesa ("COMPRUEBA…"), POV y pregunta de un personaje citada.
   - Prohibido: preguntas al espectador que no tengan que ver con el clip.
6. **Título.**
   - En YouTube, el resultado concreto: "Rubius tira a un NPC desde la torre más alta de GTA 6".
   - En TikTok, la intriga real ("…Y PASÓ ESTO", "acaba fatal 💀") se mantiene.
7. **Comentarios.**
   - Quitar las preguntas de la descripción.
   - Fijar un comentario con un dato útil (truco, ubicación o cómo se hace) o con un chiste.
   - Priorizar momentos que inviten a corregir, al debate del realismo o a la identidad latina (acentos, países, artistas).
8. **Conversión.**
   - Medir el éxito en vistas: los clips sueltos no dan seguidores (13/28 virales son de canales con menos de 2.000 subs).
   - Para llevar al perfil: sagas con personajes recurrentes publicadas en días distintos y cerradas cada una, y una marca visual constante.
9. **Originalidad, por la monetización en las 4 redes.**
   - Que cada Short aporte algo propio y visible: gancho y título propios, subtítulos editados, contexto y montaje con criterio.
   - Nunca resubir con marcas de agua ajenas.
   - El formato narrado con voz en off no es la solución: sacó 12 mil.
10. **Scout.**
    - Añadir palabras clave por familia: cocodrilo, Lucía, novia, relación, pies, ducha, realismo, QR, "me lo compro"…
    - Dar más peso a los picos de grito.
    - Evidencia:
      - los cocodrilos de DjMaRiiO (4,5 M en su TikTok) no salen en el top 6 del scout de su Día 1;
      - los pies y el café de IlloJuan no salen en el top 12 del #1, porque los candidatos de radio lo llenan.

## Momentos que podríamos cortar

Están en VOD que ya tenemos en `creadores/` y se pueden localizar en sus subtítulos. Ninguno se ha cortado aún.

| Prioridad | VOD | Minuto | Qué pasa | Por qué |
|---|---|---|---|---|
| 1 | DjMaRiiO, "GTA 6 · Día 1" (`biUVW6Q0f2g`) | **2:26:05–2:26:45** | Va en barca, ve un cocodrilo, grita y "me lo compro" | **Su TikTok de este momento tiene 4,5 M** (y 272 mil en YT). Es un susto con fauna, del tipo que gana en TikTok. El scout no lo vio. Ojo: DjMaRiiO ya lo publicó, así que nuestra versión tiene que aportar algo propio (gancho, subtítulos) |
| 2 | IlloJuan, "GTA VI #1" (`Iv5554I-7eg`) | **1:28:55–1:30:20** (recortar a ≤45 s) | Se pone bañador y chanclas: "pies de Jason", los pelos de las piernas y el nivel de detalle | Detalle de realismo, como los pies negros de Rubius (2,4 M en YT). Para YouTube |
| 3 | IlloJuan, "GTA VI #1" | **1:35:30–1:36:40** | Se hace un café y decide a qué ritmo se lo bebe: "esto es los Sims" | Vida cotidiana y realismo, como el café a su novia (703 mil) y la ducha de Auron (215 mil) |
| 4 | IlloJuan, "GTA VI #1" | 3:12:50–3:14:00 | Arregla la casa "como mi padre un domingo" y el juego le dice que así fortalece la relación con Lucía | Relación con Lucía (la misión sin Lucía tiene 1,3 M) y chiste con el que es fácil identificarse. Confianza media |
| 5 | DjMaRiiO, Día 1 | 3:27:40–3:28:40 | Mueve un objeto, se cae y se rompe: "qué realismo" | Física y realismo, como "comprueba el realismo" (1,7 M). Hay que verlo en la imagen antes de elegirlo |

**Fuera de nuestros VOD:**
- Los virales de Rubius (pies negros, torre, QR, retrovisor, engaño) salen de su directo de Twitch. Los vídeos editados de su canal que revisé no los tienen (subtítulos de `FGjq3WXpEGU` e `iJBRYwSiYGE`), y el VOD largo `P0x2HoLa_0w` no se pudo leer por el bloqueo antibot.
- Además, ya los han subido muchos canales. Por la regla 2, no vale la pena recortarlos ahora.

## Método y límites
- **Descubrimiento en YouTube:**
  - 32 búsquedas `ytsearch150` y 16 páginas de hashtag (`/hashtag/<x>/shorts`), con títulos por oEmbed (5.042);
  - pestañas /shorts de 192 canales (25.560 Shorts), filtradas a GTA VI y a nombres de streamers;
  - metadatos (vistas, fecha, duración, likes) leídos de la página pública de 1.932 Shorts, de los que 1.218 son de GTA VI desde el 17 nov. Quedaron sin leer ~7.800 IDs por el bloqueo (ver abajo).
- **Descubrimiento en TikTok:**
  - semillas con WebSearch (`allowed_domains: tiktok.com`) y, después, la API pública de listado de 36 cuentas, a la que yt-dlp llega por `tiktokuser:<secUid>` (7.991 vídeos, 1.193 de GTA VI);
  - seguidores, de capturas de buscador.
- **Por vídeo:**
  - 360p con `-S res:360`, más `.info.json` y hasta 60 comentarios top;
  - hoja de contacto (0–3 s a 2 fps y 1 fps del resto);
  - cortes con `select='gt(scene,0.3)'` en el fotograma entero y por franjas 40/60;
  - SSIM entre el primer y el último fotograma;
  - voz con faster-whisper small (CPU; idioma forzado);
  - número real de comentarios leído de la página;
  - gancho, layout, remate y final, leídos a mano de las hojas.
- **TikTok, sin vídeo:**
  - La página de cada vídeo (y las de /discover) devuelve un reto JavaScript antibot (WAF). yt-dlp lo resuelve solo, pero eso es saltarse una detección de bots, así que **dejé de usarlo y no bajé ningún vídeo de TikTok**: el único de prueba lo borré.
  - De TikTok hay métricas de la API de listado (vistas, likes, comentarios, compartidos, guardados, duración, música y fecha) y la portada original (primer fotograma).
  - Los TikTok de DjMaRiiO y Westcol se analizan con su copia de YouTube.
  - No hay comentarios de TikTok.
- **Bloqueo de YouTube:**
  - Tras ~1.900 lecturas de páginas, yt-dlp empezó a recibir "Sign in to confirm you're not a bot" de forma intermitente. Bajé el ritmo, paré la lectura masiva y reintenté.
  - Quedaron fuera un Short (ModoCaos, el Uber; solo hay metadatos) y los subtítulos del VOD largo de Rubius.
  - No usé cookies ni inicié sesión.
- **Sesgos:**
  - las vistas son acumuladas y de 2 a 22 días;
  - las listas de canales se filtraron por nombres de streamers;
  - en YouTube, los rasgos del título se comparan solo dentro de esa lista;
  - 6/38 son en inglés;
  - DjMaRiiO tiene 6 clips distintos (a propósito, para comparar plataformas);
  - "remate", "tipo de momento" y "primer fotograma" los clasifiqué a mano;
  - Whisper sin VAD puede dar voz a los 0,0 s por ruido del juego;
  - no hay datos de retención de otros canales.
- **Copyright:** en este informe solo hay frases cortas, nada de transcripciones. Los vídeos se quedan en local para estudio.
- **Disco:** `referencias_media/gta6/` ocupa ~150 MB.
