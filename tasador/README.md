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

## Qué falta para cerrar la Etapa 0

- Detalle Catastral del SII de una comuna piloto (superficie, año, destino).
  Requiere descarga con Clave Tributaria; no hay conector automático.
- Serie de UF para convertir los montos que vienen solo en pesos.
- Coordenadas por rol.

## Uso

Requiere Python 3.11 o superior, sin dependencias.

    python3 -m tasador.ingesta.f2890 descargar --destino datos/f2890
    python3 -m tasador.ingesta.f2890 resumen --zip datos/f2890/f2890_2026-12-01.zip \
        --corte 2026-12-01 --comunas "NUNOA,TALCA" --desde 2024-01-01
    python3 -m unittest discover -s tasador/tests -t .

Los archivos descargados no se versionan (`tasador/datos/` y `datos/` están
ignorados): pesan cientos de MB.
