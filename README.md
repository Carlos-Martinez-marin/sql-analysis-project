![Análisis de accesos SQL](cabecera.svg)

# Análisis SQL de eventos de acceso

Ejercicio defensivo sobre 20 eventos sintéticos en UTC. Una consulta SQLite agrupa fallos por cuenta en ventanas fijas de 15 minutos y devuelve los grupos con al menos tres fallos.

![Flujo de análisis SQL](flujo.svg)

## Resultado e interpretación

Los datos incluidos producen dos candidatos, u02 y u03, con tres fallos cada uno. Una coincidencia requiere revisar contexto. Una secuencia repartida entre dos cuartos de hora puede quedar fuera del filtro.

## Reproducir

Python 3 incluye el módulo SQLite utilizado aquí.

~~~sh
python analizar.py
python -m unittest -v
~~~

| Archivo | Función |
|---|---|
| [eventos.csv](eventos.csv) | Datos sintéticos en UTC |
| [candidatos.sql](candidatos.sql) | Consulta de agrupación temporal |
| [analizar.py](analizar.py) | Validación de filas y carga en memoria |
| [test_analizar.py](test_analizar.py) | Pruebas de resultados y límites |

Power BI y Excel exploran el mismo conjunto sintético desde la visualización. El ejercicio se preparó con asistencia de IA y se valida con pruebas locales.

