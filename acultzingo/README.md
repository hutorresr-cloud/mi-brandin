# Acultzingo: base de información municipal

- `herramienta/index.html`: mapa conceptual interactivo; se abre en cualquier navegador.
- `mapa-conceptual.md`: esquema general de temas.
- `temas/`: una ficha por tema, con sus fuentes.
- `fuentes/`: registro de fuentes, pendientes, PDF e imágenes.
- `datos/acultzingo.json`: única base que se edita. Después se ejecuta `python3 construir.py`.

- `mapa3d/`: mapa tridimensional con comunidades, sitios y caminos (abra `index.html`).
- `diagnostico/`: carencias por comunidad (`carencias_por_comunidad.csv`) y programas que las calculan. `python3 diagnostico/generar.py` actualiza el mapa 3D.
- `fichas/`: una hoja imprimible por comunidad (`Acultzingo_fichas_por_comunidad.pdf`). `generar.js` la vuelve a crear a partir de los datos del mapa 3D.
