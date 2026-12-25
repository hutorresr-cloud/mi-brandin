# Acultzingo en 3D

Abra `index.html` con el navegador; funciona sin conexión.

- `sitios.js`: sitios emblemáticos, editable a mano. Los pendientes de ubicar están al final.
- `datos-mapa.js`: generado por `procesar.py`; no se edita.
- `fuentes-datos/censo2020_iter_acultzingo.csv`: Censo 2020 por localidad (INEGI).

## Fuentes
- Población: INEGI, Censo 2020, ITER. https://www.inegi.org.mx/programas/ccpv/2020/
- Relieve: Terrain Tiles (AWS Open Data), nivel 13.
- Caminos, límite, ríos y lugares: © colaboradores de OpenStreetMap; Overture Maps, versión 2026-12-16.0.
- Visor: three.js 0.128.0 (licencia MIT, en `lib/`).

## Comprobaciones
- 38 localidades ubicadas suman 23,083 habitantes; con las 17 personas de localidades reservadas se llega al total oficial de 23,100.
- Las 38 localidades caen dentro del límite usado.
- Relieve contra altitud del INEGI en cada localidad: diferencia máxima de 24 m.
- Superficie del polígono: 168.8 km²; dato oficial: 167.9 km².

El límite es una referencia visual, sin valor legal. Las distancias se calcularon sobre cartografía abierta y no consideran el estado de los caminos.
