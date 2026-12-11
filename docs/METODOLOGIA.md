# Metodología experimental

## Problema

1. **MLP**: clasificación de resultados H (local), D (empate), A (visitante), con probabilidad estimada de cada clase. Arquitectura con capas ocultas de 64 y 32 neuronas, ReLU, dropout 0.15 y entropía cruzada ponderada. Ensamble de semillas 7, 42 y 123; 8 épocas.
2. **LSTM**: regresión de goles medios local y visitante a partir de secuencias de 15 partidos previos por equipo, pérdida Poisson, ensamble de semillas 11 y 42; 15 épocas.
3. **CNN**: pendiente de diseño e implementación. No se atribuyen métricas a esta arquitectura.

## Datos y división temporal

- Dataset principal `epl_final.csv`: 9,380 partidos, 22 columnas (2000/01–2024/25).
- Histórico consolidado: 9,410 partidos hasta 2024/25; contiene 30 partidos adicionales del último curso.
- Conjunto final: 2025/26, 380 partidos. Se carga únicamente después de concluir el entrenamiento y selección.
- MLP: entrenamiento 2005/06–2021/22 (6,460 partidos); calibración 2022/23 (380); diagnóstico 2023/24 (380).
- LSTM: entrenamiento 2017/18–2021/22 (1,900 partidos); calibración 2022/23 (380); diagnóstico 2023/24 (380).

Los notebooks preparan las variables de cada encuentro utilizando únicamente fechas anteriores; los resultados de partidos de una misma fecha no intervienen en las entradas de otros de esa fecha. Se ajustan normalizadores **solo con entrenamiento**, y en test se usa `transform()` sin `fit()`.

## Métricas y baselines

- MLP: F1 macro, exactitud, log-loss y recall de empates; comparación con regresión logística equilibrada.
- LSTM: MAE de goles y desviación Poisson; comparación con regresión Poisson tabular.
- Las matrices de confusión y las curvas de entrenamiento se generan directamente en Colab.

## Interpretación

La evaluación 2025/26 se ejecutó después del congelamiento de los modelos y ahora sirve para **reproducibilidad**, no para una nueva selección de hiperparámetros. Los resultados v1/2024-25 y v2/2025-26 no se pueden atribuir directamente al cambio de arquitectura por usar temporadas distintas. Las predicciones simuladas posteriores a mayo de 2026 usan un histórico que puede estar desactualizado.
