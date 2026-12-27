"""Conector de transferencias de bienes raíces del SII (formulario F2890).

Fuente: archivo público enlazado desde la sección 5 de
https://www.sii.cl/destacados/transparencia/index.html. Se descarga sin
login. Trae precios efectivos de transferencia por rol (comuna, manzana,
predio), sin atributos de la propiedad y sin datos de comprador o vendedor.

Lo que este módulo hace:
  - encuentra el enlace vigente (el nombre del archivo cambia con cada corte),
  - guarda cada descarga con su fecha de corte y su huella SHA-256,
  - lee las filas y marca las que no sirven para valorizar,
  - agrupa en una operación las filas que parecen una misma venta conjunta.

Lo que no hace todavía (requiere otros insumos):
  - convertir montos en pesos a UF de la fecha de escritura (serie de UF),
  - distinguir vivienda de estacionamiento o bodega (Detalle Catastral),
  - descartar actos que no son compraventas de mercado (el archivo no trae
    la naturaleza del acto).

Solo usa la biblioteca estándar.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import sys
import urllib.parse
import urllib.request
import zipfile
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Iterable, Iterator

PAGINA_TRANSPARENCIA = "https://www.sii.cl/destacados/transparencia/index.html"
CABECERA = [
    "COMUNA",
    "MANZANA",
    "PREDIO",
    "FECHA_INSCRIPCION",
    "FECHA_ESCRITURA",
    "MONTO_PESOS",
    "MONTO_UF",
]
# El archivo tiene cobertura real desde 1998; antes hay solo filas sueltas.
FECHA_MINIMA = date(1990, 1, 1)

_ENLACE = re.compile(r"""["']([^"']*F2890_(\d{2})-(\d{2})-(\d{4})\.zip)["']""")

VALIDA = "valida"
SIN_MONTO = "sin_monto"
FECHA_INVALIDA = "fecha_invalida"
FECHAS_INCOHERENTES = "fechas_incoherentes"


class FormatoInesperado(ValueError):
    """El archivo no tiene la estructura conocida; no se debe cargar a ciegas."""


@dataclass(frozen=True)
class Transferencia:
    comuna: str
    manzana: str
    predio: str
    fecha_inscripcion: date | None
    fecha_escritura: date | None
    monto_pesos: int | None
    monto_uf: float | None
    estado: str

    @property
    def rol(self) -> str:
        return f"{self.manzana}-{self.predio}"


@dataclass(frozen=True)
class Operacion:
    """Filas que comparten comuna, manzana, fecha de escritura y monto exacto.

    Es una operación *candidata*: lo más probable es que sea una venta conjunta
    (vivienda con estacionamiento y bodega, o varios lotes) con el monto total
    repetido en cada rol. Dos unidades distintas del mismo edificio vendidas el
    mismo día al mismo precio también caen aquí; separarlas requiere el destino
    de cada rol, que viene en el Detalle Catastral.
    """

    comuna: str
    manzana: str
    fecha_escritura: date
    monto_pesos: int | None
    monto_uf: float | None
    predios: tuple[str, ...]

    @property
    def es_conjunta(self) -> bool:
        return len(self.predios) > 1


def encontrar_enlace(html: str, base: str = PAGINA_TRANSPARENCIA) -> tuple[str, date]:
    """Devuelve la URL absoluta del archivo vigente y su fecha de corte."""
    hallados = {
        (urllib.parse.urljoin(base, ruta), date(int(anio), int(mes), int(dia)))
        for ruta, dia, mes, anio in _ENLACE.findall(html)
    }
    if not hallados:
        raise FormatoInesperado("La página no enlaza ningún archivo F2890_dd-mm-aaaa.zip")
    return max(hallados, key=lambda par: par[1])


def descargar(destino: Path, tiempo_espera: int = 300) -> dict:
    """Descarga el corte vigente a `destino` y escribe un registro de la captura.

    No vuelve a descargar un corte que ya está guardado.
    """
    destino.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(PAGINA_TRANSPARENCIA, timeout=60) as respuesta:
        html = respuesta.read().decode("latin-1", errors="replace")
    url, corte = encontrar_enlace(html)
    archivo = destino / f"f2890_{corte.isoformat()}.zip"
    registro = destino / f"f2890_{corte.isoformat()}.json"
    if archivo.exists() and registro.exists():
        return json.loads(registro.read_text(encoding="utf-8"))

    huella = hashlib.sha256()
    parcial = archivo.with_suffix(".zip.parcial")
    with urllib.request.urlopen(url, timeout=tiempo_espera) as respuesta, parcial.open("wb") as salida:
        while bloque := respuesta.read(1 << 20):
            huella.update(bloque)
            salida.write(bloque)
    parcial.rename(archivo)

    captura = {
        "fuente": "sii_f2890",
        "url": url,
        "fecha_corte": corte.isoformat(),
        "fecha_captura": date.today().isoformat(),
        "archivo": archivo.name,
        "bytes": archivo.stat().st_size,
        "sha256": huella.hexdigest(),
    }
    registro.write_text(json.dumps(captura, indent=2) + "\n", encoding="utf-8")
    return captura


def _fecha(texto: str) -> date | None:
    if len(texto) != 8 or not texto.isdigit():
        return None
    try:
        return date(int(texto[:4]), int(texto[4:6]), int(texto[6:]))
    except ValueError:
        return None


def _monto(texto: str) -> float | None:
    if not texto:
        return None
    try:
        valor = float(texto)
    except ValueError:
        return None
    return valor if valor > 0 else None


def interpretar(campos: list[str], corte: date) -> Transferencia:
    """Convierte una fila ya separada en una transferencia con su estado."""
    comuna, manzana, predio, inscripcion, escritura, pesos, uf = campos
    fecha_inscripcion = _fecha(inscripcion)
    fecha_escritura = _fecha(escritura)
    monto_pesos = _monto(pesos)
    monto_uf = _monto(uf)

    if fecha_escritura is None or not FECHA_MINIMA <= fecha_escritura <= corte:
        estado = FECHA_INVALIDA
    elif fecha_inscripcion is None or not FECHA_MINIMA <= fecha_inscripcion <= corte:
        estado = FECHA_INVALIDA
    elif fecha_escritura > fecha_inscripcion:
        # Una escritura no puede ser posterior a su inscripción: error de digitación.
        estado = FECHAS_INCOHERENTES
    elif monto_pesos is None and monto_uf is None:
        estado = SIN_MONTO
    else:
        estado = VALIDA

    return Transferencia(
        comuna=comuna.strip(),
        manzana=manzana.strip(),
        predio=predio.strip(),
        fecha_inscripcion=fecha_inscripcion,
        fecha_escritura=fecha_escritura,
        monto_pesos=int(monto_pesos) if monto_pesos is not None else None,
        monto_uf=monto_uf,
        estado=estado,
    )


def leer_lineas(lineas: Iterable[str], corte: date) -> Iterator[Transferencia]:
    """Lee el texto del archivo. Falla si la cabecera o una fila no calzan."""
    iterador = iter(lineas)
    cabecera = next(iterador, "").rstrip("\r\n").split(";")
    if cabecera != CABECERA:
        raise FormatoInesperado(f"Cabecera distinta de la conocida: {cabecera}")
    for numero, linea in enumerate(iterador, start=2):
        campos = linea.rstrip("\r\n").split(";")
        if len(campos) != len(CABECERA):
            raise FormatoInesperado(f"Línea {numero}: {len(campos)} campos, se esperaban {len(CABECERA)}")
        yield interpretar(campos, corte)


def leer_zip(ruta: Path, corte: date) -> Iterator[Transferencia]:
    with zipfile.ZipFile(ruta) as comprimido:
        nombres = comprimido.namelist()
        if len(nombres) != 1:
            raise FormatoInesperado(f"Se esperaba un único archivo dentro del ZIP: {nombres}")
        with comprimido.open(nombres[0]) as binario:
            texto = io.TextIOWrapper(binario, encoding="latin-1", newline="")
            yield from leer_lineas(texto, corte)


def agrupar_operaciones(transferencias: Iterable[Transferencia]) -> list[Operacion]:
    """Agrupa las transferencias válidas en operaciones candidatas."""
    grupos: dict[tuple, list[str]] = defaultdict(list)
    for t in transferencias:
        if t.estado != VALIDA:
            continue
        grupos[(t.comuna, t.manzana, t.fecha_escritura, t.monto_pesos, t.monto_uf)].append(t.predio)
    return [
        Operacion(comuna, manzana, fecha, pesos, uf, tuple(predios))
        for (comuna, manzana, fecha, pesos, uf), predios in grupos.items()
    ]


def resumir(transferencias: Iterable[Transferencia], comunas: set[str], desde: date) -> dict[str, dict]:
    """Calidad de los datos por comuna, para escrituras desde `desde`.

    Las filas con fecha de escritura ilegible no se pueden asignar a un período
    y quedan fuera del resumen.
    """
    estados: dict[str, Counter] = defaultdict(Counter)
    validas: dict[str, list[Transferencia]] = defaultdict(list)
    for t in transferencias:
        if t.comuna not in comunas or t.fecha_escritura is None or t.fecha_escritura < desde:
            continue
        estados[t.comuna][t.estado] += 1
        if t.estado == VALIDA:
            validas[t.comuna].append(t)

    resumen = {}
    for comuna in sorted(comunas):
        conteo = estados[comuna]
        operaciones = agrupar_operaciones(validas[comuna])
        conjuntas = [o for o in operaciones if o.es_conjunta]
        resumen[comuna] = {
            "filas": sum(conteo.values()),
            "validas": conteo[VALIDA],
            "sin_monto": conteo[SIN_MONTO],
            "fecha_invalida": conteo[FECHA_INVALIDA],
            "fechas_incoherentes": conteo[FECHAS_INCOHERENTES],
            "solo_pesos": sum(1 for t in validas[comuna] if t.monto_uf is None),
            "operaciones": len(operaciones),
            "operaciones_conjuntas": len(conjuntas),
            "filas_en_conjuntas": sum(len(o.predios) for o in conjuntas),
        }
    return resumen


def _principal(argumentos: list[str] | None = None) -> int:
    analizador = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ordenes = analizador.add_subparsers(dest="orden", required=True)

    bajar = ordenes.add_parser("descargar", help="Descarga el corte vigente y registra la captura")
    bajar.add_argument("--destino", type=Path, required=True)

    ver = ordenes.add_parser("resumen", help="Calidad de datos por comuna")
    ver.add_argument("--zip", type=Path, required=True)
    ver.add_argument("--corte", type=date.fromisoformat, required=True, help="Fecha de corte del archivo (AAAA-MM-DD)")
    ver.add_argument("--comunas", required=True, help="Nombres como vienen en el archivo, separados por coma")
    ver.add_argument("--desde", type=date.fromisoformat, default=date(2024, 1, 1))

    opciones = analizador.parse_args(argumentos)
    if opciones.orden == "descargar":
        print(json.dumps(descargar(opciones.destino), indent=2))
    else:
        comunas = {c.strip().upper() for c in opciones.comunas.split(",")}
        print(json.dumps(resumir(leer_zip(opciones.zip, opciones.corte), comunas, opciones.desde), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(_principal())
