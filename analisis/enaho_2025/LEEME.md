# Reproducción de la ENAHO 2025

Instalar Python 3.12 y las versiones de NumPy y pandas declaradas en el archivo de dependencias del repositorio. Descargar los ZIP oficiales de la encuesta anual 1031 y guardar los archivos sin modificar su nombre.

| Módulo | Descarga STATA | Uso |
| --- | --- | --- |
| 100 | [1031-Modulo01.zip](https://proyectos.inei.gob.pe/iinei/srienaho/descarga/STATA/1031-Modulo01.zip) | Tenencia, entrevista y diseño del hogar |
| 200 | [1031-Modulo02.zip](https://proyectos.inei.gob.pe/iinei/srienaho/descarga/STATA/1031-Modulo02.zip) | Edad, parentesco, residencia y ponderador personal |
| 300 | [1031-Modulo03.zip](https://proyectos.inei.gob.pe/iinei/srienaho/descarga/STATA/1031-Modulo03.zip) | Nivel educativo culminado |

Desde la raíz del repositorio, con los ZIP en una carpeta local:

```bash
python -m pip install -r requirements.txt
python analisis/enaho_2025/reproducir.py --insumos ruta/a/zip --salida datos/enaho_2025_reproducido.json
cmp datos/enaho_2025.json datos/enaho_2025_reproducido.json
```

La ejecución normal verifica las huellas del ZIP y del miembro Stata esperado de cada módulo contra `fuentes_1031.json`. Si el proveedor cambió el contenedor, ejecutar en modo explícito y entregar la bitácora junto al JSON:

```bash
python analisis/enaho_2025/reproducir.py --insumos ruta/a/zip --salida datos/enaho_2025_reproducido.json --aceptar-reempaquetado --proveniencia bitacora_fuentes.json
cmp datos/enaho_2025.json datos/enaho_2025_reproducido.json
```

El modo explícito exige la misma huella del archivo Stata. Si cambia, se requiere una nueva revisión de insumos. La bitácora registra ruta de origen, miembro, huellas y fecha efectiva de revalidación. La fecha original de descarga queda sin consignar cuando no se cuenta con evidencia. El script enlaza hogares por conglomerado, vivienda y hogar, y educación por esas llaves y código de persona. Los hogares seleccionados tienen entrevista completa o incompleta, P105A válida y peso positivo. El análisis personal exige residencia habitual, edad válida y FACPOB07 positivo. Se usan FACTOR07 para hogares y FACPOB07 para personas. La clasificación de propiedad preserva P105A códigos 2, 3 y 4 por separado, además de su suma. Los valores estimados corresponden a la vivienda ocupada y se mantienen separados de titularidad individual o primera compra.

Los intervalos corresponden a linealización de Taylor por conglomerado y estrato operativo, con departamentos y estratos geográficos. Lambayeque 14-6 se agrupa con 14-7 en el análisis principal. La alternativa mantiene 14-6 e imputa contribución cero a la varianza de la UPM aislada. La estandarización por edad y ámbito usa la distribución ponderada conjunta de 3.264 hogares con educación conocida. La varianza del contraste incorpora el estándar estimado y la covarianza entre tasas. Para las subcategorías de tenencia con menos de 30 casos en un lado del contraste, se mantienen la estimación y el conteo con intervalo omitido en el JSON. El paquete contiene solo salidas agregadas.

[Diccionario y ficha técnica del INEI](https://www.datosabiertos.gob.pe/dataset/encuesta-nacional-de-hogares-enaho-2025-instituto-nacional-de-estad%C3%ADstica-e-inform%C3%A1tica-%E2%80%93)
