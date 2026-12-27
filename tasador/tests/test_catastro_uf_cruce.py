"""Pruebas del lector de catastro, de la UF y del cruce.

Todas las filas son inventadas para ejercitar el formato. No son datos reales.
"""

import unittest
from datetime import date

from tasador.analisis import cruce
from tasador.ingesta import catastro, f2890, uf

ROLES_N = [
    # casa con dos líneas de construcción
    "99999|00010|00005|CALLE FALSA 123                         |000000050000000|0000000100000|H|000000030000000|00000|00000|00000|00000|00000|00000|000000300|U|00000|00000|00000|",
    # estacionamiento y bodega de la misma manzana
    "99999|00010|00120|CALLE FALSA 123 EST 4                   |000000003000000|0000000000000|Z|000000003000000|00000|00000|00000|00000|00000|00000|000000000|U|00000|00000|00000|",
    "99999|00010|00240|CALLE FALSA 123 BOD 4                   |000000001000000|0000000000000|L|000000001000000|00000|00000|00000|00000|00000|00000|000000000|U|00000|00000|00000|",
    # sitio eriazo
    "99999|00011|00001|PASAJE UNO S/N                          |000000004000000|0000000000000|W|000000004000000|00000|00000|00000|00000|00000|00000|000000500|U|00000|00000|00000|",
    # segunda casa, construida en 2025
    "99999|00012|00001|PASAJE DOS 10                           |000000040000000|0000000000000|H|000000040000000|00000|00000|00000|00000|00000|00000|000000200|U|00000|00000|00000|",
]
LINEAS_N = [
    "99999|00010|00005|0001|C |3|1995|000000080|H|  |001|",
    "99999|00010|00005|0002|E |4|2010|000000020|H|MS|001|",
    "99999|00010|00005|0003|W |3|2012|000000030|H|  |001|",  # piscina: no cuenta
    "99999|00010|00120|0001|B |3|1995|000000012|Z|  |001|",
    "99999|00010|00240|0001|B |3|1995|000000004|L|  |001|",
    "99999|00012|00001|0001|C |3|2025|000000070|H|  |001|",
]
ROLES_A = ["99999|00500|00002|PARCELA 4                               |000000009000000|0000000000000|A|000000009000000|R|"]
LINEAS_A = [
    "99999|00500|00002|3R |00000000150|0000|  |0|000000000| |  |000",
    "99999|00500|00002|   |00000000000|0001|C |4|000000060|P|  |000",
]


def predios():
    return catastro.interpretar(ROLES_N, LINEAS_N, ROLES_A, LINEAS_A)


def transferencias(*filas):
    cabecera = ";".join(f2890.CABECERA)
    return list(f2890.leer_lineas([cabecera, *filas], date(2026, 12, 1)))


class Catastro(unittest.TestCase):
    def test_suma_las_lineas_edificadas_y_toma_el_anio_de_la_mayor(self):
        casa = predios()[("10", "5")]
        self.assertEqual(casa.direccion, "CALLE FALSA 123")
        self.assertEqual(casa.destino, "H")
        self.assertEqual(casa.superficie_terreno, 300)
        self.assertEqual(casa.superficie_construida, 100)  # 80 + 20, sin la piscina
        self.assertEqual(casa.anio_construccion, 1995)
        self.assertEqual(casa.calidad, "3")
        self.assertEqual(casa.lineas_construccion, 3)

    def test_tipologia_distingue_casa_de_departamento(self):
        depto = (
            "99999|00020|00101|CALLE FALSA 500 DP 101                  |000000030000000|0000000000000|H|000000030000000"
            "|99999|00020|00900|00000|00000|00000|000000000|U|00000|00000|00000|"
        )
        linea = "99999|00020|00101|0001|B |3|2015|000000055|H|  |012|"
        todos = catastro.interpretar([*ROLES_N, depto], [*LINEAS_N, linea], ROLES_A, LINEAS_A)
        self.assertEqual(todos[("20", "101")].tipologia, "departamento")
        self.assertEqual(todos[("20", "101")].rol_bien_comun, "20-900")
        self.assertEqual(todos[("10", "5")].tipologia, "casa")
        self.assertIsNone(todos[("10", "120")].tipologia)  # estacionamiento
        self.assertIsNone(todos[("11", "1")].tipologia)  # sitio eriazo

    def test_predio_agricola_separa_suelo_de_construccion(self):
        parcela = predios()[("500", "2")]
        self.assertEqual(parcela.serie, "A")
        self.assertIsNone(parcela.superficie_terreno)
        self.assertEqual(parcela.superficie_construida, 60)

    def test_fila_con_campos_de_menos_detiene_la_lectura(self):
        with self.assertRaises(catastro.FormatoInesperado):
            catastro.interpretar(["99999|00010|00005|CALLE|1|"], [], [], [])


