import csv
import sqlite3
import unittest

from analizar import BASE, candidatos, crear_base


class PruebasAnalisis(unittest.TestCase):
    def test_datos_incluidos(self):
        with (BASE / "eventos.csv").open(encoding="utf-8", newline="") as archivo:
            filas = list(csv.DictReader(archivo))
        conexion = crear_base(filas)
        try:
            self.assertEqual(len(filas), 20)
            self.assertEqual([(x["cuenta"], x["fallos"]) for x in candidatos(conexion)],
                             [("u02", 3), ("u03", 3)])
        finally:
            conexion.close()

    def test_limite_de_ventana(self):
        filas = [{"id": str(i), "fecha_utc": f"2026-01-05T08:{m}:00Z",
                  "cuenta": "u01", "resultado": "fallo"}
                 for i, m in enumerate(["13", "14", "15"])]
        conexion = crear_base(filas)
        try:
            self.assertEqual(candidatos(conexion), [])
        finally:
            conexion.close()

    def test_rechaza_duplicados(self):
        fila = {"id": "E1", "fecha_utc": "2026-01-05T08:00:00Z",
                "cuenta": "u01", "resultado": "exito"}
        with self.assertRaises(sqlite3.IntegrityError):
            crear_base([fila, fila])

    def test_rechaza_resultado_invalido(self):
        fila = {"id": "E1", "fecha_utc": "2026-01-05T08:00:00Z",
                "cuenta": "u01", "resultado": "desconocido"}
        with self.assertRaises(sqlite3.IntegrityError):
            crear_base([fila])


if __name__ == "__main__":
    unittest.main()
