# CNN — Reconocimiento de camisolas de fútbol

## Objetivo

Como tercera arquitectura de FutbolerIA desarrollé una **red neuronal convolucional 2D** para reconocer el club al que pertenece una camiseta a partir de su fotografía. Elegí esta tarea para abordar explícitamente **visión computacional** y complementar el análisis tabular y temporal de mis otros dos modelos.

## Dataset utilizado

La colección procede del proyecto [Jersey Recognizer](https://github.com/TanvirRaihanKhan/Jersey_Recognizer), que enlaza las [fotografías de camisolas](https://drive.google.com/drive/folders/1-2DMtIrf3HwaWjxGbklJH7OBimS-KvYT?usp=sharing). Las imágenes están agrupadas por nombre de equipo y muestran diferentes temporadas, colores y perspectivas; incluyen camisetas aisladas y otras vestidas por jugadores.

Identifiqué **20 clubes**: AC Milan, Arsenal, Atlético de Madrid, Barcelona, Bayern Munich, Borussia Dortmund, Chelsea, FC Porto, Inter Milan, Juventus, Leeds United, Liverpool, Manchester City, Manchester United, Napoli, Newcastle United, Paris Saint-Germain, Real Madrid, Southampton y Tottenham Hotspur.

## Exploración y depuración

1. Realicé el inventario de las carpetas y comprobé qué archivos podían decodificarse como imágenes.
2. Detecté **3,469 fotografías válidas** y otros **105 archivos no incorporados** al conjunto visual.
3. Examiné duplicados exactos mediante **SHA-256** y posibles similitudes visuales mediante **pHash**, complementado con revisiones perceptuales.
4. Revisé manualmente las comparaciones ambiguas y corregí las contradicciones de agrupación.
5. Conservé **3,462 imágenes únicas** para el entrenamiento y la evaluación, manteniendo trazabilidad en el archivo `dataset_particiones_final.csv`.

La agrupación de imágenes relacionadas buscó reducir el riesgo de que fotografías prácticamente iguales quedaran repartidas entre entrenamiento y test. Los resultados de la revisión automatizada fueron contrastados mediante inspección de muestras.

## Preparación de imágenes

Utilicé imágenes RGB con entrada de **224 × 224 píxeles**. Apliqué normalización compatible con los pesos preentrenados y aumentación moderada únicamente durante el entrenamiento. El resto de los conjuntos se procesa de manera determinista.

Las particiones se mantuvieron fijas: **2,415** imágenes para entrenamiento, **525** para validación y **522** para test. El notebook de entrenamiento lee directamente el manifiesto aprobado, sin generar una nueva división.

## Arquitectura y entrenamiento

Mi modelo principal fue una **ResNet18** con pesos preentrenados y una capa final adaptada a **20 clases**. Utilicé transferencia de aprendizaje en dos fases:

- **Fase inicial:** entrenamiento de la capa clasificadora durante tres épocas.
- **Ajuste fino:** entrenamiento de las capas habilitadas durante ocho épocas adicionales.

La función objetivo fue **CrossEntropyLoss**, el optimizador **AdamW** y el criterio de selección del mejor checkpoint fue el **F1 macro de validación**. Registré las curvas de entrenamiento y validación para analizar convergencia y posible sobreajuste.

## Resultados

| Indicador | Resultado |
|---|---:|
| Mejor época | 11 |
| F1 macro de validación | 0.8263 |
| Accuracy de validación | 82.48 % |
| **Accuracy de test** | **80.46 %** |
| F1 macro de test | 0.8005 |
| Precisión macro de test | 0.8099 |
| Recall macro de test | 0.8013 |
| Imágenes de test | 522 |
| Aciertos de test | 420 |

Incluí una matriz de confusión, ejemplos de predicciones correctas e incorrectas y una prueba de inferencia con una fotografía cargada en Colab. El rendimiento en fotografías externas requiere evaluación adicional para medir la capacidad de generalización fuera de esta colección.

## Notebooks relacionados

- [`04_cnn_exploracion_dataset.ipynb`](../notebooks/04_cnn_exploracion_dataset.ipynb)
- [`05_cnn_preprocesamiento_dataset.ipynb`](../notebooks/05_cnn_preprocesamiento_dataset.ipynb)
- [`06_cnn_resnet18_futbolerIA.ipynb`](../notebooks/06_cnn_resnet18_futbolerIA.ipynb)

Este componente **clasifica camisolas en una fotografía**; no realiza detección de múltiples jugadores u objetos en escenas de partido.
