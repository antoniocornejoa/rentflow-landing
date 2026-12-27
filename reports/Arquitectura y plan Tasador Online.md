# Arquitectura propuesta y plan de implementación

Documento complementario del informe de investigación (`Viabilidad Tasador Online Chile.md`). Aquí va lo que se propone construir y en qué orden. Nada de esto está implementado todavía.

Fecha: 27 de diciembre de 2026.

## 1. Lo que la investigación cambia respecto del encargo original

| Supuesto del encargo | Lo que se encontró | Decisión propuesta |
|---|---|---|
| Los datos vendrán de portales (Portalinmobiliario, Yapo, Chilepropiedades, TOCTOC) | Ninguno ofrece API para leer avisos de terceros con fines comerciales. Sus términos prohíben copiar, almacenar o derivar estadísticas sin autorización escrita | No se construyen conectores de portales en el MVP. Quedan definidos en la arquitectura como "pendiente: requiere convenio" |
| Solo habrá precios de publicación; el precio efectivo es inaccesible | El SII publica un archivo abierto con 9,26 millones de transferencias (rol, fechas, monto), actualizado hasta noviembre de 2026. Verificado por inspección directa | El motor se entrena y se valida con **precios efectivos de transferencia**. Es mejor base que la que pedía el encargo |
| El sistema conocerá dormitorios, baños, piso y orientación de los comparables | Las fuentes oficiales no traen esos atributos. Sí traen superficie construida y de terreno, año, materialidad, calidad y destino (con estacionamientos y bodegas como roles separados) | El usuario ingresa dormitorios, baños, piso y orientación, pero el modelo v1 **no los usa** y el informe lo dice. Se incorporan cuando exista una fuente lícita que los traiga |
| Arriendo, rentabilidad y tiempo de venta saldrán de los mismos datos | No existe fuente oficial de arriendos ni de tiempos de venta; ambos dependen de avisos | Quedan marcados como pendientes en el MVP, visibles y explicados, no simulados |
| La Ley 21.719 de datos personales ya rige | Fue postergada al 15 de octubre de 2027 (Ley 21.855). Hasta entonces rige la Ley 19.628 | Se diseña desde el inicio para la ley nueva; no hay urgencia regulatoria que bloquee el MVP |
| El nombre será TasadorOnline.cl | El dominio está registrado por un tercero hasta febrero de 2027 y el término es genérico | Hay que elegir otro nombre antes de publicar |

La consecuencia de fondo: la ventaja no puede ser el acceso a datos, porque los mismos archivos del SII están al alcance de todos y al menos un tercero ya los usa. La ventaja tiene que estar en lo que ningún competidor chileno publica hoy: error medido por comuna y tipología, intervalos de confianza reales en vez de una banda fija, y negarse a estimar cuando no hay evidencia.

## 2. Arquitectura

```
                 Usuario (web, móvil)
                        |
              Next.js + TypeScript + Tailwind        (Vercel)
              landing · flujo de tasación · resultado · panel admin
                        |
                   API REST (FastAPI, Python)        (contenedor Docker)
        ---------------------------------------------------
        |  tasaciones  |  propiedades  |  informes PDF  |  admin  |
        ---------------------------------------------------
              |                  |                  |
     Motor de valorización   PostgreSQL + PostGIS   Almacenamiento S3
     (comparables + modelo)   (Supabase)            (PDF, modelos, copias
              |                  ^                   de archivos fuente)
              |                  |
        Modelos entrenados   Ingesta (tareas Python programadas)
        fuera de línea       conectores independientes por fuente
```

| Componente | Tecnología | Por qué |
|---|---|---|
| Frontend | Next.js, TypeScript, Tailwind | Lo pedido; un solo proyecto para sitio público y panel |
| Mapa | MapLibre GL con teselas vectoriales propias (PMTiles) o un proveedor de bajo costo | A escala, los mapas son el principal costo variable: Mapbox o Google cuestan miles de dólares al mes donde MapLibre cuesta casi cero |
| Búsqueda de dirección | Autocompletado sobre nuestra propia tabla de direcciones del catastro (PostgreSQL `pg_trgm`), con geocodificador externo solo como respaldo | Evita pagar por geocodificación y además devuelve el rol, que permite precargar superficie y año |
| API | FastAPI | Mismo lenguaje que el motor; evita un servicio aparte para el modelo |
| Base de datos | PostgreSQL + PostGIS en Supabase | Búsqueda espacial de comparables, autenticación y almacenamiento en un solo proveedor |
| Motor | scikit-learn + LightGBM, entrenado fuera de línea; el servicio solo carga el modelo | Sin infraestructura de ML dedicada |
| Ingesta | Scripts Python con una interfaz común por conector, ejecutados por tarea programada | Agregar una fuente es agregar un módulo |
| PDF | HTML a PDF en el servidor (Chromium vía Playwright) | Mismo diseño que la página de resultado; sin costo por documento |
| Redis | No al inicio | El límite de uso se resuelve en PostgreSQL o con un servicio gestionado cuando el tráfico lo pida |

