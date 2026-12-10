# Bandeja de enlaces

Pega aquí los vídeos de los que quieres sacar shorts, cada uno en una línea `- [ ] URL` debajo de su autor. Valen enlaces de YouTube (lo mejor: traen comentarios con minuto y "lo más visto"), de Twitch y de Kick.

- `- [ ]` pendiente.
- `- [x]` analizado: los momentos virales están en `creadores/<autor>/fuentes/<id>/momentos.md`. A partir de ahí se montan los shorts.

El autor se reconoce por el canal del vídeo (`streamers.json` → `canales`). Si no lo reconoce, usa el título de la sección en la que está el enlace. Un autor nuevo: añade una sección y dímelo para darlo de alta y calibrar su facecam.

Para procesarlos: `python scripts/scout.py --pendientes`, o pídemelo en una sesión ("procesa los enlaces").

## Rubius
- [x] https://www.youtube.com/watch?v=NrNdw_Y6_bI → `creadores/elrubius/fuentes/NrNdw_Y6_bI/momentos.md`

## Westcol

## DaniRep

## DjMaRiiO
- [x] https://www.youtube.com/watch?v=biUVW6Q0f2g → `creadores/djmariio/fuentes/biUVW6Q0f2g/momentos.md` (momentos elegidos por el usuario: 3:41:35, 4:11:00, 4:43:50, 7:20:19, 9:46:40, 9:51:40)

## Speed

## IlloJuan
- [x] https://www.youtube.com/watch?v=Iv5554I-7eg → `creadores/illojuan/fuentes/Iv5554I-7eg/momentos.md` (+18: cookies de Opera GX; shorts: il_borra_gta6, il_billar_radio)
- [x] https://www.youtube.com/watch?v=CVw3rkHNZ2M → `creadores/illojuan/fuentes/CVw3rkHNZ2M/momentos.md` (GTA VI #9, 6 h; bloqueo "no eres un bot": cookies de Opera GX; revisado entero: transcripción, 357 comentarios y 16 previas; shorts: il_cadaver_maletero, il_inventor_rodilla, il_carrera_hospital, il_excavadora_poquito)
