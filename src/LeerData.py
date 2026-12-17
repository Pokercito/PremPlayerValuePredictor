import pandas as pd

df1 = pd.read_csv("data/scorers_PL_2025.csv")
df2 = pd.read_csv("data/top_100_2024_2025.csv")

# print(df1.columns)
# print(df1["Goles"])
# print("")
# print(df2.columns)
# print(df2["Valor_Mercado_EUR"])

# print(df2.iloc[0]["Jugador"], df2.iloc[0]["Valor_Mercado_EUR"])
# print(len(df2))

TwiceTop100 = []


print(df1.columns)
print(df2.columns)

for i in range(len(df2)):
    for j in range(len(df2)):
        if df2.iloc[i]["name"] == df2.iloc[j]["name"] and df2.iloc[i]["year"] + 1 == df2.iloc[j]["year"]:
            print(df2.iloc[i]["name"], df2.iloc[i]["market_value_in_eur"], df2.iloc[j]["market_value_in_eur"])
            print(df2.iloc[i]["year"], df2.iloc[j]["year"])
            TwiceTop100.append([df2.iloc[i]["name"], df2.iloc[i]["position"], df2.iloc[i]["sub_position"], df2.iloc[i]["market_value_in_eur"], df2.iloc[j]["market_value_in_eur"]])

print("///////////////////////////////////////////")

for i in range(len(df1)):
    for j in range(len(TwiceTop100)):
        if df1.iloc[i]["Jugador"] == TwiceTop100[j][0] and (TwiceTop100[j][1] == "Attack" or TwiceTop100[j][2] == "Attacking Midfield"):
            print(df1.iloc[i]["Jugador"], TwiceTop100[j][1], TwiceTop100[j][3], df1.iloc[i]["Goles"], df1.iloc[i]["Asistencias"], TwiceTop100[j][4])


print("/////////////////////////////////////////////////////////////////////////")

# for i in TwiceTop100:
#     print(i)




datos_finales = []

for i in range(len(df1)):
    for j in range(len(TwiceTop100)):
        if df1.iloc[i]["Jugador"] == TwiceTop100[j][0] and (TwiceTop100[j][1] == "Attack" or TwiceTop100[j][2] == "Attacking Midfield"): #Solo jugadores de ataque y mediocampistas ofensivos
            
            ga_2025 = df1.iloc[i]["Goles"] + df1.iloc[i]["Asistencias"] #Goles mas asistencias sumadas
            
            datos_finales.append({
                "Jugador": df1.iloc[i]["Jugador"],
                "Valor_2024": TwiceTop100[j][3],
                "GA_2025": ga_2025,
                "Valor_2025": TwiceTop100[j][4]
            })

df_modelo = pd.DataFrame(datos_finales)
df_modelo.to_csv("data/dataset_modelo.csv", index=False, encoding="utf-8-sig")

print(f"CSV guardado correctamente con {len(df_modelo)} jugadores.")