Costo de infraestructura estimado para el MVP: 45 a 85 dólares al mes, según precios de lista consultados el 27 de diciembre de 2026. No incluye datos licenciados, asesoría legal ni comisiones de pago.

## 3. Modelo de datos

Principio: los datos públicos (propiedades, transferencias, índices) viven separados de los privados (usuarios, tasaciones, pagos), y todo registro de mercado guarda de dónde vino.

**Datos de mercado**

- `fuente`: identificador, nombre, tipo (`oficial`, `convenio`, `usuario`), estado (`activa`, `pendiente`, `deshabilitada`), base de uso (licencia o término aplicable), última ejecución.
- `captura`: cada ejecución de un conector: fuente, fecha, archivo de origen guardado, filas leídas, aceptadas y rechazadas con motivo.
- `predio`: una fila por rol SII. Comuna, manzana, predio, dirección original y normalizada, coordenadas (PostGIS), destino, superficie de terreno, superficie construida, año, materialidad, calidad, avalúo total y exento, contribución semestral, fuente, fecha de captura.
- `transferencia`: precio **efectivo**. Rol, fecha de escritura, fecha de inscripción, monto en pesos, monto en UF, UF calculada a la fecha de escritura, identificador de operación, estado (`válida`, `sin_monto`, `monto_atípico`, `venta_conjunta_accesoria`, `fecha_inválida`), fuente, captura.
- `operacion`: agrupa las transferencias que son una misma venta (misma comuna, manzana, fecha y monto). Guarda la unidad principal y las accesorias (estacionamientos, bodegas), para no contar el monto varias veces.
- `aviso`: precio **publicado**. Misma forma que pide el encargo (fuente, fecha de captura, identificador de origen, dirección normalizada, coordenadas, precio, superficies, características, estado, huella para duplicados). La tabla existe desde el primer día y parte vacía.
- `indice_precio`: series por zona y trimestre (Banco Central y las calculadas internamente por comuna).
- `uf_diaria`, `comuna` (con equivalencia entre código SII, código INE y nombre), `sector` (zonas de análisis dentro de una comuna).

**Datos del producto**

- `usuario`, `organizacion`, `plan`, `suscripcion` (preparada para pagos, sin cobro activo).
- `tasacion`: usuario, predio (si se identificó), características declaradas, resultado (valor central, límite inferior y superior, UF/m², nivel de confianza), versión del modelo, fecha de los datos, metodología aplicada.
- `tasacion_comparable`: los comparables usados en cada tasación, con peso y ajustes, para que cada resultado sea reproducible y revisable.
- `informe`: PDF generado, ubicación en almacenamiento.
- `modelo_version` y `evaluacion_modelo`: métricas por comuna y tipología de cada versión.
- `auditoria`: quién hizo qué y cuándo, en acciones sensibles.

## 4. API

Pública (con límite de uso por IP y por cuenta):

- `GET /direcciones?q=` autocompletado; devuelve dirección, comuna, coordenadas y rol cuando existe.
- `GET /predios/{id}` características conocidas del predio, para precargar el formulario.
- `POST /tasaciones` recibe ubicación y características; devuelve el resultado completo o una negativa explicada.
- `GET /tasaciones/{id}` resultado; el detalle de comparables y evolución depende del plan.
- `POST /tasaciones/{id}/informe` genera el PDF.
- `GET /sectores/{id}/evolucion` serie de precios del sector.
- `GET /cobertura` comunas y tipologías donde el modelo está habilitado, con su error medido.
- `GET /indicadores/uf`.

Administración (requiere rol): fuentes y capturas, importación de CSV y Excel, calidad de datos, duplicados, tasaciones realizadas, errores del modelo, cobertura territorial, usuarios y conversiones.

La API para integraciones del plan Profesional es la misma API pública con credenciales por organización; no se construye una segunda.

## 5. Motor de valorización

**Datos de entrenamiento.** Cada fila es una operación de compraventa con precio efectivo, cruzada con el catastro por rol. Variable objetivo: UF por m² construido a la fecha de escritura. La única evidencia chilena disponible indica que modelar UF/m² da menos error que modelar el precio total.

