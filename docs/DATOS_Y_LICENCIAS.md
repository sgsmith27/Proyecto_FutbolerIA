# Fuentes y descripción de los datasets — FutbolerIA

Para desarrollar FutbolerIA utilicé dos tipos de conjuntos de datos: **registros estadísticos de partidos** para las redes MLP y LSTM y **fotografías de camisolas** para la CNN.

## 1. Partidos de la Premier League — MLP y LSTM

Trabajé con estadísticas históricas de encuentros de Premier League, incluyendo resultados, goles y distintas estadísticas de los equipos. Utilicé un archivo histórico inicial con **9,380 partidos** (2000/01–2024/25), una consolidación de **9,410 partidos** hasta 2024/25 y un conjunto de evaluación de la temporada **2025/26** con **380 partidos**.

**Fuentes originales:**

- [Football-Data.co.uk — Premier League y temporadas históricas](https://www.football-data.co.uk/englandm.php)
- [Repositorio football-datasets — Premier League 2025/26](https://github.com/datasets/football-datasets/blob/main/datasets/premier-league/season-2526.csv)

Las particiones temporales y la preparación de variables están descritas en [METODOLOGIA.md](METODOLOGIA.md).

## 2. Camisolas de clubes europeos — CNN

Utilicé fotografías de camisolas de **20 clubes europeos**. El conjunto original estaba distribuido en carpetas por club y contenía imágenes de diferentes temporadas, tipos de uniforme y condiciones de captura.

**Fuente original:**

- [Jersey Recognizer — repositorio del proyecto](https://github.com/TanvirRaihanKhan/Jersey_Recognizer)
- [Carpeta de imágenes publicada como fuente por el autor](https://drive.google.com/drive/folders/1-2DMtIrf3HwaWjxGbklJH7OBimS-KvYT?usp=sharing)

Tras la exploración identifiqué **3,469 fotografías válidas**. El procedimiento de depuración y desduplicación produjo un manifiesto de **3,462 imágenes**, utilizado con particiones fijas de **2,415 entrenamiento / 525 validación / 522 test**.

El desarrollo del clasificador visual está documentado en [CNN_DESARROLLO.md](CNN_DESARROLLO.md).

## 3. Herramientas

- [PyTorch](https://pytorch.org/)
- [scikit-learn](https://scikit-learn.org/)
- [Google Colab](https://colab.research.google.com/)

La metodología y los resultados se encuentran en los notebooks y documentos de este repositorio.
