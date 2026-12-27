"""Lector del Detalle Catastral del SII (un ZIP por comuna y semestre).

Fuente: descarga oficial "Detalle Catastral y Rol de cobro", que exige iniciar
sesión en el SII. Este módulo no descarga nada: lee un ZIP que una persona ya
bajó. Estructura según
https://www.sii.cl/bbrr/descargas/estructura_detalle_catastral.pdf

El ZIP trae cuatro archivos sin cabecera, separados por "|":
  BRTMPCATASN_AAAA_S_CCCCC    roles no agrícolas (uno por rol)
  BRTMPCATASNL_AAAA_S_CCCCC   líneas de construcción no agrícolas
  BRTMPCATASA_AAAA_S_CCCCC    roles agrícolas
  BRTMPCATASAL_AAAA_S_CCCCC   líneas de suelo y construcción agrícolas

No trae propietario, dormitorios, baños, piso ni orientación.

Solo usa la biblioteca estándar.
"""

from __future__ import annotations

import io
import re
import zipfile
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

_NOMBRE = re.compile(r"BRTMPCATAS(NL|AL|N|A)_(\d{4})_(\d)_(\d{5})$")

# Códigos de material que no son superficie edificada (silos y estanques van en
# m3; el resto son pavimentos, piscinas, marquesinas y techumbres apoyadas).
# Criterio propio: se excluyen al sumar la superficie construida.
MATERIALES_NO_EDIFICADOS = {"SA", "SB", "EA", "EB", "M", "P", "W", "TA", "TE", "TL"}

DESTINOS = {
    "A": "Agrícola", "B": "Agroindustrial", "C": "Comercio", "D": "Deporte y recreación",
    "E": "Educación y cultura", "F": "Forestal", "G": "Hotel, motel", "H": "Habitacional",
    "I": "Industria", "L": "Bodega y almacenaje", "M": "Minería", "O": "Oficina",
    "P": "Administración pública y defensa", "Q": "Culto", "S": "Salud",
    "T": "Transporte y telecomunicaciones", "V": "Otros no considerados",
    "W": "Sitio eriazo", "Y": "Gallineros, chancheras y otros", "Z": "Estacionamiento",
}


class FormatoInesperado(ValueError):
    """El ZIP no tiene la estructura documentada por el SII."""


@dataclass(frozen=True)
class Predio:
    comuna_sii: str
    manzana: str
    predio: str
    serie: str  # "N" no agrícola, "A" agrícola
    direccion: str
    destino: str
    avaluo_total: int
    avaluo_exento: int
    contribucion_semestral: int
    ubicacion: str  # "U" urbano, "R" rural
    superficie_terreno: int | None  # m2; el archivo agrícola no la trae por rol
    superficie_construida: int  # m2, suma de líneas edificadas
    anio_construccion: int | None  # de la línea edificada más grande
    calidad: str | None  # 1 superior … 5 inferior, de la línea más grande
    material: str | None
    lineas_construccion: int
    bien_comun: bool = False  # el rol participa de un bien común (copropiedad)
    rol_bien_comun: str | None = None  # identifica el edificio o condominio

    @property
    def rol(self) -> str:
        return f"{self.manzana}-{self.predio}"

    @property
    def tipologia(self) -> str | None:
        """Casa o departamento, deducido del catastro (criterio propio).

        El SII no informa la tipología. Se considera departamento la vivienda
        en copropiedad sin terreno propio; el resto de las viviendas, casa.
        """
        if self.destino != "H" or self.superficie_construida <= 0:
            return None
        if self.bien_comun and not self.superficie_terreno:
            return "departamento"
        return "casa"


@dataclass(frozen=True)
class Catastro:
    comuna_sii: str
    anio: int
    semestre: int
    predios: dict[tuple[str, str], Predio]


def _numero(texto: str) -> str:
    """Manzana y predio sin ceros a la izquierda, como vienen en el F2890."""
    return str(int(texto))


def _filas(lineas: Iterable[str], campos: int, archivo: str) -> Iterable[list[str]]:
    for numero, linea in enumerate(lineas, start=1):
        partes = linea.rstrip("\r\n").split("|")
        if partes and partes[-1] == "":
            partes.pop()
        if len(partes) != campos:
            raise FormatoInesperado(f"{archivo}, línea {numero}: {len(partes)} campos, se esperaban {campos}")
        yield partes


