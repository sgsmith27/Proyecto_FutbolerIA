# CNN — Próximo avance (pendiente)

La actividad final contempla tres arquitecturas: MLP, LSTM/RNN y CNN. Este primer avance **solo completa MLP y LSTM**. No hay un entrenamiento CNN ni métricas CNN en esta versión.

## Trabajo que falta

- Definir una representación de matrices/ventanas históricas adecuada para convoluciones 1D, sin utilizar información del mismo partido posterior al saque inicial.
- Construir arquitectura CNN en PyTorch, presentar dimensiones y justificar filtros, padding y regularización.
- Entrenar con particiones temporales y documentar curvas de pérdida.
- Evaluar frente a los mismos baselines y analizar errores sin modificar los resultados congelados de MLP/LSTM.
- Publicar `notebooks/04_cnn_entrenamiento_completo_colab.ipynb` solo cuando exista una implementación real y comprobada.

No se añaden resultados simulados o un notebook ficticio para aparentar cumplimiento.
