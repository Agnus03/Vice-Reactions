# Vice Reactions: máquina de shorts de GTA 6

Este proyecto convierte vídeos largos de streamers jugando GTA 6 (Rubius, Westcol, DaniRep, DjMaRiiO, Speed…) en shorts verticales listos para publicar.

Cada short lleva:
- la facecam arriba y el gameplay abajo;
- 60 fps y audio normalizado a −14 LUFS;
- subtítulos karaoke;
- un texto gancho al principio;
- el crédito del streamer.

Después los publica en **YouTube Shorts, TikTok, Instagram Reels y Facebook Reels**, pero solo los que tú hayas aprobado.

## Cómo funciona
1. **Enlaces:** pegas los vídeos en `ENLACES.md`, debajo de su autor.
2. **Momentos virales:** `scripts/scout.py` analiza cada vídeo sin descargarlo. Usa los comentarios con minuto y sus likes, el heatmap de "lo más visto", las risas, las reacciones y las repeticiones. Con eso propone los mejores arcos en `creadores/<autor>/fuentes/<id>/momentos.md`.
3. **Montaje:** `scripts/gta_shorts.py render` hace el short: cortes en salto, partes 1/2/3 para las historias largas, censura +18, variantes A/B y registro de aprendizaje. El resultado va a `creadores/<autor>/cola/` en estado `pending_review`.
4. **Revisión:** ves el short y lo apruebas con `scripts/publish.py approve <nombre>`.
5. **Publicación:** `scripts/publish.py run` lo sube a las 4 redes con sus APIs oficiales. La tarea programada (`scripts/programar.ps1`) publica 2 al día.
6. **Aprendizaje:** cada short queda registrado en `aprendizaje/shorts.jsonl`. Las reglas de enganche (`aprendizaje/patrones.md` y la skill `enganche`) se ajustan con lo que funciona.

## Estructura
```
creadores/<autor>/   fuentes/<id>/ · shorts/ · cola/ · publicados/   (contenido: no se sube a git)
scripts/             gta_shorts.py · scout.py · publish.py · auth.py · subs_add.py · programar.ps1
.claude/skills/      gta-shorts (montaje) · enganche (retención y ganchos)
aprendizaje/         patrones.md · referencias.md · shorts.jsonl
FotosPerfil/         identidad visual (generar.py) y bios de las redes
secrets/             claves y tokens (solo local: ver secrets/LEEME.md)
streamers.json       facecam y canales de cada streamer
```

## Requisitos
- Windows, Python 3.12, ffmpeg y yt-dlp (instalados con winget).
- Opcional: `faster-whisper` para transcribir y una GPU NVIDIA para NVENC.
- Para publicar: `requests`, `google-api-python-client` y `google-auth-oauthlib`.
- Cuentas de desarrollador de Google, Meta y TikTok: ver [secrets/LEEME.md](secrets/LEEME.md).

## Uso rápido
```powershell
python scripts/scout.py --pendientes              # analiza los enlaces nuevos
python scripts/publish.py review                  # lista las colas
python scripts/publish.py approve rubius_uber     # aprueba tras verlo
python scripts/publish.py run --dry-run           # simula la publicación
python scripts/auth.py estado                     # estado de las conexiones
```

## Derechos
Los clips son de sus creadores. Cada short incluye su @ y el enlace al vídeo original. Este repositorio solo contiene código y configuración: no incluye vídeos, audio ni claves.
