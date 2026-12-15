# Shorts publicados: lo aprendido y cómo rehacerlos

Resumen del 14 dic 2026, hecho antes de borrar los vídeos. Los 43 shorts están en YouTube, comprobados uno a uno con su API (procesados, sin ninguno que falte). Aquí queda lo que hacía falta de ellos; las reglas vigentes siguen en `SKILLS_GTA6_SHORTS.md` y la evidencia, en `aprendizaje/patrones.md`.

## Lo que enseñan

1. **Nuestro montaje aplasta el sonido; los clips no eran planos.** Corrige el estudio del 13 dic.
   - Subidas fuertes de volumen cada 10 s en DaniRep (14 vídeos): **1,4 en el original y 0,2 ya montado**. Los virales tienen 0,7, medidos también ya montados.
   - Causa: `loudnorm` en `gta_shorts.py`. Nuestros originales llegan bajos (−23 LUFS, con picos a −4), no se pueden subir a −14 sin pasarse de pico y el filtro cambia solo a modo dinámico: baja los gritos y sube los silencios.
   - Prueba con 23 clips (mismo tramo, sin cortes):

     | | Subidas/10 s | Pico sobre la media | Sonoridad | Pico máximo |
     |---|---:|---:|---:|---:|
     | Original | 1,46 | 11,5 dB | −22,9 LUFS | −4,1 dB |
     | Montaje actual (`loudnorm`) | 0,77 | 7,6 dB | −15,0 LUFS | −3,0 dB |
     | Ganancia fija + el mismo limitador | **1,36** | **9,5 dB** | −15,2 LUFS | −3,0 dB |

   - **Aplicado el 14 dic** (`gta_shorts.py` y `comparar.py`): ganancia fija hasta **−16 LUFS** y limitador a −2 dB. A −14 el limitador todavía recortaba los golpes (1,01); a −16 caben (1,25 de 1,42, mismo rango dinámico que el original). Los virales están a −17,5 LUFS con picos a −1,9 dB, así que no salimos más bajos que ellos.
   - Comprobado en un montaje real (la carrera de IlloJuan): −16,0 LUFS, pico −1,9 dB y 1,18 subidas cada 10 s, las mismas que el original (con `loudnorm`, 0,24).
   - Cada short lleva `"audio": "ganancia_fija"` en `shorts.jsonl`: así se podrá comparar en TikTok con los de antes.
2. **El ritmo cambia según el streamer** (original, versión normal, mediana): Rubius 1,9 subidas cada 10 s; DaniRep, 1,6; IlloJuan, 1,1. IlloJuan cuenta más que grita, y aun así tiene 3 de nuestros 4 mejores en TikTok: **más gritos no es más vistas** (n=4).
3. **Los 3 largos de IlloJuan que despegaron en TikTok** (68–75 s) comparten: una sola historia, la primera subida en ≤3 s y el remate entre el 32 % y el 61 % del vídeo.
4. **El tramo más largo sin subidas no separa** a virales de flojos (16,7 s los dos). La regla «algo fuerte cada 10–15 s» del 13 dic es una guía, no algo probado.
5. **YouTube está parado:** 133 vistas en todo el canal y **0 en los 9 Shorts que han salido desde el 11 dic**, incluido el primero espaciado (14 dic, 12:00, mirado casi 7 h después). [hipótesis] El problema está en el canal y no en los clips, porque los mismos hacen miles en TikTok. Se confirma mirando las impresiones en YouTube Studio.
6. **Partes frente a sueltos en YouTube:** 12 partes, 1,3 vistas de media; la serie del Infernus, con remate propio en cada parte, también va a 0. Con tan poco alcance no prueba nada, pero nada apoya volver a las partes.
7. **Fallos de producción que no deben repetirse:** audio de un tramo más corto que el vídeo (ya lo frena `check_audio`), tramos que empiezan antes de lo pedido (tabla de abajo) y cortar planteamiento para bajar de 45 s (`dani_no_explota`, rehecho).

## Fichas

«Remate» = segundo en que pasa lo que promete el gancho. «Subidas/10 s» = medidas en el original; «—» = ya no estaba el original. TikTok: última cifra que pasó el usuario (10 dic); «?» = sin dato. YouTube: vistas del 14 dic.

### ElRubius

