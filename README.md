# ValuePredictor

Mini proyecto en Python para estimar el valor de mercado futuro de futbolistas ofensivos de la Premier League a partir del valor de mercado el año pasado y su rendimiento anual en goles y asistencias (`G+A`).

Solo se consideró jugadores atacantes o mediocampistas ofensivos debido a que jugadores como defensas o mediocampistas no odensivos no suelen ser valorados por su output frente al arco.

Adicionalemnte, solo se usó jugadores de la Preimer League debido a que en otras ligas nacionales (como la de España o la de Alemania) se suele menospreciar los goles y asistencias por estar en una liga "más fácil" o se suelen ignorar por estar en clubes no tan conocidos, por lo que al calcular el valor futuro de mercado de jugadores tendría que haber tenido en cuenta más variables, como la relevancia del club, la dificultad o valor de cada gol o asistencia, etc.

## Objetivo

Construir una función simple y lineal que relacione el valor de mercado de un jugador al cierre de un año (`Valor_2024`) y su producción ofensiva durante el año calendario siguiente (`GA_2025`, de enero a diciembre) para predecir su nuevo valor de mercado (`Valor_2025`).

## Orden de ejecución

Los scripts dentro de la carpeta `src/` deben ejecutarse en el siguiente orden:

1. `python src/extract_historical_ranged.py` — Descarga y extrae el historial de valoraciones de mercado de Transfermarkt para el rango de años configurado (`top_100_2024_2025.csv`).
2. `python src/extract_top_scorers.py` — Extrae goles y asistencias por año calendario (enero a diciembre) de la Premier League (`scorers_PL_2025.csv`).
3. `python src/LeerData.py` — Cruza ambos archivos, filtra posiciones ofensivas (`Attack` y `Attacking Midfield`), calcula `GA_2025` y genera el dataset limpio (`data/dataset_modelo.csv`).
4. `python src/process_data.py` — Calcula los coeficientes del modelo mediante la Ecuación Normal, evalúa las métricas (`MAE` y `R²`) y genera predicciones.

## Fuentes de datos y extracción

1. **Valoraciones históricas y estadísticas por año calendario (`kagglehub`):**
   - Dataset `davidcariboo/player-scores` (datos históricos de Transfermarkt).
   - Se utilizó `player_valuations.csv` y `players.csv` para obtener la última valoración anual de cada jugador.
   - Se utilizó `appearances.csv` y `clubs.csv` para sumar goles y asistencias exactos por año calendario (enero a diciembre de 2025) en la Premier League (`GB1`).
2. **Scripts complementarios de APIs:**
   - Consulta al ranking de valores de mercado actuales (`api.api.sh/transfermarkt`).
   - Consulta de goleadores por temporada de la Premier League (`api.football-data.org`).

## Preparación del dataset

Se cruzaron los registros de jugadores que estuvieron en el ranking de valoración de 2024 y 2025, filtrando por posiciones ofensivas (`Attack` y `Attacking Midfield`). El dataset inicial (`data/dataset_modelo.csv`) contó con **26 jugadores** y las siguientes columnas:

- `Jugador`: Nombre del futbolista.
- `Valor_2024`: Valor de mercado al cierre de 2024 (EUR).
- `GA_2025`: Suma de goles y asistencias en Premier League durante el año calendario 2025.
- `Valor_2025`: Valor de mercado real al cierre de 2025 (EUR).

## Metodología matemática

Se implementó una **Regresión Lineal Múltiple** mediante **Mínimos Cuadrados Ordinarios (OLS)** resuelta de forma exacta con la **Ecuación Normal** usando `numpy`:

$$\beta = (X^T X)^{-1} X^T y$$

Donde:
- `X` es la matriz de entradas con una columna de unos (intercepto), `Valor_2024` (en millones de EUR) y `GA_2025`.
- `y` es el vector objetivo con `Valor_2025` (en millones de EUR).
- `beta` es el vector de coeficientes `[b0, b1, b2]`.

El desempeño del modelo se evaluó mediante:
- **MAE (Error Absoluto Medio):** promedio del error en millones de euros.
- **R² (Coeficiente de Determinación):** calculado de forma matricial comparando el error del modelo contra la varianza respecto a la media.

## Resultados

### 1. Modelo base (26 jugadores)

Fórmula obtenida con la muestra completa:

```text
Valor_2025 (M) = 11.94 + (0.629 * Valor_2024_M) + (1.376 * GA_2025)
```

- **MAE:** 12.37 millones de EUR
- **R²:** 0.727
- **Predicción de ejemplo (65M EUR y 20 G+A):** `80.33 M EUR`

### 2. Modelo ajustado sin los 4 mayores outliers (22 jugadores)

Se eliminaron los 4 jugadores con mayor error absoluto en el modelo base (**Phil Foden**, **Alexander Isak**, **Bruno Fernandes** y **Hugo Ekitiké**), obteniendo una mejora significativa en el ajuste:

```text
Valor_2025 (M) = 2.19 + (0.706 * Valor_2024_M) + (1.722 * GA_2025)
```

- **MAE:** 6.82 millones de EUR
- **R²:** 0.937
- **Predicción de ejemplo (65M EUR y 20 G+A):** `82.51 M EUR`

### Comparativa

| Versión del modelo | Jugadores | MAE (M EUR) | R² | Predicción (65M, 20 G+A) |
| :--- | :---: | :---: | :---: | :---: |
| Modelo base | 26 | 12.37 | 0.727 | 80.33 M EUR |
| Sin 4 outliers | 22 | 6.82 | 0.937 | 82.51 M EUR |

## Tecnologías utilizadas

- Python 3.12
- `pandas` y `numpy`
- `requests` y `python-dotenv`
- `kagglehub`

## Próximos pasos

- Ampliar el dataset incorporando más jugadores, otras ligas europeas (`ES1`, `IT1`, `L1`, `FR1`) y múltiples pares de años.
- Incorporar variables adicionales relevantes como la edad del jugador y los minutos jugados (o freciencia de goles y asistencias en minutos).
- Separar los datos en conjuntos de entrenamiento y prueba (Train/Test Split) para medir el error real fuera de muestra.
- Buscar otra manera de valorar jugadores con cualidades fuera de goles o asistencias, como mediocampistas defensivos, arqueros o laterales.