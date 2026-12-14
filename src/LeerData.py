import pandas as pd

df1 = pd.read_csv("data/scorers.csv")
df2 = pd.read_csv("data/top_100_2025_2026.csv")

# print(df1.columns)
# print(df1["Goles"])
# print("")
# print(df2.columns)
# print(df2["Valor_Mercado_EUR"])

# print(df2.iloc[0]["Jugador"], df2.iloc[0]["Valor_Mercado_EUR"])
# print(len(df2))

TwiceTop10 = []


print(df1.columns)
print(df2.columns)

for i in range(len(df2)):
    for j in range(len(df2)):
        if df2.iloc[i]['name'] == df1.iloc[j]['name'] and int(df2.iloc[i]['year']) == int(df1.iloc[j]['year']) + 1:
            print("lerolero")