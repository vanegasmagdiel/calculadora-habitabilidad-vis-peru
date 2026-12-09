# Resultados de simulación

Las seis filas corresponden a A, B y cuatro sustituciones de una entrada de A por el valor de B. La variación `deltaIndice` se calcula siempre respecto de A. Los resultados son hipotéticos y no corresponden a expedientes ni a hogares de la ENAHO.

| Campo principal | Unidad y significado |
|---|---|
| `indice`, `deltaIndice`, `dimensiones.puntaje` | Puntos del índice piloto y su variación frente a A. Las dimensiones están en escala de 0 a 100. |
| `cobertura` | Porcentaje de cobertura ponderada del catálogo aplicable. |
| `rangoPesos` | Mínimo y máximo que reporta la calculadora al variar los pesos de dimensión ±20 %. No es un intervalo de confianza. |
| `areaUtilPersona` | m² de área útil privativa por integrante del hogar. |
| `ocupantesDormitorio` | Personas por dormitorio utilizable. |
| `horasAgua` | Horas diarias de disponibilidad. |
| `parquePorUsuario` | m² de parque operativo por usuario del ámbito. |
| `coberturaEscolar` | Plazas adicionales disponibles por cada 100 plazas de demanda no cubierta. |
| `cargaVivienda` | Cuota, servicios y mantenimiento como porcentaje del ingreso neto mensual. |
| `cargaConMovilidad` | Carga de vivienda más gasto de movilidad como porcentaje del ingreso neto mensual. |
| `costos`, `entrada`, `metricas` | Costos en soles mensuales, campo ajustado y catálogo de 22 métricas con valor y puntaje. Se incluyen en el JSON. |
| `motor.sha256`, `ficha.sha256Entradas` | Huellas del motor con sus fuentes y del contenido canónico de la ficha original. Se incluyen en el JSON. |

Los datos del CSV mantienen punto decimal para facilitar el procesamiento. Los resultados del artículo están redondeados para lectura.

## Sensibilidad emparejada

Cada fila de `sensibilidad_emparejada.csv` aplica el mismo vector de pesos a A y B. `id` identifica la combinación del 1 al 64. Las dimensiones siguen el orden espacio y privacidad, confort y salubridad, servicios y operación, entorno y equipamientos, dignidad y asequibilidad, comunidad y continuidad. Los campos `multiplicador_*` valen 0,8 o 1,2. Las 64 filas producen 63 vectores normalizados distintos. Las filas 1 y 64 reproducen el vector base. `peso_normalizado_pct_*` conserva los pesos normalizados como porcentajes que suman 100 antes del redondeo. `indice_a` e `indice_b` expresan puntos del índice. `delta_b_menos_a` expresa la diferencia B−A para esa combinación. Son rangos determinísticos. Las columnas numéricas usan punto decimal.
