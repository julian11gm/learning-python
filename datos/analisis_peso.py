from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Cargar el Excel buscando siempre en la misma carpeta que este script
ruta_excel = Path(__file__).resolve().parent / "Julian2026 18 de diciembre .xlsx"
df = pd.read_excel(ruta_excel, sheet_name="PESO")

# Asegurar que Fecha sea tipo fecha y ordenar cronológicamente si hiciera falta
df["Fecha"] = pd.to_datetime(df["Fecha"])
df = df.dropna(subset=["Fecha"]).sort_values("Fecha").reset_index(drop=True)

# Si necesitas comprobar los nombres exactos de tus columnas, descomenta la siguiente línea:
# print("Columnas disponibles:", df.columns.tolist())

# Cambia "Notas" por el nombre exacto de tu columna de notas en Excel
COL_NOTA = "Notas"

# 1. Panorama
print("=== 1. PANORAMA ===")
print(f"Total de filas: {df.shape[0]}")
print(f"Registros con peso: {df['Peso'].count()}")
print(f"Primera fecha: {df['Fecha'].iloc[0].date()}")
print(f"Última fecha: {df['Fecha'].iloc[-1].date()}")

# 2. El viaje
primer_peso = df["Peso"].iloc[0]
ultimo_peso = df["Peso"].iloc[-1]
cambio_total = round(ultimo_peso - primer_peso, 2)

print("\n=== 2. EL VIAJE ===")
print(f"Primer peso: {primer_peso}")
print(f"Último peso: {ultimo_peso}")
print(f"Cambio total: {cambio_total:+.2f}")

# 3. Extremos
idx_max = df["Peso"].idxmax()
idx_min = df["Peso"].idxmin()
fila_max = df.loc[idx_max]
fila_min = df.loc[idx_min]

print("\n=== 3. EXTREMOS ===")
print(f"Máximo: {fila_max['Peso']} el {fila_max['Fecha'].date()}")
print(f"Mínimo: {fila_min['Peso']} el {fila_min['Fecha'].date()}")

# 4. Las revisiones
revisiones = df[df[COL_NOTA].notna()]

print("\n=== 4. REVISIONES ===")
print(revisiones[["Fecha", "Peso", COL_NOTA]])
print(f"Total de revisiones: {len(revisiones)}")

# 5. Antes y después del inicio del volumen (2026-10-25)
antes = df[df["Fecha"] < "2026-10-25"]
despues = df[df["Fecha"] >= "2026-10-25"]

print("\n=== 5. ANTES Y DESPUÉS ===")
print(f"Promedio antes del 2026-10-25: {antes['Peso'].mean():.2f}")
print(f"Promedio desde el 2026-10-25: {despues['Peso'].mean():.2f}")

# 6. La gráfica
df["Promedio_7d"] = df["Peso"].rolling(7).mean()

plt.figure(figsize=(10, 5))
plt.plot(df["Fecha"], df["Peso"], label="Diario", alpha=0.6, marker="o", markersize=3)
plt.plot(df["Fecha"], df["Promedio_7d"], label="Promedio móvil 7 días", linewidth=2.5)
plt.title("Evolución de peso: diario vs promedio móvil (7 días)")
plt.xlabel("Fecha")
plt.ylabel("Peso")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.show()