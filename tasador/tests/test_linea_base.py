"""Pruebas de la medición de error. Datos inventados, no reales."""

import unittest
from datetime import date

try:
    import pandas as pd

    from tasador.analisis import cruce, linea_base
    from tasador.ingesta import catastro, f2890
except ImportError:  # numpy, pandas o lightgbm no instalados
    pd = None


def venta(monto_uf, monto_pesos, avaluo_pesos, m2=100, comun=None):
    predio = catastro.Predio(
        comuna_sii="99999", manzana="10", predio="5", serie="N", direccion="CALLE FALSA 123", destino="H",
        avaluo_total=avaluo_pesos, avaluo_exento=0, contribucion_semestral=0, ubicacion="U",
        superficie_terreno=0 if comun else 200, superficie_construida=m2, anio_construccion=2000,
        calidad="3", material="C", lineas_construccion=1, bien_comun=comun is not None, rol_bien_comun=comun,
    )
    operacion = f2890.Operacion("PRUEBA", "10", date(2025, 3, 1), monto_pesos, monto_uf, ("5",))
    return cruce.Venta(operacion, predio, 0, monto_uf if monto_uf is not None else monto_pesos / 40000)


@unittest.skipIf(pd is None, "requiere pandas y lightgbm")
class LineaBase(unittest.TestCase):
    def test_metricas(self):
        real = pd.Series([100.0, 100.0, 100.0, 100.0])
        estimado = pd.Series([105.0, 85.0, 130.0, 100.0])
        m = linea_base.metricas(real, estimado)
        self.assertEqual(m["n"], 4)
        self.assertEqual(m["error_mediano_pct"], 10.0)
        self.assertEqual(m["error_medio_pct"], 12.5)
        self.assertEqual(m["sesgo_mediano_pct"], 2.5)
        self.assertEqual(m["dentro_10_pct"], 50.0)
        self.assertEqual(m["dentro_20_pct"], 75.0)

    def test_filtro_de_mercado_exige_uf_y_precio_coherente_con_el_avaluo(self):
        ventas = [
            venta(4000.0, None, 80_000_000),  # en UF, precio = 2 veces el avalúo
            venta(None, 160_000_000, 80_000_000),  # mismo precio pero pactado en pesos
            venta(500.0, None, 80_000_000),  # en UF, un cuarto del avalúo
            venta(4000.0, None, 80_000_000, comun="10-900"),
        ]
        df = linea_base.armar_muestra(ventas, uf_referencia=40000.0)
        self.assertEqual(df["de_mercado"].tolist(), [True, False, False, True])
        self.assertEqual(df["uf_m2"].tolist(), [40.0, 40.0, 5.0, 40.0])
        self.assertEqual(df["tipologia"].tolist(), ["casa", "casa", "casa", "departamento"])
        self.assertEqual(df["edificio"].tolist(), ["manzana 10"] * 3 + ["10-900"])

    def test_el_nivel_del_grupo_no_usa_la_propia_venta(self):
        entreno = pd.DataFrame({"manzana": [1, 1, 2], "uf_m2": [10.0, 1000.0, 10.0]})
        prueba = pd.DataFrame({"manzana": [1, 3]})
        en_entreno, en_prueba = linea_base._nivel(entreno, prueba, "manzana", peso=0.0001)
        # la venta barata de la manzana 1 ve solo la cara, y al revés
        self.assertGreater(en_entreno[0], en_entreno[1])
        # una manzana sin ventas previas recibe el nivel general
        self.assertAlmostEqual(en_prueba[1], float(pd.Series([10.0, 1000.0, 10.0]).apply("log").mean()))


if __name__ == "__main__":
    unittest.main()