**Limpieza antes de modelar.** Se descartan transferencias sin monto, fechas imposibles y montos incompatibles con una compraventa a precio de mercado. Las ventas conjuntas se agrupan en una operación: el monto se asigna a la unidad principal y se registra que incluye estacionamientos o bodegas. Los estacionamientos y bodegas vendidos solos forman su propio conjunto, que permite valorarlos por separado con evidencia real.

**Tres capas.**

1. *Comparables.* Ventas efectivas de propiedades del mismo destino y tipología, ordenadas por una medida de disimilitud que combina distancia, superficie, año y calidad. Cada comparable se lleva a la fecha de hoy con el índice de precios de su zona.
2. *Modelo estadístico.* Regresión hedónica como línea base interpretable y LightGBM como modelo principal, con variables de ubicación (coordenadas, celdas H3, distancia a metro y servicios desde OpenStreetMap, datos del Censo por manzana). Un modelo por tipología; por comuna solo donde haya volumen suficiente, y agrupado en el resto.
3. *Combinación.* El valor central pondera modelo y comparables según cuánta evidencia cercana exista.

**Incertidumbre.** El intervalo sale de predicción conformal calibrada con ventas que el modelo no vio, no de una banda fija. Los niveles de confianza propuestos (alto, medio, bajo, sin estimación) se definen por el ancho del intervalo y el número de comparables, y son una propuesta a calibrar con datos: no existe un umbral normativo.

**Pocos comparables.** El radio se amplía por pasos (por ejemplo 300 m, 600 m, 1.200 m, comuna) y la ventana de tiempo también (12, 24, 36 meses). Cada ampliación baja el nivel de confianza. Si aun así no hay evidencia, el sistema no entrega un número y explica por qué.

**Inteligencia artificial.** Normalización de direcciones contra el catastro, detección de anomalías en las transferencias y redacción de la explicación del resultado a partir de los comparables y ajustes ya calculados. Un modelo de lenguaje nunca fija el valor.

**Lo que siempre se muestra.** Valor central, intervalo, número de comparables, fecha de los datos, metodología, y que la base son precios de transferencia registrados en el SII, no precios de aviso.

## 6. Estrategia de adquisición de datos

| Fase | Fuente | Acceso | Estado |
|---|---|---|---|
| 1 | SII, transferencias (F2890) | Descarga directa, gratuita, sin login | Verificado; conector implementable ya |
| 1 | SII, Detalle Catastral por comuna | Descarga oficial con Clave Tributaria, o compra por comuna a un revendedor (0,5 a 1 UF) | **Depende de ti**: ver sección 10 |
| 1 | SII, cartografía predial | Descarga por comuna; sin licencia publicada | A verificar en la Etapa 0 |
| 1 | UF y series del Banco Central | API gratuita con registro | Implementable |
| 2 | INE (Censo 2024 por manzana, permisos de edificación) | Descarga abierta, licencia CC BY-SA 4.0 | Implementable; revisar la obligación de compartir adaptaciones |
| 2 | OpenStreetMap | Extracto de Chile, licencia ODbL con atribución | Implementable |
| 3 | Datos aportados por usuarios y corredores (CSV, Excel, feed XML) | Con consentimiento explícito | Importador en el panel admin |
| 4 | Portales y datos de mercado licenciados | Solo con convenio escrito | Pendiente; gestión comercial, no técnica |

Cada archivo descargado se conserva con su fecha. Es la protección frente al riesgo de que el SII retire o cambie la publicación de transferencias, cuya base legal no se pudo identificar.

## 7. Estado previsto de cada resultado pedido

| Resultado | En el MVP | Motivo |
|---|---|---|
| Valor en UF y en pesos, UF/m², rango | Funcional | Datos de transferencias y catastro |
| Nivel de confianza | Funcional | Calibrado con ventas reales |
| Comparables cercanos | Funcional | Ventas efectivas, sin dirección exacta si la revisión legal lo aconseja |
| Evolución de precios del sector | Funcional | Calculada desde las transferencias, por comuna y sector |
| Mapa | Funcional | |
| Informe PDF | Funcional | |
| Avalúo fiscal y contribuciones | Funcional | Vienen en el catastro |
| DFL2 | Pendiente | No hay forma documentada de verificarlo por rol |
| Estimación de arriendo y rentabilidad | Pendiente | No hay fuente lícita de arriendos |
| Tiempo estimado de comercialización | Pendiente | Requiere historial de avisos |
| Ajuste por dormitorios, baños, piso, orientación | Pendiente | Los datos oficiales no los traen |
| Terrenos, oficinas y locales comerciales | Solo comparables, sin valor puntual | Mercado delgado y heterogéneo; se habilita valor si la validación lo respalda |