| Short | Dura | Remate | Subidas/10 s | TikTok | YouTube | Gancho |
|---|---:|---:|---:|---|---|---|
| rubius_6_estrellas_p1 | 58 s | — | — | ? | [cgMP0Wu_Enw](https://youtube.com/shorts/cgMP0Wu_Enw) · 0 | ¿SE PUEDEN CONSEGUIR 6 ESTRELLAS EN GTA 6? |
| rubius_6_estrellas_p2 | 43 s | — | — | ? | [PeIEjFt8UE4](https://youtube.com/shorts/PeIEjFt8UE4) · 2 | LO DERRIBAN... Y SE SUBE A UN TANQUE |
| rubius_6_estrellas_p3 | 41 s | — | — | ? | [vhZgrHwi-qc](https://youtube.com/shorts/vhZgrHwi-qc) · 0 | TANQUE CONTRA TANQUE POR LAS 6 ESTRELLAS |
| rubius_6_estrellas_p4 | 54 s | — | — | ? | [HivD1lU69y4](https://youtube.com/shorts/HivD1lU69y4) · 3 | ESTO PASA SI TIENES 6 ESTRELLAS EN GTA 6 |
| rubius_aeropuerto_p1 | 59 s | — | — | ? | [mH6YwlCQwWs](https://youtube.com/shorts/mH6YwlCQwWs) · 1 | ¿SE PUEDE PASAR UN ARMA POR EL AEROPUERTO DE GTA 6? |
| rubius_aeropuerto_p2 | 57 s | — | — | ? | [yMHMQ3ZzeZA](https://youtube.com/shorts/yMHMQ3ZzeZA) · 0 | HUYE DE LA POLICÍA... DENTRO DE UN AVIÓN |
| rubius_aeropuerto_p3 | 55 s | — | — | ? | [3pmsK-RVNLc](https://youtube.com/shorts/3pmsK-RVNLc) · 3 | SE ROBÓ UN AVIÓN EN GTA 6 |
| rubius_base_militar_p1 | 58 s | — | — | ? | [LAuSYvT_irg](https://youtube.com/shorts/LAuSYvT_irg) · 3 | LO ECHARON DE LA BASE MILITAR... Y VOLVIÓ |
| rubius_base_militar_p2 | 34 s | — | — | ? | [xF8tHySu-_8](https://youtube.com/shorts/xF8tHySu-_8) · 0 | «MENUDA OBSESIÓN TIENEN CON NOSOTROS» |
| rubius_base_militar_p3 | 48 s | — | — | ? | [xTPUn-9WxJo](https://youtube.com/shorts/xTPUn-9WxJo) · 4 | RUBIUS ROBA UN CAZA DE LA BASE MILITAR |
| rubius_bebe_alien | 38 / 74 s | 13,2 | 1,9 | ? | [RO5qu7MMGQM](https://youtube.com/shorts/RO5qu7MMGQM) · 0 | RESCATA A UN BEBÉ ALIEN… Y VIENE SU MADRE |
| rubius_excavadora | 34 s | — | — | ? | [h-vy6ilXhCI](https://youtube.com/shorts/h-vy6ilXhCI) · 56 | LA FÍSICA DE GTA 6 ES DEMASIADO REAL |
| rubius_influencer_puente | 43 / 71 s | 22,2 | 1,9 | fuera del Para Ti | [CXSKJ2EPohQ](https://youtube.com/shorts/CXSKJ2EPohQ) · 0 | UN INFLUENCER COLGANDO LE PIDE… UNA FOTO |
| rubius_psicopata_yate | 50 / 69 s | 44,5 | 2,2 | fuera del Para Ti | [5q8AGucqTnU](https://youtube.com/shorts/5q8AGucqTnU) · 0 | LE INSULTAN DESDE UN YATE Y SE VUELVE PSICÓPATA |
| rubius_tigre | 49 / 65 s | 12,0 | 1,4 | ? | [0mOi8bTnpXk](https://youtube.com/shorts/0mOi8bTnpXk) · 10 | ABRE LA FURGONETA DE UNOS DESCONOCIDOS… |
| rubius_uber | 55 s | — | — | 11 mil | [aNVSx8l-Rwg](https://youtube.com/shorts/aNVSx8l-Rwg) · 8 | PIDIÓ UN UBER EN GTA 6 Y PASÓ ESTO |

### DjMaRiiO

| Short | Dura | Remate | Subidas/10 s | TikTok | YouTube | Gancho |
|---|---:|---:|---:|---|---|---|
| dj_anuel | 58 s | 14,0 | — | ? | [AkImNObEJeA](https://youtube.com/shorts/AkImNObEJeA) · 1 | CUANDO SUENA ANUEL EN GTA 6 |
| dj_bad_bunny | 30 s | 8,0 | — | ? | [j0RMSGQs5Gs](https://youtube.com/shorts/j0RMSGQs5Gs) · 12 | SUENA BAD BUNNY EN GTA 6 |
| dj_club_sin_cola | 28 s | 20,0 | — | ? | [4VsyoOagrNA](https://youtube.com/shorts/4VsyoOagrNA) · 0 | SE SALTA LA COLA DEL CLUB DE GTA 6 |
| dj_escena_tapada | 52 s | 38,6 | — | ? | [30ivCC8PaB4](https://youtube.com/shorts/30ivCC8PaB4) · 0 | TUVO QUE TAPAR ESTA ESCENA DE GTA 6 |
| dj_mandy_fregadero | 50 s | 35,9 | — | fuera del Para Ti | [8s1d_J6sMYs](https://youtube.com/shorts/8s1d_J6sMYs) · 0 | ESTA PELÍCULA YA LA HE VISTO |
| dj_mandy_fregadero_p2 | 46 s | 43,7 | — | ? | [-f2SI17n82Y](https://youtube.com/shorts/-f2SI17n82Y) · 0 | MANDY LE MONTA UNA ESCENA |
| dj_pepas | 56 s | 16,0 | — | ? | [C8XLmA0Fp7E](https://youtube.com/shorts/C8XLmA0Fp7E) · 0 | CUANDO SUENA PEPAS JUGANDO A GTA 6 |

### IlloJuan

| Short | Dura | Remate | Subidas/10 s | TikTok | YouTube | Gancho |
|---|---:|---:|---:|---|---|---|
| il_billar_radio | 59 s | 17,8 | 2,2 | ? | [fLbPhmYrZaM](https://youtube.com/shorts/fLbPhmYrZaM) · 19 | FÍJATE EN LA CANCIÓN |
| il_borra_gta6 | 52 s | 29,0 | 1,0 | ? | [T3RbCPdXL2M](https://youtube.com/shorts/T3RbCPdXL2M) · 0 | BORRA GTA 6 NADA MÁS EMPEZAR |
| il_cadaver_maletero | 40 / 75 s | 9,9 | 1,3 | 12 mil | [Qpy0HaHURTk](https://youtube.com/shorts/Qpy0HaHURTk) · 2 | VENDIÓ EL COCHE CON EL «CADÁVER» DENTRO |
| il_carrera_hospital | 42 / 72 s | 18,4 | 1,2 | 8,3 mil | [fSSYUYoqYYg](https://youtube.com/shorts/fSSYUYoqYYg) · 5 | LE RETAN A UNA CARRERA… Y LE SALE CARÍSIMA |
| il_excavadora_poquito | 38 / 68 s | 6,2 | 0,5 | 14 mil | [mlt9qHIe5r4](https://youtube.com/shorts/mlt9qHIe5r4) · 1 | LE PIDEN DESTROZAR LA CASA «UN POQUITO» |
| il_helicoptero_camioneta | 21 s | 4,0 | 0,5 | ? | [B7zwu_hkUiE](https://youtube.com/shorts/B7zwu_hkUiE) · 0 | ATERRIZA EN LA CARRETERA… Y UNA CAMIONETA NO FRENA |
| il_inventor_rodilla | 47 / 69 s | 26,3 | 1,1 | fuera del Para Ti | [RtO7hWIrhXU](https://youtube.com/shorts/RtO7hWIrhXU) · 3 | TIENE QUE DISPARARLE EN LOS HUEVOS |
| il_leviatan | 32 / 64 s | 1,0 | 1,2 | ? | [H9C885JC2LM](https://youtube.com/shorts/H9C885JC2LM) · 0 | BUCEA EN EL MAR DE GTA 6… Y ENCUENTRA UN LEVIATÁN |
| il_portal_vicecity | 45 / 77 s | 31,4 | 0,4 | ? | [-m-FzJ_Vt7o](https://youtube.com/shorts/-m-FzJ_Vt7o) · 0 | ABRE UN PORTAL EN GTA 6… Y VIAJA AL VICE CITY DE PS2 |
| il_ritual_lucia | 54 / 69 s | 2,6 | 1,5 | ? | [z_y2sy7CBKo](https://youtube.com/shorts/z_y2sy7CBKo) · 0 | HACE UN RITUAL SATÁNICO… Y LUCÍA PIDE SOCORRO |

### Vegetta

| Short | Dura | Remate | Subidas/10 s | TikTok | YouTube | Gancho |
|---|---:|---:|---:|---|---|---|
| vegetta_cangrejo_gigante | 33 s | 2,2 | 1,8 | ? | [qdd8bS5vPFo](https://youtube.com/shorts/qdd8bS5vPFo) · 1 | UN CANGREJO GIGANTE LE ATACA EN GTA 6 |

### DaniRep

| Short | Dura | Remate | Subidas/10 s | TikTok | YouTube | Gancho |
|---|---:|---:|---:|---|---|---|
| dani_borracho_lambo | 23 s | 5,6 | 1,8 | ? | [_7CjJxq6WAI](https://youtube.com/shorts/_7CjJxq6WAI) · 0 | HAY UN BORRACHO EN SU COCHE… Y ÉL NO SE ENTERA |
| dani_gracias_nos_vemos | 32 s | 27,9 | 1,9 | ? | [ZiX6wZtXFjU](https://youtube.com/shorts/ZiX6wZtXFjU) (sale 15 dic) | ROBA EN UN CENTRO COMERCIAL… Y LE DAN LAS GRACIAS |
| dani_infernus_p1 | 44 / 62 s | 33,2 | 2,1 | ? | [-bs0JMGEJNo](https://youtube.com/shorts/-bs0JMGEJNo) · 0 | ROBA UN COCHE DE COMISARÍA… Y SALTA DESDE EL TEJADO |
| dani_infernus_p2 | 50 / 67 s | 26,0 | 0,2 | ? | [_6dD9GGaRCo](https://youtube.com/shorts/_6dD9GGaRCo) · 0 | INTENTA UN SALTO PERFECTO… Y EL SUPERCOCHE VUELCA |
| dani_infernus_p3 | 56 / 65 s | 42,3 | 0,0 | ? | [NyPYgl5J2cI](https://youtube.com/shorts/NyPYgl5J2cI) · 0 | EL SUPERCOCHE ESTÁ VOLCADO… Y LO ENDEREZA A LO BESTIA |
| dani_jason_aeropuerto | 48 / 68 s | 8,0 | 1,5 | ? | [nhiiSUjmyHQ](https://youtube.com/shorts/nhiiSUjmyHQ) · 0 | JASON CARGA MALETAS… Y SU JEFE LE HUMILLA |
| dani_joyeria_policia | 37 / 62 s | 22,5 | 0,6 | ? | [IE0BtWMNTxA](https://youtube.com/shorts/IE0BtWMNTxA) (sale 15 dic) | ATRACA UNA JOYERÍA… CON LA POLICÍA AL LADO |
| dani_no_explota | 60 / 74 s | 15,5 | 2,4 | ? | [hzYJy_Vn2aI](https://youtube.com/shorts/hzYJy_Vn2aI) (sale 16 dic) | «NO CREO QUE EXPLOTE»… Y SALE VOLANDO |

### Varios (3 streamers)

| Short | Dura | Remate | Subidas/10 s | TikTok | YouTube | Gancho |
|---|---:|---:|---:|---|---|---|
| vs_ritual_lucia | 29 / 62 s | 14,1 | — | ? | [vyoW1HFH6Jg](https://youtube.com/shorts/vyoW1HFH6Jg) (sale 16 dic) | 3 STREAMERS, EL MISMO SUSTO… ¿QUIÉN AGUANTA MEJOR? |

## Rehacer un short

Se guarda todo lo que no es vídeo: `receta.sh` (cortes exactos y por qué se eligió), `shorts/<nombre>.ass` (subtítulos corregidos), `subs.es.vtt`, `momentos.md` y `cache.json`.

1. Bajar el tramo, por ejemplo: `yt-dlp -f "bv*[height<=1080][fps>50]+ba/bv*[height<=1080]+ba" --merge-output-format mp4 --download-sections "*INICIO-FIN" -o "creadores/<autor>/fuentes/<id>/sec_INICIO_FIN.mp4" <URL>`
2. Comprobar que la duración es la misma que aquí (FIN − INICIO, salvo donde se indica) y que el audio dura lo mismo que el vídeo. Si empieza antes, sumar esa diferencia a `--start` y `--end`.
3. `bash <receta> <nombre>` (o `<nombre>_larga`).

| Autor | Vídeo | Tramos | Receta |
|---|---|---|---|
| danirep | [8U-aPYvcvEI](https://www.youtube.com/watch?v=8U-aPYvcvEI) | `sec_00360_00415.mp4`, `sec_00865_01160.mp4`, `sec_01770_01910.mp4`, `sec_02095_02165.mp4` | `creadores/danirep/fuentes/8U-aPYvcvEI/receta.sh` |
| danirep | [LKvtVN-WMxs](https://www.youtube.com/watch?v=LKvtVN-WMxs) | `sec_01495_01825.mp4` | `creadores/danirep/fuentes/LKvtVN-WMxs/receta.sh` |
| danirep | [PccLOivo3eo](https://www.youtube.com/watch?v=PccLOivo3eo) | `sec_00200_00260.mp4`, `sec_02175_02335.mp4` | `creadores/danirep/fuentes/PccLOivo3eo/receta.sh` |
| elrubius | [8SWiS7zfB24](https://www.youtube.com/watch?v=8SWiS7zfB24) | `sec_00178_00274.mp4`, `sec_00528_00606.mp4`, `sec_01812_01886.mp4` | `creadores/elrubius/fuentes/8SWiS7zfB24/receta.sh` |
| elrubius | [vQjNyUr0jiI](https://www.youtube.com/watch?v=vQjNyUr0jiI) | `sec_02024_02124.mp4` | `creadores/elrubius/fuentes/vQjNyUr0jiI/receta.sh` |
| illojuan | [CVw3rkHNZ2M](https://www.youtube.com/watch?v=CVw3rkHNZ2M) | `sec_05432_05540.mp4`, `sec_17218_17322.mp4`, `sec_18660_18770.mp4`, `sec_18690_18778.mp4`, `sec_19820_19896.mp4`, `sec_19820_19976.mp4` | `creadores/illojuan/fuentes/CVw3rkHNZ2M/receta.sh` |
| illojuan | [Iv5554I-7eg](https://www.youtube.com/watch?v=Iv5554I-7eg) | `sec_00087_00172.webm` (empieza 7 s antes), `sec_12870_12985.webm` (empieza 10 s antes) | `creadores/illojuan/fuentes/Iv5554I-7eg/receta.sh` |
| illojuan | [zdx7kYockOA](https://www.youtube.com/watch?v=zdx7kYockOA) | `sec_00148_00212.mp4`, `sec_00830_00962.mp4`, `sec_01535_01690.mp4`, `sec_02545_02695.mp4`, `sec_02770_03048.mp4` | `creadores/illojuan/fuentes/zdx7kYockOA/receta.sh` |
| vegetta777 | [AhrFimKVjNc](https://www.youtube.com/watch?v=AhrFimKVjNc) | `sec_00390_00480.mp4` | `creadores/varios/fuentes/ritual_lucia/receta.sh` |
| vegetta777 | [Qs09Yv0f6-s](https://www.youtube.com/watch?v=Qs09Yv0f6-s) | `sec_00390_00434.mp4` | `creadores/vegetta777/fuentes/Qs09Yv0f6-s/receta.sh` |
| willyrex | [aGl_WD5KARA](https://www.youtube.com/watch?v=aGl_WD5KARA) | `sec_00915_00975.mp4` | `creadores/varios/fuentes/ritual_lucia/receta.sh` |

Los de DjMaRiiO y los 12 primeros de Rubius usaban tramos que se borraron antes: sus recetas están en `creadores/djmariio/fuentes/biUVW6Q0f2g/` y `creadores/elrubius/fuentes/NrNdw_Y6_bI/`. El audio de `LKvtVN-WMxs` venía cortado en la descarga y se repuso con el de la previa a 360p.
