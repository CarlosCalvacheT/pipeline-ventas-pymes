# Pipeline de limpieza y análisis de ventas para pequeños negocios

Pipeline en Python que toma archivos de ventas mensuales con formatos inconsistentes, los consolida, los limpia y genera un resumen en Excel listo para analizar en un dashboard.

## El problema

Muchos negocios pequeños llevan sus ventas en archivos distintos cada mes, con problemas como:

- Columnas con nombres diferentes entre archivos (`Fecha`, `fecha_venta`, `FECHA`)
- Fechas en varios formatos (`2026-01-15`, `15/02/2026`, `15-03-2026`)
- Precios guardados como texto (`$12.500`)
- Nombres de producto inconsistentes (`Arroz 1kg`, `ARROZ 1KG`, ` arroz 1kg `)
- Cantidades vacías y registros duplicados

Consolidar esto a mano en Excel toma horas y es propenso a errores.

## La solución

El pipeline:

1. Lee todos los CSV de la carpeta `ventas_sucias/`
2. Unifica los nombres de columnas
3. Elimina duplicados por `id_venta`
4. Normaliza fechas, precios y texto
5. Descarta filas sin fecha, cantidad o precio (y las cuenta, no inventa datos)
6. Exporta `ventas_limpias.csv` y `resumen_ventas.xlsx` (ingresos por producto, ciudad y mes)
7. Imprime un reporte de calidad para verificar el resultado

## Resultado

Reporte de calidad de la última ejecución:

```
Filas originales:        930
Duplicados eliminados:   30
Filas inválidas:         147
Filas finales:           753
Productos únicos:        8
```

Dashboard construido sobre los datos limpios: **https://public.tableau.com/views/VentasQ12026/VentasQ12026Pymes?:language=es-ES&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link**

![Dashboard](capturas/Ventas Q1 2026 _ Pymes.png)

## Cómo ejecutarlo

```bash
git clone https://github.com/[tu-usuario]/pipeline-ventas-pymes.git
cd pipeline-ventas-pymes
pip install -r requirements.txt

python generar_datos.py        # crea datos de ejemplo con errores típicos
python limpiar_consolidar.py   # limpia, consolida y genera los reportes
```

Para usarlo con datos reales, reemplaza los CSV de `ventas_sucias/` y ajusta el diccionario `MAPA` de `limpiar_consolidar.py` con los nombres de columnas de tu negocio.

## Estructura

```
├── generar_datos.py          # genera datos de ejemplo
├── limpiar_consolidar.py     # pipeline de limpieza
├── requirements.txt
├── capturas/                 # imágenes del dashboard
└── README.md
```

## Tecnologías

Python · pandas · openpyxl · Tableau Public

## Nota

Los datos son sintéticos y fueron generados para este ejemplo. No corresponden a ningún negocio real.

## ¿Necesitas algo parecido?

Hago limpieza, automatización de reportes y dashboards para pequeños negocios.
Contacto: carloscalvacheclaseupb@gmail.com
