# Tasador

Plataforma de estimación de valor de propiedades en Chile. Es un producto
distinto de RentFlow; vive en esta carpeta y no comparte código con el resto
del repositorio.

Estado: Etapa 0 (comprobar la base de datos). La investigación y el plan están
en `reports/`.

## Qué hay

- `ingesta/f2890.py`: conector de las transferencias de bienes raíces que
  publica el SII. Descarga el corte vigente, guarda su huella, lee las filas,
  marca las que no sirven y agrupa las ventas conjuntas.
- `ingesta/catastro.py`: lector del Detalle Catastral del SII (un ZIP por
  comuna). No descarga: el ZIP lo baja una persona con su sesión del SII.
- `ingesta/uf.py`: valor diario de la UF desde las tablas públicas del SII.
- `analisis/cruce.py`: cruza transferencias con catastro, clasifica cada
  operación (vivienda, sitio, agrícola, etc.) y calcula UF/m² de las ventas
  de vivienda.

- `analisis/linea_base.py`: primera medición de error contra precios de
  escritura, reentrenando cada trimestre.

## Resultado de la Etapa 0 en Talca (27-12-2026)

Datos: transferencias con corte 01-12-2026 y catastro 2026-2.

- 98,2% de las transferencias válidas desde 2019 cruzan con un rol del catastro.
- 20.860 operaciones son la venta de una sola vivienda con superficie y año.
- 40% de esas ventas está pactada en pesos. Son mucho más dispersas y baratas
  que las pactadas en UF para propiedades equivalentes, así que se excluyen
  del entrenamiento (criterio propio; ver `linea_base.py`).
- Prueba rodante 2025-2026 sobre ventas en UF (2.661): error mediano 12,7%
  sin usar el avalúo fiscal y 11,9% usándolo; 67% y 70% de las estimaciones
  dentro de ±20%; sesgo mediano de -5% (subestima). El error medio es mucho
  mayor (26% y 22%) por operaciones atípicas que el filtro no elimina.
- Sobre todas las ventas del período (4.472, con las de pesos) el error
  mediano es 19%.

Es una línea base sin coordenadas, sin capa de comparables y sin ajuste de
tendencia. No es el motor del producto.

## Qué falta

- Detalle Catastral de Santiago Centro (código SII 13101) y del resto del
  Gran Santiago. San Rafael (07210) se usó solo para probar el cruce.
- Mejor filtro de actos que no son compraventas de mercado.
- Coordenadas por rol, comparables e intervalos de confianza.

## Uso

Requiere Python 3.11 o superior. La ingesta no tiene dependencias; la medición
de error usa las de `requirements-analisis.txt`.

    python3 -m tasador.ingesta.f2890 descargar --destino datos/f2890
    python3 -m tasador.ingesta.uf --desde 2015 --hasta 2026 --destino datos/uf.csv
    python3 -m tasador.analisis.cruce --f2890 datos/f2890/f2890_2026-12-01.zip \
        --corte 2026-12-01 --catastro datos/catastro/BRTMPCATAS_2026_2_07201.zip \
        --comuna TALCA --desde 2019-01-01 --uf datos/uf.csv
    python3 -m tasador.analisis.linea_base --f2890 datos/f2890/f2890_2026-12-01.zip \
        --corte-archivo 2026-12-01 --catastro datos/catastro/BRTMPCATAS_2026_2_07201.zip \
        --comuna TALCA --uf datos/uf.csv
    python3 -m unittest discover -s tasador/tests -t .

Los archivos descargados no se versionan (`tasador/datos/` y `datos/` están
ignorados): pesan cientos de MB.
