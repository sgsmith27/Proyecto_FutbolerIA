# ⚽ FutbolerIA — Predicción de fútbol con Deep Learning

**Primer avance académico · MLP y LSTM completadas · CNN pendiente**

FutbolerIA estudia la predicción de resultados y goles en la **Premier League inglesa** mediante redes neuronales **MLP**, **LSTM** y, como siguiente etapa del proyecto, **CNN**. El desarrollo utiliza Python, PyTorch, scikit-learn y Google Colab. Este repositorio documenta el avance entregado; **no presenta la CNN como implementada**.

## Estado actual

| Arquitectura | Objetivo | Estado |
|---|---|---|
| MLP (*Multilayer Perceptron*) | Clasificar victoria local (H), empate (D) y victoria visitante (A) | ✅ Entrenada y evaluada en Colab |
| LSTM (*Long Short-Term Memory*) | Estimar goles medios del equipo local y visitante | ✅ Entrenada y evaluada en Colab |
| CNN (*Convolutional Neural Network*) | Tercera arquitectura de comparación; enfoque y representación por definir | ⏳ Pendiente |

Las redes neuronales se comparan con modelos estadísticos de referencia: **regresión logística** para clasificación y **regresión Poisson** para goles.

## Notebooks de Google Colab

| Archivo | Descripción |
|---|---|
| [`01_datos_y_protocolo_colab.ipynb`](notebooks/01_datos_y_protocolo_colab.ipynb) | Exploración del dataset y separación temporal (material auxiliar) |
| [`02_mlp_entrenamiento_completo_colab_final.ipynb`](notebooks/02_mlp_entrenamiento_completo_colab_final.ipynb) | MLP: datos, características, arquitectura, entrenamiento con tres semillas, gráficas, métricas, baseline y test 2025/26 |
| [`03_lstm_entrenamiento_completo_colab_final.ipynb`](notebooks/03_lstm_entrenamiento_completo_colab_final.ipynb) | LSTM: secuencias históricas, arquitectura, entrenamiento con dos semillas, gráficas, evaluación Poisson y test 2025/26 |

Los dos notebooks finales incluyen **salidas de ejecuciones realizadas en Google Colab**. Para volver a ejecutarlos necesitarás los archivos CSV privados descritos más abajo.

## Reproducir en Google Colab

1. Abre [Google Colab](https://colab.research.google.com/), importa el notebook desde GitHub o súbelo desde tu equipo y ejecuta las celdas en orden.
2. Monta Google Drive cuando el notebook lo solicite. Los notebooks esperan los CSV en la **raíz** de `Mi unidad` (`/content/drive/MyDrive/`):

   ```text
   MyDrive/
   ├── epl_final.csv
   ├── epl_2000_2025_consolidado_PRIVADO.csv
   └── test_2526_verified_PRIVATE.csv
   ```

3. Ejecuta el entrenamiento MLP/LSTM, las comparaciones estadísticas y la evaluación temporal. El notebook MLP genera archivos en `outputs_mlp/` y `outputs_mlp_2025_26/`; el LSTM en `outputs_lstm/` y `outputs_lstm_2025_26/`.
4. Consulta [`docs/METODOLOGIA.md`](docs/METODOLOGIA.md) y [`docs/RESULTADOS.md`](docs/RESULTADOS.md) para comprender las particiones y las limitaciones.

**Importante:** el repositorio **no incluye** los CSV completos ni los checkpoints `.pt` / `.joblib`. Los archivos deben obtenerse de la fuente autorizada del proyecto y mantenerse en Drive; su redistribución no se presupone permitida. Los CSV de desarrollo deben contener las 22 columnas EPL previstas por los notebooks. No se ejecutan descargas automáticas de datasets.

## Resultados de referencia — test 2025/26 (380 partidos)

| Métrica | MLP ponderado (3 semillas) | Regresión logística |
|---|---:|---:|
| F1 macro | 0.4000 | **0.4069** |
| Exactitud | 0.4237 | **0.4395** |
| Recall de empates | **0.2019** | 0.1731 |
| Log-loss | 1.0668 | **1.0548** |

| Métrica | LSTM (2 semillas) | Regresión Poisson |
|---|---:|---:|
| MAE de goles | 0.8978 | **0.8898** |
| Desviación Poisson | 1.0770 | **1.0674** |

Las métricas se reproducen en los notebooks ejecutados; **no implican que los modelos neuronales superen a los baselines**. La temporada 2025/26 fue utilizada para evaluación final y no debe utilizarse para reajustar hiperparámetros. Comparar v1 contra v2 exige cautela porque se evaluaron en temporadas distintas.

## Organización

```text
FutbolerIA/
├── notebooks/               # 3 notebooks Jupyter (2 arquitecturas completas + auditoría)
├── docs/                    # Metodología, resultados, fuentes y hoja de ruta CNN
├── scripts/                 # Verificación estática de notebooks
├── requirements.txt
├── .gitignore
└── README.md
```

## Próximo avance: CNN

La CNN es un requisito de la entrega final, pero **no está implementada en este primer avance**. Se desarrollará en un notebook independiente, usando una representación explícita de los datos históricos y comparaciones temporales apropiadas. Véase [`docs/CNN_PENDIENTE.md`](docs/CNN_PENDIENTE.md).

## Fuentes y limitaciones

Datos históricos de partidos de Premier League; fuente de referencia [Football-Data.co.uk](https://www.football-data.co.uk/englandm.php), más los CSV consolidados del proyecto. La disponibilidad pública de un dataset no garantiza permiso para redistribuirlo. Modelo basado en estadísticas históricas, sin modelado completo de lesiones, cambios de plantilla ni mercado de fichajes. Los ejemplos de pronóstico individual no prueban precisión generalizada.

**Uso:** investigación y práctica académica. No constituye un sistema de apuestas ni ofrece garantías sobre resultados deportivos.
