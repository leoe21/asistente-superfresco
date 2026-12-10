"""Crea la tabla producto en PostgreSQL y carga los 40 productos.

    python cargar_productos.py

La conexión se toma de DATABASE_URL, en el archivo .env.
"""
from pathlib import Path

import psycopg

from config import DATABASE_URL

if not DATABASE_URL:
    raise SystemExit("Falta DATABASE_URL en el archivo .env (ver README).")

sql = Path("datos/productos.sql").read_text(encoding="utf-8")

with psycopg.connect(DATABASE_URL) as conexion:   # al salir del bloque se guardan los cambios
    conexion.execute(sql)
    total = conexion.execute("SELECT COUNT(*) FROM producto").fetchone()[0]

print(f"Tabla producto creada con {total} productos.")
