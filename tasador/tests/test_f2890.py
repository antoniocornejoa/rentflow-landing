"""Pruebas del conector F2890.

Las filas de estas pruebas son inventadas para ejercitar el formato. No son
datos inmobiliarios reales ni deben cargarse a ninguna base.
"""

import unittest
from datetime import date

from tasador.ingesta import f2890

CORTE = date(2026, 12, 1)
CABECERA = ";".join(f2890.CABECERA) + "\r\n"


def leer(*filas: str) -> list[f2890.Transferencia]:
    return list(f2890.leer_lineas([CABECERA, *(f + "\r\n" for f in filas)], CORTE))


class Enlace(unittest.TestCase):
    def test_resuelve_el_enlace_relativo_y_la_fecha_de_corte(self):
        html = '<a href="F2890_01-12-2026.zip">Descarga</a>'
        url, corte = f2890.encontrar_enlace(html)
        self.assertEqual(url, "https://www.sii.cl/destacados/transparencia/F2890_01-12-2026.zip")
        self.assertEqual(corte, date(2026, 12, 1))

    def test_elige_el_corte_mas_reciente(self):
        html = '<a href="F2890_01-06-2026.zip"></a><a href="F2890_01-12-2026.zip"></a>'
        self.assertEqual(f2890.encontrar_enlace(html)[1], date(2026, 12, 1))

    def test_falla_si_la_pagina_ya_no_enlaza_el_archivo(self):
        with self.assertRaises(f2890.FormatoInesperado):
            f2890.encontrar_enlace("<html></html>")


class Lectura(unittest.TestCase):
    def test_fila_con_monto_en_uf(self):
        (t,) = leer("PRUEBA;10;5;20250310;20250115;;3500.50")
        self.assertEqual(t.estado, f2890.VALIDA)
        self.assertEqual(t.rol, "10-5")
        self.assertEqual(t.fecha_escritura, date(2025, 1, 15))
        self.assertIsNone(t.monto_pesos)
        self.assertEqual(t.monto_uf, 3500.50)

    def test_monto_cero_o_vacio_es_sin_monto(self):
        vacio, cero = leer("PRUEBA;10;5;20250310;20250115;;", "PRUEBA;10;6;20250310;20250115;0;0.00")
        self.assertEqual(vacio.estado, f2890.SIN_MONTO)
        self.assertEqual(cero.estado, f2890.SIN_MONTO)

    def test_fecha_imposible_o_posterior_al_corte(self):
        imposible, futura = leer("PRUEBA;10;5;220311;20250115;100;", "PRUEBA;10;6;20270801;20250115;100;")
        self.assertEqual(imposible.estado, f2890.FECHA_INVALIDA)
        self.assertEqual(futura.estado, f2890.FECHA_INVALIDA)

    def test_escritura_posterior_a_la_inscripcion(self):
        (t,) = leer("PRUEBA;10;5;20040114;20041024;3000000;")
        self.assertEqual(t.estado, f2890.FECHAS_INCOHERENTES)

    def test_cabecera_distinta_detiene_la_lectura(self):
        with self.assertRaises(f2890.FormatoInesperado):
            list(f2890.leer_lineas(["COMUNA;ROL;MONTO\r\n"], CORTE))

    def test_fila_con_campos_de_mas_detiene_la_lectura(self):
        with self.assertRaises(f2890.FormatoInesperado):
            leer("PRUEBA;10;5;20250310;20250115;100;;extra")


class Operaciones(unittest.TestCase):
    def test_mismo_monto_fecha_y_manzana_es_una_operacion_conjunta(self):
        filas = leer(
            "PRUEBA;10;5;20250310;20250115;;3500.00",
            "PRUEBA;10;120;20250310;20250115;;3500.00",
            "PRUEBA;10;240;20250310;20250115;;3500.00",
            "PRUEBA;10;7;20250310;20250115;;4100.00",
            "PRUEBA;11;5;20250310;20250115;;3500.00",
        )
        operaciones = f2890.agrupar_operaciones(filas)
        self.assertEqual(len(operaciones), 3)
        conjunta = next(o for o in operaciones if o.es_conjunta)
        self.assertEqual(conjunta.predios, ("5", "120", "240"))

    def test_las_filas_no_validas_no_forman_operaciones(self):
        filas = leer("PRUEBA;10;5;20250310;20250115;;", "PRUEBA;10;6;20250310;20250115;;")
        self.assertEqual(f2890.agrupar_operaciones(filas), [])


class Resumen(unittest.TestCase):
    def test_cuenta_por_comuna_y_periodo(self):
        filas = leer(
            "PRUEBA;10;5;20250310;20250115;;3500.00",
            "PRUEBA;10;120;20250310;20250115;;3500.00",
            "PRUEBA;10;7;20250310;20250115;80000000;",
            "PRUEBA;10;8;20250310;20250115;;",
            "PRUEBA;10;9;20230310;20230115;;2000.00",
            "OTRA;1;1;20250310;20250115;;2000.00",
        )
        resumen = f2890.resumir(filas, {"PRUEBA"}, date(2024, 1, 1))["PRUEBA"]
        self.assertEqual(resumen["filas"], 4)
        self.assertEqual(resumen["validas"], 3)
        self.assertEqual(resumen["sin_monto"], 1)
        self.assertEqual(resumen["solo_pesos"], 1)
        self.assertEqual(resumen["operaciones"], 2)
        self.assertEqual(resumen["operaciones_conjuntas"], 1)
        self.assertEqual(resumen["filas_en_conjuntas"], 2)


if __name__ == "__main__":
    unittest.main()
