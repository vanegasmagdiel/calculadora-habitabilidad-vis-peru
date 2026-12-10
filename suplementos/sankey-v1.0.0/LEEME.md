# Suplemento Sankey v1.0.0

Figuras 1 y B1 del manuscrito SCIÉNDO. El ancho de las bandas representa celdas caso–métrica. Las dos vistas reutilizan el mismo universo de 88 celdas. D = 0, P = 35, SD = 53.

El CSV corresponde a `datos/evidencia_documental.csv` de la Calculadora VIS v3.0.4 (https://doi.org/10.5281/zenodo.25024390). El generador de este suplemento es un archivo editorial versionado del presente paquete. Protocolo prospectivo https://doi.org/10.17605/OSF.IO/CF4HE.

1. Desde esta carpeta, verificar los archivos con `sha256sum -c SHA256SUMS.txt`.
2. Usar Python 3.12, instalar `python -m pip install -r requirements.txt` y ejecutar `python generar_sankey.py`.
3. Consultar las salidas en `figuras/`. Las huellas corresponden a los archivos entregados. Los metadatos del PDF pueden variar entre ejecuciones.

El PNG se exporta a 300 ppp y el PDF es vectorial.
