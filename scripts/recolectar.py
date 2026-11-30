"""
Lo ejecuta GitHub Actions cada 4 horas.
Pide los sismos de las últimas 48 horas y agrega solo los nuevos a data/sismos.csv.
La ventana es mucho mayor que el intervalo (4 h) para recuperar sismos si GitHub
omite o retrasa ejecuciones, o si el EMSC publica un sismo con horas de retraso.

Uso manual (opcional):
    python scripts/recolectar.py          -> últimas 48 horas
    python scripts/recolectar.py 120      -> últimas 120 horas (para rellenar huecos)
"""
import sys
from datetime import datetime, timedelta, timezone

from comun import consultar_emsc, guardar_csv, leer_csv

horas = int(sys.argv[1]) if len(sys.argv) > 1 else 48
fin = datetime.now(timezone.utc).replace(tzinfo=None)
inicio = fin - timedelta(hours=horas)

filas = consultar_emsc(inicio, fin)
nuevos, total = guardar_csv(leer_csv(), filas)

print(f"Ventana: {inicio:%Y-%m-%d %H:%M} a {fin:%Y-%m-%d %H:%M} UTC")
print(f"Sismos en la ventana: {len(filas)} | nuevos: {nuevos} | total en el CSV: {total}")
