"""Valor diario de la UF, desde las tablas anuales que publica el SII.

Fuente: https://www.sii.cl/valores_y_fechas/uf/ufAAAA.htm (una página por año,
pública). Se usa para llevar a UF los montos que el F2890 trae solo en pesos,
con la UF de la fecha de escritura.

Solo usa la biblioteca estándar.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path

URL = "https://www.sii.cl/valores_y_fechas/uf/uf{anio}.htm"
MESES = [
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
]
_BLOQUE = re.compile(r"id=['\"]mes_([a-z]+)['\"](.*?)(?=<div class=['\"]meses['\"]|\Z)", re.S)
_DIA = re.compile(r"<strong>(\d{1,2})</strong>\s*</th>\s*<td[^>]*>\s*([\d.]+,\d+)\s*</td>")


class FormatoInesperado(ValueError):
    """La página de UF del SII cambió de estructura."""


def interpretar(html: str, anio: int) -> dict[date, float]:
    valores: dict[date, float] = {}
    for mes, bloque in _BLOQUE.findall(html):
        if mes not in MESES:
            continue  # el bloque "mes_all" repite el año completo con otra forma
        for dia, valor in _DIA.findall(bloque):
            try:
                fecha = date(anio, MESES.index(mes) + 1, int(dia))
            except ValueError:
                continue
            valores[fecha] = float(valor.replace(".", "").replace(",", "."))
    if not valores:
        raise FormatoInesperado(f"No se encontró ningún valor de UF para {anio}")
    return valores


def descargar(anios: list[int], destino: Path) -> int:
    """Baja las tablas de los años pedidos y las guarda en un CSV (fecha, uf)."""
    valores: dict[date, float] = {}
    for anio in anios:
        with urllib.request.urlopen(URL.format(anio=anio), timeout=60) as respuesta:
            valores.update(interpretar(respuesta.read().decode("utf-8", errors="replace"), anio))
    destino.parent.mkdir(parents=True, exist_ok=True)
    with destino.open("w", newline="", encoding="utf-8") as salida:
        escritor = csv.writer(salida)
        escritor.writerow(["fecha", "uf"])
        for fecha in sorted(valores):
            escritor.writerow([fecha.isoformat(), f"{valores[fecha]:.2f}"])
    return len(valores)


def cargar(ruta: Path) -> dict[date, float]:
    with ruta.open(encoding="utf-8") as entrada:
        return {date.fromisoformat(f["fecha"]): float(f["uf"]) for f in csv.DictReader(entrada)}


if __name__ == "__main__":
    analizador = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    analizador.add_argument("--desde", type=int, required=True)
    analizador.add_argument("--hasta", type=int, required=True)
    analizador.add_argument("--destino", type=Path, required=True)
    opciones = analizador.parse_args()
    print(descargar(list(range(opciones.desde, opciones.hasta + 1)), opciones.destino), "valores guardados")
    sys.exit(0)
