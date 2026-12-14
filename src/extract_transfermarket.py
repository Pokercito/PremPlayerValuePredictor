
import os
import csv
import requests

from dotenv import load_dotenv

# Cargar variables del .env
load_dotenv()

# Obtener API Key
API_KEY = os.getenv("APISH_KEY")

if not API_KEY:
    raise ValueError("No se encontro APISH_KEY en .env")

url = "https://api.api.sh/transfermarkt/v1/market-value-ranking"

headers = {
    "x-api-key": API_KEY
}

players = []

# Obtener las primeras 100 posiciones
for page in [1, 2, 3, 4, 5]:

    params = {
        "page": page
    }

    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=30
    )

    print(f"Status code (pagina {page}):", response.status_code)

    response.raise_for_status()

    data = response.json()

    if data.get("success") is False:
        raise ValueError(f"Error de API: {data}")

    players.extend(data["players"])

    if len(players) >= 100:
        break

# Conservar solamente los primeros 100
players = players[:100]

# Obtener raiz del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Crear carpeta data
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# Ruta del CSV
csv_path = os.path.join(DATA_DIR, "top_100_market_values.csv")

# Guardar CSV
with open(csv_path, mode="w", newline="", encoding="utf-8-sig") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Ranking",
        "Jugador",
        "Posicion",
        "Edad",
        "Nacionalidades",
        "Equipo",
        "Valor_Mercado_EUR",
        "Valor_Mercado_Texto",
        "URL"
    ])

    for player in players:

        writer.writerow([
            player.get("rank"),
            player.get("player"),
            player.get("position"),
            player.get("age"),
            ", ".join(player.get("nationalities", [])),
            player.get("club"),
            player.get("market_value"),
            player.get("market_value_text"),
            player.get("url")
        ])

print(f"\nSe guardaron {len(players)} jugadores.")
print(f"Archivo: {csv_path}")

# Mostrar resultados
for player in players:
    print("----------------------------")
    print("Jugador:", player.get("player"))
    print("Equipo:", player.get("club"))
    print("Valor:", player.get("market_value_text"))
