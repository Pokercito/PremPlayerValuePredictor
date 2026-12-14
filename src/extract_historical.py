import os
import pandas as pd
import kagglehub

# Descargar (o usar cache local) del dataset de Transfermarkt
dataset_path = kagglehub.dataset_download("davidcariboo/player-scores")

# Cargar los archivos
values = pd.read_csv(os.path.join(dataset_path, "player_valuations.csv"))
players = pd.read_csv(os.path.join(dataset_path, "players.csv"))

# Convertir fechas y extraer anio
values["date"] = pd.to_datetime(values["date"])
values["year"] = values["date"].dt.year
values = values.sort_values("date")

# Ultima valoracion de cada jugador en cada anio
yearly_values = (
    values.groupby(["year", "player_id"], as_index=False)
    .tail(1)
)

# Evitar colision de nombres si 'current_club_name' ya existe en values
if "current_club_name" in yearly_values.columns:
    yearly_values = yearly_values.drop(columns=["current_club_name"])

# Agregar info de jugadores (incluyendo current_club_name)
players_info = players[
    ["player_id", "name", "position", "sub_position", "current_club_name"]
]

yearly_values = yearly_values.merge(
    players_info,
    on="player_id",
    how="left"
)

# Ordenar por valor de mercado dentro de cada anio
yearly_values = yearly_values.sort_values(
    ["year", "market_value_in_eur"],
    ascending=[True, False]
)

# Top 100 por anio
top_100 = yearly_values.groupby("year").head(100).copy()
top_100["ranking"] = top_100.groupby("year").cumcount() + 1

top_100 = top_100[
    [
        "year",
        "ranking",
        "name",
        "position",
        "sub_position",
        "current_club_name",
        "market_value_in_eur",
        "date"
    ]
]

# Guardar CSV
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

csv_path = os.path.join(DATA_DIR, "top_100_by_year.csv")
top_100.to_csv(csv_path, index=False, encoding="utf-8-sig")

print("Datos historicos guardados correctamente.")
print("Total de registros:", len(top_100))
print("Anios disponibles:", sorted(top_100["year"].unique()))
print("Archivo:", csv_path)

# Mostrar ejemplo
year = 2023
print(f"\nTOP 100 - {year}")
print(
    top_100[top_100["year"] == year][
        ["ranking", "name", "current_club_name", "market_value_in_eur"]
    ].to_string(index=False)
)