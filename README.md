# FutbolerIA — Deep Learning aplicado al fútbol

**Proyecto académico | Python · PyTorch · Google Colab | MLP · LSTM · CNN**

## Presentación

En **FutbolerIA** desarrollé y evalué tres arquitecturas de redes neuronales profundas aplicadas al fútbol. Mi objetivo fue estudiar cómo diferentes representaciones de los datos y técnicas de aprendizaje pueden resolver problemas de clasificación y regresión: la predicción de resultados de partidos, la estimación de goles y el reconocimiento visual de camisolas de clubes.

El proyecto reúne tres experiencias complementarias. Para las arquitecturas **MLP** y **LSTM** utilicé datos históricos de la **Premier League inglesa**. Para la **CNN** trabajé con fotografías de camisolas pertenecientes a **20 clubes europeos**, incluidos equipos de distintas ligas. Implementé los experimentos en notebooks de Google Colab, comparé los modelos predictivos con referencias estadísticas y documenté sus resultados y limitaciones.

## Modelos desarrollados

| Arquitectura | Aplicación | Entrada | Resultado |
|---|---|---|---|
| **MLP** | Predicción del resultado de un partido de Premier League | Estadísticas históricas y variables derivadas | Probabilidades de victoria local, empate y victoria visitante |
| **LSTM** | Predicción de goles | Secuencias de encuentros anteriores de ambos equipos | Estimación de goles medios del local y del visitante |
| **CNN ResNet18** | Reconocimiento de camisolas | Fotografías RGB de camisolas de 20 clubes | Equipo identificado y puntuaciones de clasificación |

La CNN resuelve un problema de **visión computacional** diferente de las predicciones deportivas del MLP y la LSTM. Por ello, no comparo directamente sus métricas: cada modelo tiene una tarea, un dataset y un protocolo de evaluación propios.

## Organización de los notebooks

He organizado la entrega siguiendo el proceso de análisis, preparación, entrenamiento y evaluación:

| Notebook | Contenido |
|---|---|
| [`01_datos_y_protocolo.ipynb`](notebooks/01_datos_y_protocolo.ipynb) | Datos de partidos, protocolo experimental y criterios de evaluación |
| [`02_mlp_futbolerIA.ipynb`](notebooks/02_mlp_futbolerIA.ipynb) | Ingeniería de características, entrenamiento y evaluación del MLP |
| [`03_lstm_futbolerIA.ipynb`](notebooks/03_lstm_futbolerIA.ipynb) | Secuencias temporales, entrenamiento y predicción de goles con LSTM |
| [`04_cnn_exploracion_dataset.ipynb`](notebooks/04_cnn_exploracion_dataset.ipynb) | Exploración de imágenes, etiquetas, clases y calidad de los datos |
| [`05_cnn_preprocesamiento_dataset.ipynb`](notebooks/05_cnn_preprocesamiento_dataset.ipynb) | Auditoría, trazabilidad, particiones y preparación para PyTorch |
| [`06_cnn_resnet18_futbolerIA.ipynb`](notebooks/06_cnn_resnet18_futbolerIA.ipynb) | Transfer learning, entrenamiento, evaluación e inferencia de la CNN |

## Resultados principales

### MLP — Clasificación de resultados (Premier League 2025/26)

Evalué el MLP sobre **380 partidos** de la temporada 2025/26, utilizando como referencia una regresión logística.

| Métrica | MLP | Regresión logística |
|---|---:|---:|
| Exactitud | 42.37 % | 43.95 % |
| F1 macro | 0.4000 | 0.4069 |
| Recall de empates | 20.19 % | 17.31 % |
| Log-loss | 1.0668 | 1.0548 |

La regresión logística obtuvo mejores métricas globales; el MLP identificó una proporción ligeramente mayor de empates.

### LSTM — Estimación de goles (Premier League 2025/26)

Evalué la LSTM en los mismos **380 partidos** y la comparé con una regresión Poisson.

| Métrica | LSTM | Regresión Poisson |
|---|---:|---:|
| MAE global de goles | 0.8978 | 0.8898 |
| Desviación Poisson | 1.0770 | 1.0674 |

