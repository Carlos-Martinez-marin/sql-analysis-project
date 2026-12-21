![Análisis de accesos SQL](cabecera.svg)

# Análisis SQL de eventos de acceso

Ejercicio defensivo con 20 eventos sintéticos en UTC. Una consulta identifica cuentas con al menos tres fallos en una ventana fija de 15 minutos.

## Ejecutar

Requiere Python 3 y su módulo estándar SQLite.

~~~sh
python analizar.py
python -m unittest -v
~~~

El conjunto incluido produce dos candidatos, `u02` y `u03`, con tres fallos cada uno.

## Archivos

| Archivo | Contenido |
|---|---|
| [eventos.csv](eventos.csv) | Datos sintéticos |
| [candidatos.sql](candidatos.sql) | Consulta de agrupación temporal |
| [analizar.py](analizar.py) | Carga y ejecución en memoria |
| [test_analizar.py](test_analizar.py) | Pruebas de resultados y límites |

## Interpretación

Las ventanas están alineadas a los cuartos de hora. Tres fallos repartidos entre dos ventanas no activan la regla. Un candidato requiere revisar contexto y puede tener una explicación legítima.

El ejercicio se preparó con asistencia de IA y se valida con pruebas locales.
