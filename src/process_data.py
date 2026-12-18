import pandas as pd
import numpy as np

# 1. Cargar el CSV
df = pd.read_csv("data/dataset_modelo.csv")

x1 = df["Valor_2024"].values / 1_000_000 #Pasar a millones de euros para que la formula se vea mas limpia
x2 = df["GA_2025"].values
y = df["Valor_2025"].values / 1_000_000

# Armar la matriz X, la cual tiene una columna de 1s, una de los valores de mercado en 2024, y otra de valores de mercado de 2025
unos = np.ones(len(df))
X = np.column_stack([unos, x1, x2])


#Calculmaos coeficientes de la ecuacion normal y = b0 + b1*x1 + b2*x2 mediante matrices: beta = (X^T * X)^-1 * X^T * y
beta = np.linalg.inv(X.T @ X) @ X.T @ y

b0, b1, b2 = beta
print("=== FORMULA OBTENIDA ===")
print(f"Valor_2025 (M) = {b0:.2f} + ({b1:.3f} * Valor_2024_M) + ({b2:.3f} * GA_2025)\n")

# 4. Calcular predicciones y metricas (MAE y R^2)
y_hat = X @ beta

e = y - y_hat
d = y - np.mean(y)

mae = np.mean(np.abs(e))
r2 = 1 - ((e.T @ e) / (d.T @ d))

print(f"MAE (Error promedio): {mae:.2f} millones de EUR")
print(f"R^2: {r2:.3f}\n")

# 5. Comparar real vs predicho
df["Real_2025_M"] = y
df["Predicho_2025_M"] = np.round(y_hat, 2)
df["Error_M"] = np.round(y - y_hat, 2)

print(df[["Jugador", "Real_2025_M", "Predicho_2025_M", "Error_M"]].to_string(index=False))

# 6. Ejemplo de prediccion para un jugador nuevo (ej: vale 80M y hace 20 G+A)
valor_actual = 65
ga_esperados = 20
prediccion = b0 + (b1 * valor_actual) + (b2 * ga_esperados)
print(f"\nPrediccion para jugador de {valor_actual}M con {ga_esperados} G+A: {prediccion:.2f} M EUR")