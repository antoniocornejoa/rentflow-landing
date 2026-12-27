"""Cruce de transferencias (F2890) con el Detalle Catastral de una comuna.

Responde la pregunta de la Etapa 0: de las ventas registradas, ¿cuántas se
pueden asociar a una vivienda con superficie y año, y a qué UF/m² se vendieron?

Cada operación candidata se clasifica según los roles que incluye:
  vivienda            una sola vivienda (destino H con construcción); puede
                      incluir estacionamientos y bodegas
  vivienda_posterior  igual, pero la construcción es posterior a la venta: se
                      vendió como sitio o en verde, no sirve para UF/m²
  varias_viviendas    dos o más viviendas en la misma operación
  sitio               sitio eriazo o habitacional sin construcción
  agricola            incluye un rol de la serie agrícola
  otro_destino        comercio, oficina, industria, etc.
  catastro_parcial    falta alguno de los roles en el catastro
  sin_catastro        no se encontró ningún rol

El catastro es una foto del semestre de descarga. Una propiedad vendida hace
años puede haber cambiado desde entonces; solo se detecta el caso en que el año
de construcción es posterior a la venta.

Solo usa la biblioteca estándar.
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from tasador.ingesta import catastro as cat
from tasador.ingesta import f2890, uf as uf_sii

VIVIENDA = "vivienda"
VIVIENDA_POSTERIOR = "vivienda_posterior"
VARIAS_VIVIENDAS = "varias_viviendas"
SITIO = "sitio"
AGRICOLA = "agricola"
OTRO_DESTINO = "otro_destino"
CATASTRO_PARCIAL = "catastro_parcial"
SIN_CATASTRO = "sin_catastro"

ACCESORIOS = {"Z", "L"}  # estacionamiento, bodega


@dataclass(frozen=True)
class Venta:
    """Una operación clasificada como venta de una vivienda."""

    operacion: f2890.Operacion
    vivienda: cat.Predio
    accesorios: int
    monto_uf: float | None

    @property
    def uf_m2(self) -> float | None:
        if self.monto_uf is None:
            return None
        return self.monto_uf / self.vivienda.superficie_construida


def clasificar(operacion: f2890.Operacion, predios: dict[tuple[str, str], cat.Predio]) -> tuple[str, cat.Predio | None]:
    hallados = [predios[(operacion.manzana, p)] for p in operacion.predios if (operacion.manzana, p) in predios]
    if not hallados:
        return SIN_CATASTRO, None
    if len(hallados) < len(operacion.predios):
        return CATASTRO_PARCIAL, None
    if any(p.serie == "A" for p in hallados):
        return AGRICOLA, None
    viviendas = [p for p in hallados if p.destino == "H" and p.superficie_construida > 0]
    resto = [p for p in hallados if p not in viviendas]
    if len(viviendas) >= 2:
        return VARIAS_VIVIENDAS, None
    if len(viviendas) == 1 and all(p.destino in ACCESORIOS for p in resto):
        vivienda = viviendas[0]
        if vivienda.anio_construccion and vivienda.anio_construccion > operacion.fecha_escritura.year:
            return VIVIENDA_POSTERIOR, vivienda
        return VIVIENDA, vivienda
    if all(p.destino in {"W", "H"} for p in hallados) and not viviendas:
        return SITIO, None
    return OTRO_DESTINO, None


def monto_en_uf(operacion: f2890.Operacion, uf: dict[date, float]) -> float | None:
    """UF declarada; si solo hay pesos, se convierte con la UF de la escritura."""
    if operacion.monto_uf is not None:
        return operacion.monto_uf
    valor = uf.get(operacion.fecha_escritura)
    if operacion.monto_pesos is None or valor is None:
        return None
    return operacion.monto_pesos / valor


def _percentiles(valores: list[float]) -> dict | None:
    if len(valores) < 5:
        return None
    cortes = statistics.quantiles(valores, n=20, method="inclusive")
    return {
        "n": len(valores),
        "p10": round(cortes[1], 1), "p25": round(cortes[4], 1), "mediana": round(cortes[9], 1),
        "p75": round(cortes[14], 1), "p90": round(cortes[17], 1),
    }


def cruzar(
    transferencias: list[f2890.Transferencia], predios: dict[tuple[str, str], cat.Predio], uf: dict[date, float]
) -> tuple[dict, list[Venta]]:
    validas = [t for t in transferencias if t.estado == f2890.VALIDA]
    con_rol = sum((t.manzana, t.predio) in predios for t in validas)
    operaciones = f2890.agrupar_operaciones(validas)

    clases: Counter = Counter()
    ventas: list[Venta] = []
    for operacion in operaciones:
        clase, vivienda = clasificar(operacion, predios)
        clases[clase] += 1
        if clase == VIVIENDA:
            ventas.append(Venta(operacion, vivienda, len(operacion.predios) - 1, monto_en_uf(operacion, uf)))

    con_uf = [v for v in ventas if v.uf_m2 is not None]
    por_anio = {}
    for anio in sorted({v.operacion.fecha_escritura.year for v in con_uf}):
        por_anio[anio] = _percentiles([v.uf_m2 for v in con_uf if v.operacion.fecha_escritura.year == anio])

    informe = {
        "transferencias": len(transferencias),
        "transferencias_validas": len(validas),
        "validas_con_rol_en_catastro": con_rol,
        "operaciones": len(operaciones),
        "operaciones_por_clase": dict(clases.most_common()),
        "ventas_de_vivienda": len(ventas),
        "ventas_de_vivienda_sin_uf": len(ventas) - len(con_uf),
        "uf_m2": _percentiles([v.uf_m2 for v in con_uf]),
        "uf_total": _percentiles([v.monto_uf for v in con_uf]),
        "superficie_construida_m2": _percentiles([float(v.vivienda.superficie_construida) for v in ventas]),
        "uf_m2_por_anio": por_anio,
    }
    return informe, ventas


def _principal() -> int:
    analizador = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    analizador.add_argument("--f2890", type=Path, required=True)
    analizador.add_argument("--corte", type=date.fromisoformat, required=True)
    analizador.add_argument("--catastro", type=Path, required=True)
    analizador.add_argument("--comuna", required=True, help="Nombre como viene en el F2890")
    analizador.add_argument("--desde", type=date.fromisoformat, default=date(2019, 1, 1))
    analizador.add_argument("--uf", type=Path, help="CSV generado por tasador.ingesta.uf")
    opciones = analizador.parse_args()

    catastro = cat.leer_zip(opciones.catastro)
    comuna = opciones.comuna.strip().upper()
    transferencias = [
        t for t in f2890.leer_zip(opciones.f2890, opciones.corte)
        if t.comuna == comuna and t.fecha_escritura is not None and t.fecha_escritura >= opciones.desde
    ]
    uf = uf_sii.cargar(opciones.uf) if opciones.uf else {}
    informe, _ = cruzar(transferencias, catastro.predios, uf)
    informe = {
        "comuna": comuna,
        "catastro": f"{catastro.comuna_sii} {catastro.anio}-{catastro.semestre}",
        "roles_en_catastro": len(catastro.predios),
        "desde": opciones.desde.isoformat(),
        **informe,
    }
    print(json.dumps(informe, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(_principal())
