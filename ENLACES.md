# Bandeja de enlaces

Pega aquí los vídeos de los que quieres sacar shorts, cada uno en una línea `- [ ] URL` debajo de su autor. Valen enlaces de YouTube (lo mejor: traen comentarios con minuto y "lo más visto"), de Twitch y de Kick.

- `- [ ]` pendiente.
- `- [x]` analizado: los momentos virales están en `creadores/<autor>/fuentes/<id>/momentos.md`. A partir de ahí se montan los shorts.

El autor se reconoce por el canal del vídeo (`streamers.json` → `canales`). Si no lo reconoce, usa el título de la sección en la que está el enlace. Un autor nuevo: añade una sección y dímelo para darlo de alta y calibrar su facecam.

Para procesarlos: `python scripts/scout.py --pendientes`, o pídemelo en una sesión ("procesa los enlaces").

## Rubius
- [x] https://www.youtube.com/watch?v=NrNdw_Y6_bI → `creadores/elrubius/fuentes/NrNdw_Y6_bI/momentos.md`
- [x] https://www.youtube.com/watch?v=8SWiS7zfB24 → `creadores/elrubius/fuentes/8SWiS7zfB24/momentos.md` (Rango PSICÓPATA; shorts: rubius_tigre, rubius_psicopata_yate, rubius_influencer_puente; reserva: Mandy, gimnasio de Lucía, Dolores)
- [x] https://www.youtube.com/watch?v=vQjNyUr0jiI → `creadores/elrubius/fuentes/vQjNyUr0jiI/momentos.md` (Secretos más turbios; short: rubius_bebe_alien; reserva: sombrero de Arthur, coche otaku, «me han preñado»)

## Westcol

## DaniRep
- [x] https://www.youtube.com/watch?v=8U-aPYvcvEI → `creadores/danirep/fuentes/8U-aPYvcvEI/momentos.md` (primer atraco millonario, 44 min, 1 M de vistas; shorts: dani_borracho_lambo, dani_no_explota, dani_joyeria_policia, dani_gracias_nos_vemos)
- [x] https://www.youtube.com/watch?v=LKvtVN-WMxs → `creadores/danirep/fuentes/LKvtVN-WMxs/momentos.md` (supercoche policial, 31 min; cookies de Opera GX; serie de 3: dani_infernus_p1/p2/p3)
- [x] https://www.youtube.com/watch?v=PccLOivo3eo → `creadores/danirep/fuentes/PccLOivo3eo/momentos.md` (Modo Historia #24, 47 min; cookies de Opera GX; short: dani_jason_aeropuerto; descartados el «grand theft auto» sin reacción y el gimnasio)

## DjMaRiiO
- [x] https://www.youtube.com/watch?v=biUVW6Q0f2g → `creadores/djmariio/fuentes/biUVW6Q0f2g/momentos.md` (momentos elegidos por el usuario: 3:41:35, 4:11:00, 4:43:50, 7:20:19, 9:46:40, 9:51:40)

## Speed

## IlloJuan
- [x] https://www.youtube.com/watch?v=O5ZOlFbiPOs → `creadores/illojuan/fuentes/O5ZOlFbiPOs/momentos.md` (GTA VI #11, 7 h 42; es el mismo directo que el «Día 11» de Paconi, ya cortado; cookies de Opera GX; serie de 2: il_easter_maldito_p1/p2; reserva: «9 de 12 / Bostero, moriste en Madrid»)
- [x] https://www.youtube.com/watch?v=Iv5554I-7eg → `creadores/illojuan/fuentes/Iv5554I-7eg/momentos.md` (+18: cookies de Opera GX; shorts: il_borra_gta6, il_billar_radio; 17 dic: il_radio_latina; repasado entero con el scout nuevo: lo demás es admirar el juego sin remate)
- [x] https://www.youtube.com/watch?v=CVw3rkHNZ2M → `creadores/illojuan/fuentes/CVw3rkHNZ2M/momentos.md` (GTA VI #9, 6 h; bloqueo "no eres un bot": cookies de Opera GX; revisado entero: transcripción, 357 comentarios y 16 previas; shorts: il_cadaver_maletero, il_inventor_rodilla, il_carrera_hospital, il_excavadora_poquito)
- [x] https://www.youtube.com/watch?v=zdx7kYockOA → `creadores/illojuan/fuentes/zdx7kYockOA/momentos.md` (recopilación "Día 11" de Paconi Ediciones, 53 min; cam `--facecam paconi`; shorts: il_helicoptero_camioneta, il_portal_vicecity, il_leviatan, il_ritual_lucia; descartado el Domestobot: remate flojo y referencia de nicho)

## Vegetta777
- [x] https://www.youtube.com/watch?v=Qs09Yv0f6-s → `creadores/vegetta777/fuentes/Qs09Yv0f6-s/momentos.md` (cangrejo gigante, subido el 9 dic; short: vegetta_cangrejo_gigante)

## AuronPlay
- [x] https://www.youtube.com/watch?v=RXUEw5A9JEI → `creadores/auronplay/fuentes/RXUEw5A9JEI/momentos.md` (GTA 6 #7, joyería a 60 fps, 1 h 16 min, 1,5 M de vistas; cookies de Opera GX; shorts: auron_qr_fbi, auron_huye_nado; reserva: el selfie de Lucía con el tren)
- [x] https://www.youtube.com/watch?v=7KgY2224hzY → `creadores/auronplay/fuentes/7KgY2224hzY/momentos.md` (GTA 6 #9, alien, 1 h 07 min, 1,2 M de vistas; cookies de Opera GX; short: auron_alien_abduccion; reserva: selfie con el alien)
- [x] https://www.youtube.com/watch?v=ms1bhNLXJk4 → `creadores/auronplay/fuentes/ms1bhNLXJk4/momentos.md` (GTA 6 #10 «Me han liado», 1 h 10 min; cookies de Opera GX; shorts: auron_puente, auron_jason_separemonos, auron_juego_serio; reserva: «¿Qué coño?? Ya me contarás xD»)
