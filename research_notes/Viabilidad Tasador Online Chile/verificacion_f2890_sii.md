# Verificación directa del archivo F2890 del SII (27-12-2026)

Esta nota cierra el vacío "contenido del ZIP no verificado" de `fuentes_publicas_oficiales.md`. Se descargó una sola vez el archivo público y se perfiló localmente. Todo lo que sigue es VERIFICADO por inspección directa del archivo, salvo donde se indica.

## Acceso

- URL: `https://www.sii.cl/destacados/transparencia/F2890_01-12-2026.zip` (enlazado desde [SII Transparencia](https://www.sii.cl/destacados/transparencia/index.html), sección 5).
- Sin login, sin captcha. `Content-Length` 85.227.567 bytes (85 MB); `Last-Modified` 3 de diciembre de 2026.
- Contiene un único archivo `F2890_01-12-2026.txt` de 418 MB, texto separado por punto y coma, fin de línea CRLF.
- El nombre lleva la fecha de corte, así que la URL cambia en cada publicación: un conector debe leer el enlace vigente desde la página de Transparencia, no fijar la URL.
- No se encontró junto al archivo ningún documento de términos de uso, licencia ni diccionario de datos.

## Estructura

Cabecera literal: `COMUNA;MANZANA;PREDIO;FECHA_INSCRIPCION;FECHA_ESCRITURA;MONTO_PESOS;MONTO_UF`

- `COMUNA`: nombre en mayúsculas sin tildes (por ejemplo `NUNOA`, `VINA DEL MAR`, `CONCEPCION`). No trae código de comuna ni región.
- `MANZANA` + `PREDIO`: el rol de avalúo del SII. Es la llave para cruzar con el Detalle Catastral.
- `FECHA_INSCRIPCION`, `FECHA_ESCRITURA`: formato `AAAAMMDD`.
- `MONTO_PESOS`, `MONTO_UF`: monto de la transferencia. Uno de los dos suele venir vacío.
- No contiene nombre ni RUT de comprador o vendedor, ni dirección, ni superficie, ni tipo de propiedad, ni destino. Es decir: no trae datos personales directos y tampoco los atributos necesarios para tasar.

## Perfil

- 9.259.761 filas de datos; 0 filas mal formadas.
- Montos: 4.080.652 solo en pesos; 3.554.574 solo en UF; 370.816 con ambos; 1.253.719 (13,5%) con ambos campos vacíos (20,2% si se cuentan también los ceros, ver más abajo).
- Fecha de escritura más reciente: 27-11-2026. Fecha de inscripción más reciente: 30-11-2026.
- Cobertura temporal real desde 1998 (146.360 escrituras ese año; antes de 1998 solo unos miles por año).
- Escrituras por año: 2019: 408.239 · 2020: 343.751 · 2021: 467.302 · 2022: 395.748 · 2023: 339.284 · 2024: 347.444 · 2025: 348.488 · 2026 (parcial): 237.974.
- Inscripciones 2026 por mes: entre 25.000 y 32.000 de enero a octubre; 22.038 en noviembre. El rezago de publicación es por tanto de semanas, no de trimestres.
- Calidad: 16.451 filas tienen año de escritura fuera de 1990–2026 y hay decenas de fechas de inscripción imposibles (por ejemplo `220311`, `50907`). Hace falta validación de fechas en la ingesta.
- 345 comunas con al menos una escritura desde 2024.
- Volumen de escrituras desde 2024 en comunas de las regiones prioritarias: Las Condes 39.498 · Ñuñoa 39.351 · La Florida 28.386 · Providencia 22.538 · Viña del Mar 17.851 · Concepción 17.592 · Talca 14.702 · Puente Alto 12.895 · Valparaíso 11.899 · Maipú 10.359 · San Pedro de la Paz 8.464 · Curicó 6.130.

## Lo que esto implica y lo que no

- Existe una fuente oficial, gratuita y a nivel de propiedad de **precios efectivos de transferencia**, con rezago de pocas semanas. Esto cambia la premisa de que un entrante solo puede trabajar con precios de publicación.
- El archivo por sí solo no permite tasar: falta superficie, tipo, año y ubicación. Esos atributos están en el **Detalle Catastral** del SII (por rol: dirección, destino, superficie de terreno, avalúo; por línea de construcción: m², año, material, calidad), que se descarga por comuna pero **detrás de login con RUT y Clave Tributaria**. El cruce se hace por comuna + manzana + predio.
- Ni el F2890 ni el Detalle Catastral traen dormitorios, baños, piso ni orientación.
- Ventas conjuntas (VERIFICADO por conteo, interpretación propia): entre las escrituras de 2025 con monto positivo (335.390 filas), **72.965 filas (21,8%) comparten comuna, manzana, fecha de escritura y monto exacto con al menos otra fila**. Lo más probable es que el monto total de una venta conjunta (departamento + estacionamiento + bodega, o varios lotes) se repita en cada rol, no que se reparta. Usar el monto fila a fila inflaría el UF/m² de bodegas y estacionamientos y duplicaría el valor de la operación; hay que agrupar por operación antes de calcular precios. Un tercero que usa el archivo declara excluir "ventas en conjunto" ([PropiedadesYa metodología](https://propiedadesya.com/metodologia)).
- Montos nulos o cero: contando también los `0` y `0.00`, **1.869.267 filas (20,2%) del total no tienen monto positivo**; en las escrituras de 2025 son 13.098 (3,8%), así que el problema se concentra en años antiguos. Además 14.608 filas de 2025 tienen monto entre 0 y 100 UF, incompatible con una vivienda a precio de mercado (derechos, cuotas, bodegas o actos no comerciales).
- Sin verificar: qué tipo de actos incluye (compraventas, adjudicaciones, herencias, aportes). Las filas sin monto y los montos muy bajos sugieren que no todo son compraventas a precio de mercado; se requieren filtros.
- Sin verificar: base legal y permanencia de la publicación. La Corte Suprema consideró reservados los datos del F2890 en 2019 (ver `fuentes_publicas_oficiales.md`); el riesgo de que el SII retire o cambie el archivo es real y la arquitectura debe conservar las copias descargadas con su fecha.
