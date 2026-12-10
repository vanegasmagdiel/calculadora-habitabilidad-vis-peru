# Calculadora de habitabilidad VIS Perú

Edición de investigación 0.2.0-rc.3 con motor v3.0.4 y corte normativo del 6 de diciembre de 2026. La calculadora incorpora A y B como ejemplos. El visor presenta seis corridas obtenidas de esas dos fichas. El índice es un compuesto piloto.

## Reproducción y visor

```bash
node tools/metadatos.mjs --check
node tools/reproducir.mjs --check --pages
```

Abrir `dist/index.html`. El visor funciona desde disco o desde un servidor estático y enlaza la calculadora para editar entradas en tiempo real. El visor ofrece las figuras, las salidas de las seis corridas y el CSV de 64 corridas de sensibilidad emparejada y 63 vectores de pesos distintos.

Para regenerar figuras, instalar las dependencias con Python 3.12 y ejecutar `python tools/figuras.py`. Para regenerar las salidas agregadas de la ENAHO y comprobar sus huellas, seguir `analisis/enaho_2025/LEEME.md`. La matriz de casos y el cotejo de identificadores bibliográficos están en `datos/`. Las pruebas del motor y del visor usan Playwright y Chromium. Los scripts aceptan `--browser` con la ruta al navegador instalado.

## Versionado y publicación

La versión 3.0.4 se cita con el [DOI del software](https://doi.org/10.5281/zenodo.25024390). El [protocolo prospectivo registrado en OSF](https://doi.org/10.17605/OSF.IO/CF4HE) tiene su propio DOI.

La ficha maestra `Ficha_Publicacion.json` alimenta CFF, Zenodo y la proyección pública del sitio. El titular aprobó MIT para el código, CC BY 4.0 para los materiales propios y la difusión íntegra de la presentación y del instructivo. Incorporar los identificadores efectivos, regenerar con `node tools/metadatos.mjs` y `node tools/reproducir.mjs --pages` y verificar el conjunto en el commit que se va a archivar. El software documentado en el manuscrito usa el motor v3.0.4. El protocolo y el manuscrito tienen ciclos de versión propios.

Copyright Dr. Magdiel Torres Vanegas – 2026. Ver `DERECHOS_Y_PUBLICACION.md` para el inventario de revisión.
