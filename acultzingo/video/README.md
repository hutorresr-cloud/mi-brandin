# Video: Acultzingo, 28 de abril de 1862

Motor que dibuja el video cuadro por cuadro sobre el relieve real. Dos formatos: horizontal (1920×1080, 2:41) y vertical (1080×1920, 0:49), a 25 cuadros por segundo.

| Archivo | Función |
|---|---|
| `dem.py`, `tex.py` | Descargan el relieve (Terrain Tiles) y hornean color, normales y sombras |
| `motor.js`, `v.html` | Escenas, cámara, rótulos, subtítulos y créditos |
| `palabras.json` | Tiempos de cada palabra de la narración |
| `render.js`, `mezcla.py`, `une.sh` | Cuadros, mezcla de audio y ensamble |

Para producirlo: copie esta carpeta a un directorio de trabajo con `t9/`, `t13/` y `au/`; agregue `three.min.js` (de `../mapa3d/lib/`) y las tipografías (de `../fichas/letra/`); ejecute `tex.py`, sirva la carpeta en el puerto 8123 y lance `render.js`.

Los audios y los videos terminados no están aquí: la narración usa la voz de una persona y este repositorio es público.

Las posiciones, los trazos y la medalla son ilustrativos. Falta cotejar la narración con el texto íntegro del parte de Zaragoza y del decreto de condecoraciones.