La regresión Poisson presentó un error global ligeramente menor. Incluí estos resultados para valorar las arquitecturas con criterios experimentales y no asumir que una red más compleja siempre ofrece mejores predicciones.

### CNN ResNet18 — Identificación de camisolas

Entrené una CNN ResNet18 con **3,462 imágenes de 20 clubes**, distribuidas en **2,415 de entrenamiento, 525 de validación y 522 de test**. Seleccioné el modelo según el F1 macro de validación.

| Métrica | Validación | Test |
|---|---:|---:|
| Exactitud | 82.48 % | **80.46 %** |
| Precisión macro | 0.8387 | 0.8099 |
| Recall macro | 0.8244 | 0.8013 |
| F1 macro | 0.8263 | **0.8005** |

La evaluación de test produjo **420 aciertos sobre 522 imágenes**. El rendimiento corresponde a la colección evaluada; fotografías procedentes de entornos distintos pueden presentar mayor dificultad.

Encontrarás el desglose completo en [`docs/RESULTADOS.md`](docs/RESULTADOS.md).

## Fuentes originales de datos

- **Partidos de Premier League:** [Football-Data.co.uk — England](https://www.football-data.co.uk/englandm.php).
- **Datos complementarios de la temporada 2025/26:** [football-datasets — season-2526.csv](https://github.com/datasets/football-datasets/blob/main/datasets/premier-league/season-2526.csv).
- **Fotografías de camisolas de clubes europeos:** [Jersey Recognizer — repositorio original](https://github.com/TanvirRaihanKhan/Jersey_Recognizer) y [carpeta de datos enlazada por su autor](https://drive.google.com/drive/folders/1-2DMtIrf3HwaWjxGbklJH7OBimS-KvYT?usp=sharing).

La descripción de los conjuntos y sus aplicaciones está en [`docs/DATOS_Y_LICENCIAS.md`](docs/DATOS_Y_LICENCIAS.md).

## Reproducibilidad

Desarrollé los notebooks con **Python, PyTorch, pandas, NumPy, scikit-learn y Google Colab**.

1. Abrir el notebook correspondiente en [Google Colab](https://colab.research.google.com/) y ejecutar las celdas en orden.
2. Para **MLP/LSTM**, los notebooks utilizan los CSV históricos desde `/content/drive/MyDrive/`.
3. Para **CNN**, las imágenes están organizadas por equipo en `/content/drive/MyDrive/futbolerIA_CNN/data/` y el manifiesto aprobado se lee desde `/content/drive/MyDrive/futbolerIA_CNN/auditoria_revision/dataset_particiones_final.csv`.
4. Para entrenar **ResNet18**, se utiliza GPU cuando está disponible. El notebook genera curvas de entrenamiento, métricas, matriz de confusión y ejemplos de inferencia.

La secuencia reproducible de la CNN es **exploración → preprocesamiento → entrenamiento y evaluación**. Las divisiones finales del dataset se conservaron mediante un manifiesto, sin reconstruirlas durante el entrenamiento.

## Documentación

- [`docs/METODOLOGIA.md`](docs/METODOLOGIA.md) — Diseño experimental y prevención de fuga de información.
- [`docs/RESULTADOS.md`](docs/RESULTADOS.md) — Resultados cuantitativos e interpretación.
- [`docs/CNN_DESARROLLO.md`](docs/CNN_DESARROLLO.md) — Arquitectura, depuración del dataset y entrenamiento visual.
- [`docs/DATOS_Y_LICENCIAS.md`](docs/DATOS_Y_LICENCIAS.md) — Datasets y referencias originales.

## Conclusiones

Con FutbolerIA pude implementar las tres familias de arquitecturas solicitadas y comprender sus diferencias: datos tabulares en el MLP, dependencias temporales en la LSTM y características espaciales en la CNN. Los resultados muestran que la complejidad de una red neuronal no garantiza superar un modelo estadístico sencillo; en cambio, **ResNet18 obtuvo una exactitud de 80.46 %** en la tarea visual definida. Estas observaciones forman parte del análisis experimental de mi proyecto.

**Alcance:** proyecto de aprendizaje e investigación académica. Las predicciones deportivas se interpretan como estimaciones, no como resultados garantizados.
