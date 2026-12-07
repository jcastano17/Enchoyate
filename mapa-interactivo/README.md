# Mapa interactivo del Magdalena

Página con las 30 alcaldías del Magdalena (2024-2027) coloreadas por forma de aval o por partido. Incluye una ficha por municipio, la tabla completa y las secciones de Gobernación, Asamblea, Congreso 2026 y lectura para Tenerife.

- `index.html`: la página ya armada. Carga `municipios.json` desde la misma carpeta, así que necesita servirse por HTTP (por ejemplo, `python3 -m http.server` dentro de esta carpeta) y no abrirse como archivo suelto.
- `build.py`: vuelve a armar `index.html` con el CSV (`../datos/alcaldes-magdalena-2024-2027.csv`), `titulo.txt`, `secciones.html` y `template.html`, que quedan incrustados en la página. Úsalo cada vez que cambie cualquiera de ellos.
- `template.html`: diseño y lógica de la página.
- `secciones.html`: textos de Gobernación, Asamblea, Congreso, lectura para Tenerife y fuentes.
- `titulo.txt`: título y entradilla, separados por una línea con `---`.
- `municipios.json`: límites municipales simplificados del DANE (Marco Geoestadístico Nacional, vía geoBoundaries, licencia CC BY 4.0).

Para reconstruir la página, desde la raíz del repositorio:

```bash
python3 mapa-interactivo/build.py
```

La clasificación de las nueve alcaldías que no ganaron con el aval de un solo partido está en `build.py` (diccionario `OVERRIDES`). Se revisó a mano contra la columna `partidos_coalicion` del CSV. En las coaliciones solo cuentan los partidos confirmados por alguna fuente distinta de Wikipedia. Ariguaní y El Banco quedan «por confirmar» porque las fuentes se contradicen.
