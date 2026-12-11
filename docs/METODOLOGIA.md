# Metodología experimental — FutbolerIA

## Enfoque general

En este proyecto implementé **tres arquitecturas de Deep Learning**. Cada una responde a un problema distinto dentro del fútbol: clasificación de resultados (MLP), regresión de goles (LSTM) y clasificación de imágenes (CNN). Diseñé procedimientos de evaluación independientes para no comparar métricas de tareas incompatibles.

## 1. MLP: resultados de partidos

Construí variables estadísticas a partir de historiales anteriores a cada encuentro. Utilicé indicadores de goles a favor y en contra, puntos, localía, descanso, tiros, tiros a puerta, córneres, faltas y tarjetas, con ventanas históricas de ocho partidos. El vector del partido contiene 39 características derivadas.

El modelo utiliza capas densas de **64 y 32 neuronas**, activación ReLU, **dropout de 0.15** y una salida de tres clases: victoria local (H), empate (D) o victoria visitante (A). Entrené tres semillas (**7, 42 y 123**) durante **ocho épocas**, con AdamW y entropía cruzada ponderada.

Ajusté `StandardScaler` únicamente sobre entrenamiento. La evaluación se comparó con una **regresión logística** y se midió mediante accuracy, F1 macro, log-loss y recall de empates.

## 2. LSTM: goles esperados

Para predecir la intensidad media de goles de cada equipo, construí secuencias ordenadas con los **15 partidos previos por equipo**, sin incluir información del encuentro objetivo. Utilicé una red **LSTM** con salida para los goles esperados del local y del visitante, función de pérdida Poisson y dos semillas (**11 y 42**) durante **15 épocas**.

Comparé el modelo con una **regresión Poisson**. Las métricas principales fueron MAE global, MAE local/visitante y desviación Poisson.

## 3. Separación temporal de MLP y LSTM

| Etapa | MLP | LSTM |
|---|---|---|
| Entrenamiento | 2005/06–2021/22 (6,460 partidos) | 2017/18–2021/22 (1,900 partidos) |
| Calibración y desarrollo | 2022/23 | 2022/23 |
| Diagnóstico | 2023/24 | 2023/24 |
| Historial auxiliar | Temporadas disponibles hasta 2024/25 para obtener características anteriores | Temporadas disponibles hasta 2024/25 para construir secuencias |
| Test final | 2025/26, 380 partidos | 2025/26, 380 partidos |

Apliqué una preparación cronológica para que los encuentros evaluados no incorporaran información futura en sus variables. Reservé 2025/26 como evaluación final y no la utilicé para seleccionar hiperparámetros.

## 4. CNN: clasificación de camisolas

### Dataset y exploración

Utilicé imágenes organizadas en carpetas por club. Después de la validación de lectura, identifiqué **3,469 imágenes válidas** entre **20 clases**. La auditoría incluyó formatos, distribución por equipo, inspección visual, duplicados exactos (SHA-256) y candidatos de similitud perceptual (pHash).

Eliminé de manera lógica **7 copias adicionales** de duplicados exactos y conservé **3,462 imágenes únicas** en el manifiesto final. Durante la depuración también revisé comparaciones sospechosas entre equipos, relaciones visuales y posibles conflictos de agrupación.

### Particiones fijas y control de fuga

Utilicé el manifiesto `dataset_particiones_final.csv`, con las columnas `ruta_relativa`, `equipo`, `grupo_visual`, `conjunto`, `sha256` y `phash`.

| Conjunto | Imágenes | Porcentaje aproximado |
|---|---:|---:|
| Entrenamiento | 2,415 | 69.76 % |
| Validación | 525 | 15.17 % |
| Test | 522 | 15.08 % |
| **Total** | **3,462** | **100 %** |

Comprobé que una misma ruta no se repitiera, que los grupos visuales identificados no se repartieran entre conjuntos y que los archivos con el mismo SHA-256 no cruzaran las particiones. Los grupos visuales son un mecanismo de control práctico: no garantizan identificar todas las similitudes posibles.

### Arquitectura y entrenamiento

Implementé **ResNet18 preentrenada**, con imágenes RGB redimensionadas a **224 × 224 píxeles** y una última capa adaptada a **20 clases**. Utilicé transferencia de aprendizaje en dos fases: **tres épocas** iniciales para la cabeza clasificadora y **ocho épocas** de ajuste fino de las capas habilitadas; el proceso total fue de **11 épocas**.

Apliqué transformaciones y aumentación moderada exclusivamente sobre el conjunto de entrenamiento. Validación y test utilizaron transformaciones deterministas. Entrené con **CrossEntropyLoss** y **AdamW**, seleccionando el checkpoint según el **F1 macro de validación**.

El conjunto de test se utilizó para la evaluación final después de elegir el modelo. Reporté accuracy, precisión macro, recall macro, F1 macro, log-loss, matriz de confusión y ejemplos de aciertos y errores.

## 5. Reproducibilidad y limitaciones

Documenté los parámetros, las semillas, las particiones y los resultados en notebooks de Google Colab. Para la CNN mantuve fija la distribución aprobada y registré hashes de los archivos de evaluación.

Una exactitud de test alta dentro de una colección no implica necesariamente el mismo desempeño en fotografías externas. En las predicciones de partidos, las métricas muestran que los modelos estadísticos de referencia pueden resultar competitivos o superiores a las redes neuronales evaluadas.

Los detalles numéricos están en [RESULTADOS.md](RESULTADOS.md) y la documentación específica de la red visual en [CNN_DESARROLLO.md](CNN_DESARROLLO.md).