def _resumir_lineas(lineas: list[tuple[str, str, str, int]]) -> tuple[int, int | None, str | None, str | None]:
    """De las líneas (material, calidad, año, m2) saca superficie, año, calidad y material."""
    edificadas = [l for l in lineas if l[0] not in MATERIALES_NO_EDIFICADOS and l[3] > 0]
    if not edificadas:
        return 0, None, None, None
    mayor = max(edificadas, key=lambda l: l[3])
    anio = int(mayor[2]) if mayor[2].isdigit() and int(mayor[2]) > 0 else None
    return sum(l[3] for l in edificadas), anio, mayor[1] or None, mayor[0] or None


def interpretar(
    roles_n: Iterable[str], lineas_n: Iterable[str], roles_a: Iterable[str], lineas_a: Iterable[str]
) -> dict[tuple[str, str], Predio]:
    """Arma un predio por rol a partir del texto de los cuatro archivos."""
    construcciones: dict[tuple[str, str, str], list] = defaultdict(list)
    for p in _filas(lineas_n, 11, "líneas no agrícolas"):
        clave = ("N", _numero(p[1]), _numero(p[2]))
        construcciones[clave].append((p[4].strip(), p[5].strip(), p[6].strip(), int(p[7])))
    for p in _filas(lineas_a, 12, "líneas agrícolas"):
        if int(p[5]) == 0:
            continue  # línea de suelo, no de construcción
        clave = ("A", _numero(p[1]), _numero(p[2]))
        construcciones[clave].append((p[6].strip(), p[7].strip(), "", int(p[8])))

    predios: dict[tuple[str, str], Predio] = {}

    def agregar(serie: str, p: list[str], terreno: int | None, ubicacion: str, rol_comun: str | None) -> None:
        manzana, predio = _numero(p[1]), _numero(p[2])
        lineas = construcciones.get((serie, manzana, predio), [])
        superficie, anio, calidad, material = _resumir_lineas(lineas)
        if (manzana, predio) in predios:
            raise FormatoInesperado(f"Rol {manzana}-{predio} repetido en el catastro")
        predios[(manzana, predio)] = Predio(
            comuna_sii=p[0], manzana=manzana, predio=predio, serie=serie,
            direccion=" ".join(p[3].split()), destino=p[6].strip(),
            avaluo_total=int(p[4]), avaluo_exento=int(p[7]), contribucion_semestral=int(p[5]),
            ubicacion=ubicacion, superficie_terreno=terreno,
            superficie_construida=superficie, anio_construccion=anio,
            calidad=calidad, material=material, lineas_construccion=len(lineas),
            bien_comun=rol_comun is not None, rol_bien_comun=rol_comun,
        )

    for p in _filas(roles_n, 19, "roles no agrícolas"):
        rol_comun = f"{_numero(p[9])}-{_numero(p[10])}" if int(p[9]) != 0 else None
        agregar("N", p, int(p[14]), p[15].strip(), rol_comun)
    for p in _filas(roles_a, 9, "roles agrícolas"):
        agregar("A", p, None, p[8].strip(), None)
    return predios


def leer_zip(ruta: Path) -> Catastro:
    with zipfile.ZipFile(ruta) as comprimido:
        partes: dict[str, str] = {}
        datos = set()
        for nombre in comprimido.namelist():
            hallado = _NOMBRE.search(nombre)
            if not hallado:
                raise FormatoInesperado(f"Archivo no reconocido dentro del ZIP: {nombre}")
            tipo, anio, semestre, comuna = hallado.groups()
            datos.add((int(anio), int(semestre), comuna))
            partes[tipo] = comprimido.read(nombre).decode("latin-1")
    if set(partes) != {"N", "NL", "A", "AL"} or len(datos) != 1:
        raise FormatoInesperado(f"Se esperaban los cuatro archivos de una misma comuna y semestre: {sorted(partes)}")
    (anio, semestre, comuna), = datos
    predios = interpretar(
        io.StringIO(partes["N"]), io.StringIO(partes["NL"]), io.StringIO(partes["A"]), io.StringIO(partes["AL"])
    )
    return Catastro(comuna_sii=comuna, anio=anio, semestre=semestre, predios=predios)
