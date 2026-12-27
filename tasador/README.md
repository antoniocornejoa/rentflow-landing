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

## Qué falta para cerrar la Etapa 0

- Detalle Catastral de Talca (código SII 07201) y de Santiago Centro (13101).
  El único recibido hasta ahora es San Rafael (07210), que sirvió para probar
  el cruce pero es demasiado pequeño para concluir algo sobre precisión.
- Filtro de actos que no son compraventas de mercado.
- Coordenadas por rol.

## Uso

Requiere Python 3.11 o superior, sin dependencias.

    python3 -m tasador.ingesta.f2890 descargar --destino datos/f2890
    python3 -m tasador.ingesta.uf --desde 2015 --hasta 2026 --destino datos/uf.csv
    python3 -m tasador.analisis.cruce --f2890 datos/f2890/f2890_2026-12-01.zip \
        --corte 2026-12-01 --catastro datos/catastro/BRTMPCATAS_2026_2_07201.zip \
        --comuna TALCA --desde 2019-01-01 --uf datos/uf.csv
    python3 -m unittest discover -s tasador/tests -t .

Los archivos descargados no se versionan (`tasador/datos/` y `datos/` están
ignorados): pesan cientos de MB.
