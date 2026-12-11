import pandas as pd
from pathlib import Path

MAPA = {"fecha_venta": "fecha", "cant": "cantidad", "precio_unit": "precio"}

def parsear_fecha(s):
    s = s.astype(str).str.strip()
    out = pd.to_datetime(s, format="%Y-%m-%d", errors="coerce")
    for fmt in ("%d/%m/%Y", "%d-%m-%Y"):
        out = out.fillna(pd.to_datetime(s, format=fmt, errors="coerce"))
    return out

# 1. Consolidar
dfs = []
for f in sorted(Path("/content/ventas_sucias").glob("*.csv")):
    df = pd.read_csv(f, dtype=str)
    df.columns = [c.strip().lower() for c in df.columns]
    df = df.rename(columns=MAPA)
    df["archivo"] = f.name
    dfs.append(df)
df = pd.concat(dfs, ignore_index=True)
n0 = len(df)

# 2. Duplicados (por id de venta)
df = df.drop_duplicates(subset="id_venta")
n_dup = n0 - len(df)

# 3. Normalizar tipos y texto
df["fecha"] = parsear_fecha(df["fecha"])
df["producto"] = df["producto"].str.strip().str.lower().str.capitalize()
df["ciudad"] = df["ciudad"].str.strip().str.lower().str.capitalize()
df["precio"] = pd.to_numeric(
    df["precio"].str.replace("$", "", regex=False).str.replace(".", "", regex=False),
    errors="coerce")
df["cantidad"] = pd.to_numeric(df["cantidad"], errors="coerce")

# 4. Filas inválidas (se eliminan y se reportan, no se inventan datos)
invalidas = df[["fecha", "cantidad", "precio"]].isna().any(axis=1)
n_inv = int(invalidas.sum())
df = df[~invalidas].copy()

df["ingreso"] = df["cantidad"] * df["precio"]
df["mes"] = df["fecha"].dt.to_period("M").astype(str)

# 5. Exportar
df.to_csv("ventas_limpias.csv", index=False)
with pd.ExcelWriter("resumen_ventas.xlsx") as w:
    df.groupby("producto")["ingreso"].sum().sort_values(ascending=False).to_excel(w, sheet_name="por_producto")
    df.groupby("ciudad")["ingreso"].sum().sort_values(ascending=False).to_excel(w, sheet_name="por_ciudad")
    df.groupby("mes")["ingreso"].sum().to_excel(w, sheet_name="por_mes")

# 6. Reporte de calidad (para que el cliente pueda verificar)
print(f"Filas originales:        {n0}")
print(f"Duplicados eliminados:   {n_dup}")
print(f"Filas inválidas (sin cantidad/fecha/precio): {n_inv}")
print(f"Filas finales:           {len(df)}  (control: {n0 - n_dup - n_inv})")
print(f"Productos únicos:        {df['producto'].nunique()} (esperado: 8)")
print(f"Ingreso total:           ${df['ingreso'].sum():,.0f}")