class Uf(unittest.TestCase):
    HTML = (
        "<div class='meses' id='mes_enero'><table><tr>"
        "<th width='40'><strong>1</strong></th> <td width='200'>38.419,17</td>"
        "<th width='40'><strong>31</strong></th> <td width='200'>38.384,41</td></tr></table></div>"
        "<div class='meses' id='mes_febrero'><table><tr>"
        "<th width='40'><strong>30</strong></th> <td width='200'></td>"
        "<th width='40'><strong>1</strong></th> <td width='200'>38.381,93</td></tr></table></div>"
        "<div class='meses' id='mes_all'><table><tr><th><strong>1</strong></th><td>1,00</td></tr></table></div>"
    )

    def test_lee_los_dias_de_cada_mes_e_ignora_el_resumen_anual(self):
        valores = uf.interpretar(self.HTML, 2025)
        self.assertEqual(valores[date(2025, 1, 1)], 38419.17)
        self.assertEqual(valores[date(2025, 1, 31)], 38384.41)
        self.assertEqual(valores[date(2025, 2, 1)], 38381.93)
        self.assertEqual(len(valores), 3)

    def test_falla_si_la_pagina_no_trae_valores(self):
        with self.assertRaises(uf.FormatoInesperado):
            uf.interpretar("<html></html>", 2025)


class Cruce(unittest.TestCase):
    UF = {date(2024, 3, 1): 40000.0}

    def clase(self, *filas):
        (operacion,) = f2890.agrupar_operaciones(transferencias(*filas))
        return cruce.clasificar(operacion, predios())[0]

    def test_vivienda_con_estacionamiento_y_bodega_es_una_sola_venta(self):
        filas = [f"PRUEBA;10;{p};20240401;20240301;;4000.00" for p in (5, 120, 240)]
        self.assertEqual(self.clase(*filas), cruce.VIVIENDA)

    def test_construccion_posterior_a_la_venta_no_cuenta_como_vivienda(self):
        self.assertEqual(self.clase("PRUEBA;12;1;20240401;20240301;;1500.00"), cruce.VIVIENDA_POSTERIOR)

    def test_otras_clases(self):
        self.assertEqual(self.clase("PRUEBA;11;1;20240401;20240301;;500.00"), cruce.SITIO)
        self.assertEqual(self.clase("PRUEBA;500;2;20240401;20240301;;900.00"), cruce.AGRICOLA)
        self.assertEqual(self.clase("PRUEBA;77;1;20240401;20240301;;900.00"), cruce.SIN_CATASTRO)
        self.assertEqual(
            self.clase("PRUEBA;10;5;20240401;20240301;;900.00", "PRUEBA;10;999;20240401;20240301;;900.00"),
            cruce.CATASTRO_PARCIAL,
        )

    def test_convierte_pesos_con_la_uf_de_la_escritura(self):
        filas = transferencias(
            "PRUEBA;10;5;20240401;20240301;160000000;",
            "PRUEBA;10;120;20240401;20240301;160000000;",
        )
        informe, ventas = cruce.cruzar(filas, predios(), self.UF)
        (venta,) = ventas
        self.assertEqual(venta.monto_uf, 4000.0)
        self.assertEqual(venta.uf_m2, 40.0)
        self.assertEqual(venta.accesorios, 1)
        self.assertEqual(informe["validas_con_rol_en_catastro"], 2)
        self.assertEqual(informe["operaciones_por_clase"], {cruce.VIVIENDA: 1})

    def test_sin_uf_del_dia_la_venta_queda_sin_monto_en_uf(self):
        filas = transferencias("PRUEBA;10;5;20240501;20240415;160000000;")
        informe, _ = cruce.cruzar(filas, predios(), self.UF)
        self.assertEqual(informe["ventas_de_vivienda_sin_uf"], 1)


if __name__ == "__main__":
    unittest.main()
