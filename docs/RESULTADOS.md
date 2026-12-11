# Resultados experimentales — FutbolerIA

En este documento presento los resultados obtenidos al ejecutar los modelos MLP, LSTM y CNN en Google Colab. Mantengo separadas las evaluaciones porque corresponden a tareas distintas.

## 1. MLP — Predicción de resultados

**Conjunto de test:** Premier League, temporada **2025/26**, 380 partidos.

| Métrica | MLP | Regresión logística |
|---|---:|---:|
| F1 macro | 0.4000 | **0.4069** |
| Accuracy | 0.4237 | **0.4395** |
| Recall de empates | **0.2019** (21/104) | 0.1731 (18/104) |
| Log-loss | 1.0668 | **1.0548** |

La regresión logística logró un mejor F1 macro, una mayor exactitud y un log-loss inferior. El MLP, por su parte, presentó una recuperación ligeramente superior de los empates, una clase especialmente difícil de predecir.

## 2. LSTM — Estimación de goles

**Conjunto de test:** Premier League, temporada **2025/26**, 380 partidos.

| Métrica | LSTM | Regresión Poisson |
|---|---:|---:|
| MAE global | 0.8978 | **0.8898** |
| MAE local | **0.9385** | 0.9412 |
| MAE visitante | 0.8572 | **0.8385** |
| Desviación Poisson | 1.0770 | **1.0674** |

La regresión Poisson obtuvo una ventaja ligera en MAE global y desviación Poisson. La LSTM consiguió un MAE local apenas menor, mientras que el baseline presentó menor error para los goles visitantes. Considero importante conservar esta comparación como evidencia de evaluación y no presentar una mejora que los datos no sostienen.

## 3. CNN — Reconocimiento visual de camisolas

**Arquitectura:** ResNet18 preentrenada, adaptada a **20 clubes europeos**.

### Dataset y partición

| Concepto | Cantidad |
|---|---:|
| Imágenes válidas encontradas | 3,469 |
| Copias exactas adicionales excluidas lógicamente | 7 |
| Imágenes elegibles | **3,462** |
| Entrenamiento | 2,415 |
| Validación | 525 |
| Test | 522 |

### Rendimiento

| Métrica | Validación | Test |
|---|---:|---:|
| Accuracy | 0.8248 | **0.8046** |
| Precisión macro | 0.8387 | 0.8099 |
| Recall macro | 0.8244 | 0.8013 |
| F1 macro | **0.8263** | **0.8005** |
| Pérdida de validación / log-loss de test | 0.6139 | 0.6330 |

Seleccioné el checkpoint de la **época 11** mediante F1 macro de validación (**0.8263**). En el conjunto de test obtuvo una exactitud del **80.46 %**, equivalente a **420 imágenes correctas de 522**. El log-loss final fue **0.6330**.

Las diferencias entre validación y test son moderadas (aproximadamente **2.02 puntos porcentuales de exactitud** y **0.0258 de F1 macro**). Aun así, los resultados describen el comportamiento dentro de esta colección y no sustituyen una evaluación específica con fotografías externas.

### Análisis de errores

La red mostró un rendimiento diferente según el club. Algunas camisolas de equipos con colores y patrones próximos pueden confundirse, y la diversidad de temporadas y tipos de fotografía aumenta la dificultad. La matriz de confusión y los ejemplos de predicciones del notebook `06_cnn_resnet18_futbolerIA.ipynb` permiten examinar esos casos.

## 4. Interpretación global

En FutbolerIA logré implementar tres arquitecturas con aplicaciones diferentes:

- **MLP:** predicción de resultados a partir de estadísticas tabulares.
- **LSTM:** estimación de goles mediante secuencias temporales.
- **CNN:** clasificación de fotografías de camisolas mediante características visuales.

La CNN consiguió el mejor porcentaje de aciertos **dentro de su propia tarea**, pero esta cifra no debe compararse directamente con la exactitud del MLP ni con el MAE de la LSTM. Las arquitecturas utilizan distintos conjuntos de datos, salidas y métricas.

Estos experimentos me permitieron evaluar tanto las capacidades como las limitaciones de cada técnica, incluyendo la utilidad de los modelos estadísticos sencillos como referencias para MLP y LSTM.
