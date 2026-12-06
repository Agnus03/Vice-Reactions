# Vice Reactions: identidad del canal

**Nombre:** Vice Reactions
**@ propuesto:** `@vice_reactions`. `@vicereactions` ya lo usa otro canal de YouTube ("NextLevel Reactions"). Alternativa: `@vicereactionsgta`. Comprueba que el @ está libre en TikTok, Instagram y Facebook al crear cada cuenta y usa el mismo en las cuatro.
**Slogan:** Las reacciones más épicas de GTA 6, sin relleno.

## Qué subir en cada red

| Red | Archivo | Dónde va |
|---|---|---|
| YouTube | `youtube/perfil_800x800.png` | Foto de perfil |
| YouTube | `youtube/banner_2560x1440.jpg` | Banner. El logo y el texto caen en la zona segura (1546x423 del centro), así que se ve bien en móvil, PC y TV |
| YouTube | `youtube/marca_agua_150x150.png` | Personalización → Marca de agua del vídeo (botón de suscribirse) |
| TikTok | `tiktok/perfil_1080x1080.png` | Foto de perfil |
| Instagram | `instagram/perfil_1080x1080.png` | Foto de perfil |
| Instagram | `instagram/destacadas/*.png` | Portadas de historias destacadas: NPC, GLITCHES, RADIO, MISIONES, TOP |
| Facebook | `facebook/perfil_1080x1080.png` | Foto de perfil de la página |
| Facebook | `facebook/portada_1640x624.jpg` | Foto de portada. El logo va centrado, así que el móvil no lo recorta |
| Todas | `logo_vice_reactions.png` | Logo con fondo transparente, para miniaturas, vídeos o marca de agua |

## Bios (listas para copiar)

**YouTube** (descripción del canal):
```
🌴 Vice Reactions: las reacciones más épicas de GTA 6, sin relleno.

Los mejores momentos de los streamers jugando GTA 6: NPCs que se vuelven locos, glitches imposibles, la radio de Vice City, misiones que salen fatal y primeras impresiones. Clips cortos, con subtítulos y a 60 fps.

🎥 Cada clip pertenece a su creador. Va con su @ y el enlace al vídeo o directo original. Si eres creador y quieres que retiremos un clip, escríbenos.
📩 Contacto: (tu correo)

#GTA6 #GTAVI #ViceCity
```

**TikTok** (máx. 80 caracteres):
```
🌴 Las reacciones más épicas de GTA 6, sin relleno 🎮
```

**Instagram** (máx. 150 caracteres):
```
🌴 Las reacciones más épicas de GTA 6
🎮 NPCs, glitches, radio y misiones
🎥 Clips de streamers, siempre con crédito
```

**Facebook** (presentación de la página, máx. 101 caracteres; categoría: Creador de contenido digital):
```
🌴 Las reacciones más épicas de GTA 6, sin relleno. Clips de streamers con crédito 🎮
```

## Estilo
- **Colores:** sol `#FFF3A0 → #FFC24F → #FF7A59 → #FF3D7F`, rosa neón `#FF2A8A`, cian neón `#36E2F0`, noche `#07021A` / `#1B0836`.
- **Tipografías:** "Vice" en Brush Script MT y "REACTIONS" en Bahnschrift Bold Condensed (las dos vienen con Windows/Office).
- **Lo que no se usa:** logos, arte oficial ni capturas de Rockstar/GTA, ni caras de streamers. Todo es ilustración vectorial propia.

## Editar o regenerar
- Los originales vectoriales están en `_fuente/svg/*.svg` y se abren en Illustrator, Inkscape o Photoshop.
- Para cambiar el slogan, los colores o la posición, edita `_fuente/generar.py` y ejecuta, desde la carpeta Videos:
  `python FotosPerfil/_fuente/generar.py` (todo) o `python FotosPerfil/_fuente/generar.py banner_youtube` (una pieza).
- Renderiza con Microsoft Edge y escala con ffmpeg. Sale idéntico en cada ejecución.
