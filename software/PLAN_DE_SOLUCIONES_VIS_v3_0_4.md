# Cierre de auditoría de la Calculadora VIS Perú

**Motor 3.0.4 · revisión del 6 de diciembre de 2026**  
Copyright Dr. Magdiel Torres Vanegas – 2026

## Fisura Z1 · Prioridad P2

Se reprodujeron los 49 veredictos de la auditoría sobre la v3.0.3. En Z06, una ficha con todas las métricas del índice y las seis condiciones críticas sin verificar mostraba **67,0 / 100** en la cabecera y en Diagnóstico. La cabecera anunciaba solo el cotejo pendiente. El índice emitido seguía vacío.

La v3.0.4 aplica el bloqueo en el motor de cálculo. Una condición crítica pendiente o fallida suspende la simulación, el índice, el intervalo global y las metas locales. La cabecera muestra el motivo y su número de condiciones. Diagnóstico identifica las condiciones afectadas antes de indicar el cotejo, y conserva la actualización de métricas y puntajes por dimensión.

| Estado de la ficha de expediente | Salida en pantalla | CSV e impresión |
| --- | --- | --- |
| Una o más condiciones críticas pendientes | Aviso y lista de condiciones. Se mantienen las métricas y los puntajes por dimensión. | Índice pendiente |
| Condición crítica fallida | Aviso y lista para resolver la falla. | Índice pendiente |
| Condiciones críticas verificadas y datos suficientes, con cotejo pendiente | Simulación en vivo o intervalo provisional. | Índice pendiente |
| Condiciones críticas verificadas, datos suficientes y cotejo vigente | Índice de la fase o intervalo por métricas faltantes, según cobertura. | Resultado de la fase |

## Comprobaciones

La suite de la versión completó **54 de 54 pruebas**. El arnés adjunto, ejecutado sobre cada HTML, obtuvo **46 conformes, 3 observaciones y 0 fisuras** de 49 comprobaciones. Se adaptaron la ruta del ejecutable de Chrome y la versión esperada en la impresión R11. Z06 fue el único veredicto que cambió respecto a la v3.0.3. Los resultados están en `verificacion/`.

| Prueba | Alcance |
| --- | --- |
| **Z06, T49** | Bloqueo con las seis condiciones pendientes. El área útil por persona sigue respondiendo a la edición. Se prueban la edición integrada y la ligera, esta última en un ancho de 320 px. |
| **T50** | Un localizador inválido y una condición fallida bloquean el resultado. Al corregir la evidencia vuelve la simulación y, tras confirmar el cotejo, el índice. |
| **T51** | Se respeta el tipo de evidencia aplicable en Anteproyecto, Entrega y Posocupación, así como la condición fuera de alcance documentada. |
| **Z04, Z05, T46, T47, T52** | La simulación de una ficha importada con condiciones verificadas sigue disponible. Se comprueba la separación entre simulación y resultado emitido, y el bloqueo de los intervalos y metas locales con condiciones pendientes. |
| **Z01–Z03, T44** | Se mantiene el cierre de Y01. La fecha de cotejo es igual o posterior al último localizador y hasta hoy. |
| **Z07–Z09, T40, T43, T45, T48** | A y B conservan su recálculo y sus valores iniciales de 67,0 y 97,0. La diferencia de +30,0 puntos requiere resultados de índice comparables. Se verifica la ficha A–B entregada. |

Se actualizaron ambas ediciones de HTML, el instructivo y la presentación integrada y externa. La página 19 de la presentación recoge el mismo criterio que el motor.

## Observaciones de la auditoría

| ID | Comportamiento verificado |
| --- | --- |
| Y03 | La confirmación anticipada se anula y se vuelve a pedir al completar la declaración. |
| Y04 | El folio numérico 0 se admite como referencia de origen. |
| Y08/Z09 | Editar el escenario conserva el cotejo de la base. La variación de parque puede seguir visible como métrica física cuando comparte ámbito, periodo y población usuaria. |

El alcance de la versión es el piloto y su corte normativo de 2026. La actualización de parámetros de 2027 y la calibración empírica de pisos y bandas quedan fuera de esta corrección.
