# Calculadora VIS Perú v3.0.4

**Corte de consulta normativa · 6 de diciembre de 2026**  
Copyright Dr. Magdiel Torres Vanegas – 2026

1. Descomprime el ZIP. Abre `Calculadora_VIS_Peru_v3_0_4.html` en un navegador. Para la edición ligera, conserva el PDF de la presentación en la misma carpeta.
2. Carga **Ejemplo A** o **Ejemplo B** y modifica **Área útil privativa**. La cabecera muestra la nueva cifra antes de que salgas del campo. Abre **Ver diagnóstico** para ver las métricas y el cotejo.
3. Para una ficha propia, usa **Limpiar** o **Cargar ficha JSON**. Mientras falten condiciones críticas, la cabecera indica cuántas están pendientes y **Diagnóstico** enumera cuáles. Puedes seguir editando y consultar las métricas y los puntajes por dimensión.
4. En **Condiciones críticas**, registra el estado, el tipo de evidencia y los localizadores. Con las condiciones verificadas y datos suficientes, aparece la **Simulación en vivo**. Para emitir el resultado del expediente, completa el rol, la fecha, el alcance y la confirmación. La fecha de cotejo debe ser igual o posterior a la del documento más reciente y hasta hoy. CSV e impresión conservan el estado del índice emitido.
5. Si cambia el contexto de comparación, revisa el motivo en **Diagnóstico**. Para comparar fichas de expediente importadas, coteja la base y el escenario por separado.

El índice puede conservar la cifra si el campo editado corresponde a una regla normativa, si un componente ya llegó a su límite o si el cambio es menor que el decimal visible. El indicador de actualización confirma que se procesó la entrada.

| Archivo o carpeta | Contenido |
|---|---|
| `Instructivo_Calculadora_VIS_Peru_v3_0_4.pdf` | Lectura del cálculo en vivo y del resultado para expediente |
| `fichas/Ejemplos_AB_v3_0_4.json` | Escenario B con A como base |
| `PLAN_DE_SOLUCIONES_VIS_v3_0_4.md` | Diagnóstico, correcciones, pruebas y alcance |
| `verificacion/` | Arnés, resultados de la suite y de la auditoría en ambos HTML, y evidencias CSV basadas en A |
| `MANIFIESTO_SHA256.json` | Tamaño y huella de cada archivo |

Incluye únicamente A y B como ejemplos. Se admiten fichas externas v2 y v3. Las dos ediciones operan localmente y los enlaces de referencia se abren por separado.

## Reproducir las pruebas

El arnés genera los PDF de diagnóstico en la carpeta de evidencias indicada.

Desde la carpeta descomprimida, con Python 3.11 o superior y Poppler (`pdftotext`):

```sh
python -m pip install playwright==1.62.0
python -m playwright install chromium
python verificacion/verificar.py --out evidencias_rehechas
```

Para usar otro navegador Chromium, agrega `--browser /ruta/al/ejecutable`. El proceso devuelve código 1 si falla una comprobación.
