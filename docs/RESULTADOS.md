# Resultados reproducidos en Google Colab

## Test 2025/26 — 380 partidos

| Clasificación | MLP | Regresión logística |
|---|---:|---:|
| F1 macro | 0.4000 | **0.4069** |
| Exactitud | 0.4237 | **0.4395** |
| Recall de empates | **0.2019** (21/104) | 0.1731 (18/104) |
| Log-loss | 1.0668 | **1.0548** |

| Goles | LSTM | Regresión Poisson |
|---|---:|---:|
| MAE global | 0.8978 | **0.8898** |
| MAE local | **0.9385** | 0.9412 |
| MAE visitante | 0.8572 | **0.8385** |
| Desviación Poisson | 1.0770 | **1.0674** |

## Diagnóstico 2023/24

MLP ponderado ensamble F1 macro: **0.4736**. Los F1 de las semillas 7, 42 y 123 fueron aproximadamente 0.4702, 0.4671 y 0.4714. Esta temporada ya formó parte del análisis exploratorio; no es un test final intacto.

## Demostración

Los notebooks incluyen un ejemplo Arsenal–Chelsea del 6 de septiembre de 2026, posterior al conjunto histórico disponible. El pronóstico LSTM fue de aproximadamente **1.964 goles Arsenal** y **0.687 Chelsea**; el MLP eligió victoria local como clase más probable. **Una coincidencia con el marcador real no valida por sí sola la capacidad de generalización.**

## Conclusión

La regresión logística superó ligeramente al MLP en F1 macro y log-loss sobre 2025/26; el MLP mostró mejor recall de empates. La regresión Poisson logró un MAE global menor que la LSTM. Ambos modelos neuronales funcionan y son reproducibles, sin evidencia de superioridad general sobre los baselines.
