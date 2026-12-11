!pip install pandas openpyxl

import random
import pandas as pd
from pathlib import Path

random.seed(42)

productos = {"Arroz 1kg": 4200, "Aceite 1L": 12500, "Huevos x30": 18000,
             "Leche 1L": 4300, "Café 500g": 16500, "Azúcar 1kg": 4600,
             "Pan tajado": 5200, "Gaseosa 1.5L": 6800}
ciudades = ["Itagüí", "Medellín", "Envigado", "Sabaneta"]

esquemas = {
    1: ["id_venta", "Fecha", "Producto", "Cantidad", "Precio", "Ciudad"],
    2: ["id_venta", "fecha_venta", "producto", "cant", "precio_unit", "ciudad"],
    3: ["id_venta", "FECHA", "PRODUCTO", "CANTIDAD", "PRECIO", "CIUDAD"],
}
formatos = {1: "%Y-%m-%d", 2: "%d/%m/%Y", 3: "%d-%m-%Y"}

out = Path("ventas_sucias")
out.mkdir(exist_ok=True)

for mes, cols in esquemas.items():
    filas = []
    for i in range(300):
        p = random.choice(list(productos))
        fecha = pd.Timestamp(2026, mes, random.randint(1, 28))
        precio = productos[p]
        precio_txt = f"${precio:,}".replace(",", ".") if mes == 2 else precio
        nombre = random.choice([p, p.lower(), p.upper(), f" {p} "])
        cant = random.choice([1, 2, 3, 5, 10, None])
        filas.append([f"{mes}{i:04d}", fecha.strftime(formatos[mes]), nombre,
                      cant, precio_txt, random.choice(ciudades)])
    filas += filas[:10]  # duplicados exactos
    pd.DataFrame(filas, columns=cols).to_csv(out / f"ventas_mes{mes}.csv", index=False)

print("Archivos generados en ventas_sucias/")
