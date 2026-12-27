"""Primera medición de error contra precios de escritura (prueba fuera de tiempo).

Simula el uso real: para cada trimestre de prueba entrena solo con las ventas
anteriores a ese trimestre y predice las de ese trimestre. Compara cinco formas
de estimar, de la más simple a la más completa, para saber cuánto aporta cada
una:

  mediana_comuna    mediana de UF/m² de la tipología en la comuna
  mediana_manzana   mediana de UF/m² de la tipología en la misma manzana
  avaluo            avalúo fiscal multiplicado por la razón precio/avalúo típica
  modelo            LightGBM sobre atributos del catastro y la manzana
  modelo_avaluo     igual, sumando el avalúo fiscal como variable

Métricas: error absoluto mediano y medio (en %), sesgo mediano y porcentaje de
estimaciones dentro de ±10% y ±20% del precio de escritura.

Filtro de mercado (criterio propio, no del SII): el F2890 mezcla compraventas
con herencias, traspasos entre parientes y otros actos, y no trae una columna
que los distinga. Se consideran de mercado las operaciones pactadas en UF cuyo
precio está entre la mitad y cinco veces el avalúo fiscal vigente. Las ventas
pactadas en pesos quedan fuera: en los datos son mucho más dispersas y más
baratas que las pactadas en UF para propiedades equivalentes. Eso excluye
también compraventas legítimas al contado. Los resultados se informan sobre
las ventas de mercado y, aparte, sobre todas las ventas del período de prueba.

Requiere numpy, pandas y lightgbm (ver requirements-analisis.txt).
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

import lightgbm as lgb
import numpy as np
import pandas as pd

from tasador.analisis import cruce
from tasador.ingesta import catastro as cat
from tasador.ingesta import f2890, uf as uf_sii

RAZON_MINIMA = 0.5
RAZON_MAXIMA = 5.0
MINIMO_MANZANA = 3  # ventas previas para usar la mediana de la manzana


def armar_muestra(ventas: list[cruce.Venta], uf_referencia: float) -> pd.DataFrame:
    filas = []
    for v in ventas:
        p = v.vivienda
        if v.monto_uf is None or p.tipologia is None:
            continue
        filas.append({
            "fecha": pd.Timestamp(v.operacion.fecha_escritura),
            "manzana": int(p.manzana),
            "predio": int(p.predio),
            "tipologia": p.tipologia,
            "m2": p.superficie_construida,
            "terreno": p.superficie_terreno or 0,
            "anio_construccion": p.anio_construccion or np.nan,
            "calidad": int(p.calidad) if p.calidad and p.calidad.isdigit() else np.nan,
            "material": p.material or "",
            "urbano": int(p.ubicacion == "U"),
            "accesorios": v.accesorios,
            "avaluo_uf": p.avaluo_total / uf_referencia,
            "en_uf": v.operacion.monto_uf is not None,
            "edificio": p.rol_bien_comun or f"manzana {p.manzana}",
            "uf": v.monto_uf,
        })
    df = pd.DataFrame(filas)
    df["uf_m2"] = df["uf"] / df["m2"]
    df["razon_avaluo"] = np.where(df["avaluo_uf"] > 0, df["uf"] / df["avaluo_uf"], np.nan)
    df["de_mercado"] = df["en_uf"] & df["razon_avaluo"].between(RAZON_MINIMA, RAZON_MAXIMA)
    df["mes"] = (df["fecha"].dt.year - 2000) * 12 + df["fecha"].dt.month
    df["antiguedad"] = df["fecha"].dt.year - df["anio_construccion"]
    return df


def metricas(real: pd.Series, estimado: pd.Series) -> dict:
    error = (estimado - real) / real
    absoluto = error.abs()
    return {
        "n": int(len(real)),
        "error_mediano_pct": round(float(absoluto.median()) * 100, 1),
        "error_medio_pct": round(float(absoluto.mean()) * 100, 1),
        "sesgo_mediano_pct": round(float(error.median()) * 100, 1),
        "dentro_10_pct": round(float((absoluto <= 0.10).mean()) * 100, 1),
        "dentro_20_pct": round(float((absoluto <= 0.20).mean()) * 100, 1),
    }


def _mediana_comuna(entreno: pd.DataFrame, prueba: pd.DataFrame, meses: int = 24) -> pd.Series:
    reciente = entreno[entreno["mes"] > entreno["mes"].max() - meses]
    return prueba["tipologia"].map(reciente.groupby("tipologia")["uf_m2"].median()) * prueba["m2"]


def _mediana_manzana(entreno: pd.DataFrame, prueba: pd.DataFrame, meses: int = 36) -> pd.Series:
    reciente = entreno[entreno["mes"] > entreno["mes"].max() - meses]
    grupo = reciente.groupby(["manzana", "tipologia"])["uf_m2"].agg(["median", "count"])
    grupo = grupo[grupo["count"] >= MINIMO_MANZANA]["median"]
    por_manzana = pd.Series(
        [grupo.get((m, t), np.nan) for m, t in zip(prueba["manzana"], prueba["tipologia"])], index=prueba.index
    )
    return por_manzana.fillna(_mediana_comuna(entreno, prueba) / prueba["m2"]) * prueba["m2"]


def _avaluo(entreno: pd.DataFrame, prueba: pd.DataFrame, meses: int = 24) -> pd.Series:
    reciente = entreno[entreno["mes"] > entreno["mes"].max() - meses]
    return prueba["tipologia"].map(reciente.groupby("tipologia")["razon_avaluo"].median()) * prueba["avaluo_uf"]


def _nivel(entreno: pd.DataFrame, prueba: pd.DataFrame, columna: str, peso: float = 5.0) -> tuple[pd.Series, pd.Series]:
    """Nivel de precio de un grupo (media de log UF/m², suavizada hacia la comuna).

    En entrenamiento se calcula sin la propia venta, para que el modelo no
    aprenda de memoria el precio que debe predecir.
    """
    y = np.log(entreno["uf_m2"])
    media = y.mean()
    grupos = y.groupby(entreno[columna])
    en_entreno = (grupos.transform("sum") - y + peso * media) / (grupos.transform("count") - 1 + peso)
    tabla = (grupos.sum() + peso * media) / (grupos.count() + peso)
    return en_entreno, prueba[columna].map(tabla).fillna(media)


def _modelo(entreno: pd.DataFrame, prueba: pd.DataFrame, con_avaluo: bool) -> pd.Series:
    columnas = [
        "m2", "terreno", "antiguedad", "calidad", "urbano", "accesorios", "manzana", "mes",
        "nivel_manzana", "nivel_edificio",
    ]
    entreno, prueba = entreno.copy(), prueba.copy()
    entreno["nivel_manzana"], prueba["nivel_manzana"] = _nivel(entreno, prueba, "manzana")
    entreno["nivel_edificio"], prueba["nivel_edificio"] = _nivel(entreno, prueba, "edificio")
    for df in (entreno, prueba):
        df["es_depto"] = (df["tipologia"] == "departamento").astype(int)
        df["material_cod"] = df["material"].astype("category").cat.codes
        df["avaluo_uf_m2"] = df["avaluo_uf"] / df["m2"]
    columnas += ["es_depto"] + (["avaluo_uf_m2"] if con_avaluo else [])
    modelo = lgb.LGBMRegressor(
        objective="regression_l1", n_estimators=600, learning_rate=0.03, num_leaves=31,
        min_child_samples=30, subsample=0.8, subsample_freq=1, colsample_bytree=0.8,
        random_state=7, verbose=-1,
    )
    modelo.fit(entreno[columnas], np.log(entreno["uf_m2"]))
    return pd.Series(np.exp(modelo.predict(prueba[columnas])), index=prueba.index) * prueba["m2"]


ESTIMADORES = {
    "mediana_comuna": _mediana_comuna,
    "mediana_manzana": _mediana_manzana,
    "avaluo": _avaluo,
    "modelo": lambda entreno, prueba: _modelo(entreno, prueba, con_avaluo=False),
    "modelo_avaluo": lambda entreno, prueba: _modelo(entreno, prueba, con_avaluo=True),
}


def evaluar(df: pd.DataFrame, inicio_prueba: date) -> dict:
    """Prueba rodante por trimestre desde `inicio_prueba`."""
    trimestres = pd.period_range(pd.Timestamp(inicio_prueba), df["fecha"].max(), freq="Q")
    estimaciones = {nombre: [] for nombre in ESTIMADORES}
    for trimestre in trimestres:
        entreno = df[(df["fecha"] < trimestre.start_time) & df["de_mercado"]]
        prueba = df[(df["fecha"] >= trimestre.start_time) & (df["fecha"] <= trimestre.end_time)]
        if prueba.empty:
            continue
        for nombre, estimador in ESTIMADORES.items():
            estimaciones[nombre].append(estimador(entreno, prueba))
    estimaciones = {nombre: pd.concat(partes) for nombre, partes in estimaciones.items()}

    prueba = df.loc[estimaciones["modelo"].index]
    mercado = prueba[prueba["de_mercado"]]
    resultado = {
        "prueba_desde": inicio_prueba.isoformat(),
        "prueba_hasta": prueba["fecha"].max().date().isoformat(),
        "trimestres": len(trimestres),
        "ventas_antes_de_la_prueba_de_mercado": int((df["de_mercado"] & (df["fecha"] < pd.Timestamp(inicio_prueba))).sum()),
        "ventas_prueba": int(len(prueba)),
        "ventas_prueba_de_mercado": int(len(mercado)),
        "ventas_prueba_en_pesos_pct": round(100 * float((~prueba["en_uf"]).mean()), 1),
        "ventas_de_mercado": {n: metricas(mercado["uf"], e[mercado.index]) for n, e in estimaciones.items()},
        "todas_las_ventas": {n: metricas(prueba["uf"], e) for n, e in estimaciones.items()},
        "ventas_de_mercado_por_tipologia": {},
    }
    for tipologia, grupo in mercado.groupby("tipologia"):
        resultado["ventas_de_mercado_por_tipologia"][tipologia] = {
            n: metricas(grupo["uf"], e[grupo.index]) for n, e in estimaciones.items()
        }
    return resultado


def _principal() -> int:
    analizador = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    analizador.add_argument("--f2890", type=Path, required=True)
    analizador.add_argument("--corte-archivo", type=date.fromisoformat, required=True)
    analizador.add_argument("--catastro", type=Path, required=True)
    analizador.add_argument("--comuna", required=True)
    analizador.add_argument("--uf", type=Path, required=True)
    analizador.add_argument("--desde", type=date.fromisoformat, default=date(2019, 1, 1))
    analizador.add_argument("--inicio-prueba", type=date.fromisoformat, default=date(2025, 1, 1))
    opciones = analizador.parse_args()

    catastro = cat.leer_zip(opciones.catastro)
    comuna = opciones.comuna.strip().upper()
    transferencias = [
        t for t in f2890.leer_zip(opciones.f2890, opciones.corte_archivo)
        if t.comuna == comuna and t.fecha_escritura is not None and t.fecha_escritura >= opciones.desde
    ]
    uf = uf_sii.cargar(opciones.uf)
    _, ventas = cruce.cruzar(transferencias, catastro.predios, uf)
    # El avalúo viene en pesos del semestre del catastro; se lleva a UF con la
    # UF del primer día de ese semestre.
    inicio_semestre = date(catastro.anio, 1 if catastro.semestre == 1 else 7, 1)
    muestra = armar_muestra(ventas, uf[inicio_semestre])
    resultado = {"comuna": comuna, **evaluar(muestra, opciones.inicio_prueba)}
    print(json.dumps(resultado, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(_principal())