Lo pendiente aparece en la interfaz identificado como tal, con la razón. Ningún botón decorativo.

## 8. Plan por etapas

Cada etapa termina con algo verificable y no se pasa a la siguiente sin cumplirlo.

**Etapa 0. Comprobar la base de datos (antes de cualquier interfaz).**
Cargar las transferencias y el catastro de una comuna piloto y medir: qué porcentaje de las transferencias recientes cruza con un predio con superficie, cuántas operaciones limpias quedan por tipología, y de dónde salen las coordenadas. Si el cruce es bajo o la superficie no es confiable, se replantea el proyecto antes de gastar en el resto.

**Etapa 1. Ingesta.**
Conectores de transferencias, catastro, UF e índices; agrupación de ventas conjuntas; reglas de calidad; tablas de fuentes y capturas; carga de las comunas piloto.

**Etapa 2. Motor y validación.**
Línea base hedónica, LightGBM, comparables, intervalos. La validación (Entregable 4) se adelanta a esta etapa: MAE, MAPE, mediana del error, sesgo, porcentaje dentro de ±10% y ±20%, todo por comuna y tipología, con separación temporal y por bloques espaciales, porque una separación al azar exagera la precisión. Una comuna y tipología solo se habilita en el producto si su error medido se puede publicar.

**Etapa 3. MVP web.**
Landing, búsqueda de dirección y en mapa, confirmación de características, resultado con mapa y comparables, PDF. Equivale al Entregable 3.

**Etapa 4. Cuentas y panel administrativo.**
Autenticación, límites de uso, auditoría, importación de CSV y Excel, calidad de datos, duplicados, errores del modelo, cobertura.

**Etapa 5. Modelo comercial.**
Planes y restricciones por plan sin cobro. Pagos solo después de validar el producto; la opción local con tarifas públicas y cobro recurrente es Flow.

**Etapa 6. Herramientas de inversión.**
Simulador hipotecario y comparación entre comunas (no dependen de datos nuevos). Arriendo, rentabilidad y detección de oportunidades cuando exista una fuente de arriendos y avisos.

## 9. Seguridad y cumplimiento

- No se almacenan nombres ni RUT de propietarios; las fuentes elegidas no los traen.
- Dirección más valor estimado, ligados a una cuenta, se tratan como dato personal.
- Política de privacidad versionada, consentimiento explícito para usar datos aportados, y canal para ejercer derechos, diseñados para la Ley 21.719 aunque rija desde octubre de 2027.
- Límite de uso por IP y por cuenta, verificación anti-bots en el formulario, roles separados para administración, registro de auditoría.
- Texto fijo en resultado e informe: es una estimación automática de mercado, no una tasación bancaria ni profesional, con sus fuentes y limitaciones.
- Antes del lanzamiento comercial conviene una opinión de un abogado chileno sobre la reutilización comercial de los archivos del SII, que no publican licencia.

## 10. Decisiones que necesito de ti

1. **Estrategia de datos.** ¿Apruebas basar el producto en transferencias y catastro del SII, dejando los portales para convenios futuros?
2. **Detalle Catastral.** Es el único insumo que no puedo obtener: exige iniciar sesión en el SII. Opciones: lo descargas tú para las comunas piloto con tu Clave Tributaria (gratis) y subes los archivos, o se compra por comuna a un revendedor. No me envíes la clave por este chat.
3. **Repositorio.** Esta sesión está sobre `rentflow-landing`, que es otro producto. Recomiendo un repositorio nuevo para el tasador.
4. **Comunas piloto.** Decidido el 27-12-2026: el foco es **Talca y todo el Gran Santiago**. Se parte con Talca (14.699 escrituras desde 2024, casi todas con monto) y Santiago Centro (27.878). El SII divide la comuna de Santiago en tres archivos: Santiago Centro, Santiago Oeste (8.415) y Santiago Sur (9.213). Después se amplía al resto del Gran Santiago, donde Las Condes, Ñuñoa, La Florida y Providencia tienen más de 22.000 escrituras cada una. La propuesta inicial incluía además Viña del Mar y Concepción, que quedan para una fase posterior.
5. **Nombre.** `tasadoronline.cl` no está disponible.
6. **Consulta legal.** El informe de investigación pone como primera condición una opinión de abogado sobre la reutilización comercial de los archivos del SII. Puede correr en paralelo a las Etapas 0 a 2, que no publican nada; debe estar resuelta antes de la Etapa 3.
