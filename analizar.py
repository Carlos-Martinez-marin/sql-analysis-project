"""Análisis local de eventos sintéticos mediante SQLite."""
import csv
import json
import sqlite3
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent


def crear_base(filas):
    conexion = sqlite3.connect(":memory:")
    conexion.row_factory = sqlite3.Row
    conexion.execute("CREATE TABLE eventos (id TEXT PRIMARY KEY, fecha_utc TEXT NOT NULL, cuenta TEXT NOT NULL, resultado TEXT NOT NULL CHECK(resultado IN ('exito','fallo')))")
    try:
        for fila in filas:
            datetime.strptime(fila["fecha_utc"], "%Y-%m-%dT%H:%M:%SZ")
            if not fila["id"].strip() or not fila["cuenta"].strip():
                raise ValueError("Identificador o cuenta vacíos")
            conexion.execute("INSERT INTO eventos VALUES (?, ?, ?, ?)",
                             tuple(fila[k] for k in ("id", "fecha_utc", "cuenta", "resultado")))
        conexion.commit()
    except Exception:
        conexion.close()
        raise
    return conexion


def candidatos(conexion):
    consulta = (BASE / "candidatos.sql").read_text(encoding="utf-8")
    return [dict(fila) for fila in conexion.execute(consulta)]


def main():
    with (BASE / "eventos.csv").open(encoding="utf-8", newline="") as archivo:
        filas = list(csv.DictReader(archivo))
    conexion = crear_base(filas)
    try:
        print(json.dumps(candidatos(conexion), ensure_ascii=False, indent=2))
    finally:
        conexion.close()


if __name__ == "__main__":
    main()
