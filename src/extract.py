import os
import csv
import requests

from dotenv import load_dotenv

# Cargar variables del .env
load_dotenv()

# Sacar API Key
API_TOKEN = os.getenv("FOOTBALL_DATA_TOKEN")

if not API_TOKEN:
    raise ValueError("No se encontro FOOTBALL_DATA_TOKEN en .env")

url = "https://api.football-data.org/v4/competitions/PL/scorers"

headers = {
    "X-Auth-Token": API_TOKEN
}

params = {
    "season": 2025,
    "limit": 75
}

response = requests.get(
    url,
    headers=headers,
    params=params,
    timeout=30
)

print("Status code:", response.status_code)

response.raise_for_status()

data = response.json()

# Crear carpeta data en la raiz del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# Ruta del CSV
csv_path = os.path.join(DATA_DIR, "scorers.csv")

# Guardar datos
with open(csv_path, mode="w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    # Encabezados
    writer.writerow([
        "Jugador",
        "Equipo",
        "Goles",
        "Asistencias"
    ])

    # Filas
    for scorer in data["scorers"]:

        player = scorer["player"]
        team = scorer["team"]

        writer.writerow([
            player["name"],
            team["name"],
            scorer.get("goals"),
            scorer.get("assists")
        ])

print(f"\nDatos guardados exitosamente en: {csv_path}")
