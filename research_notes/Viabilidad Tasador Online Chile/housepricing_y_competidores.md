# HousePricing y panorama competitivo de la valorización inmobiliaria online en Chile (estado a diciembre 2026)

> Notas de investigación. Fecha de consulta de todas las fuentes web: 27-dic-2026. "Afirma / declara" = dicho por la propia empresa, sin verificación independiente. Precios en CLP salvo indicación. Cuando un dato viene solo de un snippet de buscador (la página devolvió 403 o bloqueo anti-bot) se marca **[snippet, no verificado en la página]**.

---

## 1. HousePricing: qué ofrece, a quién, a qué precio, con qué datos y con qué precisión declarada

### Takeaway
HousePricing (housepricing.cl) es hoy un SaaS principalmente B2B (corredores, tasadores, banca/empresas) con capa freemium B2C: informe de tasación automático (venta + arriendo, rango, UF/m², cap rate, plusvalía, tiempo de venta, comparables de avisos y de compraventas inscritas), informe de antecedentes SII, mapa, paneles de mercado y API, con precios públicos desde $11.990 por informe y planes de $37.990 y $89.990/mes. Sus cifras de precisión ("+90%", "98%", "<5% vs. tasación bancaria") son declaraciones propias, inconsistentes entre sí y sin metodología publicada; no se encontró financiamiento ni rondas divulgadas.

### Cited Findings

**Producto y flujo**
- El sitio describe el producto central como "Conoce el valor de una propiedad en segundos con un informe de tasación con respaldo y análisis de mercado"; el flujo es de 3 pasos: ingresar dirección o rol → "Algoritmo avanzado" → informe. Cifras de portada: "+100K" propiedades tasadas, "+700" profesionales, "<10 seg" por informe. — [HousePricing home](https://www.housepricing.cl/)
- Módulos ofrecidos: (a) Informe de tasación; (b) Informe de Antecedentes (catastro SII, avalúo fiscal, superficies, geolocalización, detalle constructivo, transacciones previas); (c) Mapa Inmobiliario (transacciones del Conservador, análisis por polígono, detalle catastral); (d) Paneles de Inteligencia de Mercado (UF/m², precios de cierre, volúmenes, alertas); (e) Calculadora de Rentabilidad (TIR), etiquetada como "nueva"; (f) buscador de propiedades ("236.137 avisos en venta y arriendo en 326 comunas") y buscador de corredores; (g) páginas de mercado por zona; (h) marca propia del corredor en el informe; (i) API y tasaciones en bulk (plan Empresa). — [HousePricing home](https://www.housepricing.cl/)
- Tipos de propiedad declarados: departamentos, casas, terrenos, oficinas, locales comerciales, bodegas y estacionamientos; "HousePricing funciona en todo Chile". — [HousePricing FAQ](https://www.housepricing.cl/preguntas-frecuentes/)

**Contenido del informe de tasación (ejemplo público real: depto 1D/1B en Ñuñoa, fecha 12/08/2026)**
- Datos de la propiedad: dirección, mapa (Mapbox), superficie útil/total, programa, estacionamiento y bodega, año, piso, orientación, gastos comunes, amenities; bloque SII con rol, avalúo fiscal, m² construidos, y última transacción (UF 3.511 el 23/09/2021). Contribuciones no aparecen en el ejemplo. — [Ejemplo informe HousePricing](https://www.housepricing.cl/ejemplos/informe-de-tasacion/)
- Valorización: venta estimada UF 3.721 (~$151.984.237); arriendo estimado UF 13,52/mes; UF/m² 103,36; cap rate 4,36% (ingreso anual de arriendo / precio de venta); rango de venta UF 3.349–4.093; rango de arriendo UF 12,04–14,94; explicación de qué empuja al mínimo (mal estado, terminaciones básicas) o al máximo (remodelación completa). **No se muestra un nivel de confianza explícito.** — [Ejemplo informe HousePricing](https://www.housepricing.cl/ejemplos/informe-de-tasacion/)
- Plusvalía: serie histórica de valor de venta (2016–2026) y de arriendo (2022–2026), y tabla comparativa propiedad vs. comuna vs. país a 10, 5, 4 y 2 años. — [Ejemplo informe HousePricing](https://www.housepricing.cl/ejemplos/informe-de-tasacion/)
- Tiempo de comercialización: 204 días para venta y 25 días para arriendo al precio recomendado, con tablas de sensibilidad de −10% a +10% (venta: 116 días a UF 3.349 hasta 614 días a UF 4.093). — [Ejemplo informe HousePricing](https://www.housepricing.cl/ejemplos/informe-de-tasacion/)
- "Competitividad": días en mercado y oferta disponible del segmento (misma tipología/zona) en los últimos 3 años, con gráficos mensuales. — [Ejemplo informe HousePricing](https://www.housepricing.cl/ejemplos/informe-de-tasacion/)
- Comparables: 20 avisos de venta y 18 de arriendo (fecha, usado/nuevo, precio publicado, tasación HP, UF/m², m², año, programa; el año marcado ** se estima a partir de fotos); más 20 compraventas "CBR" de propiedades similares (rol, dirección, fecha, precio UF, UF/m², m², año, materialidad) y 28 ventas inscritas en el mismo edificio; mapas de cada set; descarga en PDF. — [Ejemplo informe HousePricing](https://www.housepricing.cl/ejemplos/informe-de-tasacion/)
- La página del ejemplo no incluye un disclaimer legal formal (solo notas explicativas y enlaces a T&C). El FAQ sí aclara: "Como toda tasación, representan una estimación del valor de mercado, no un precio garantizado de cierre" y que no sustituye una tasación bancaria, que "requiere una visita presencial realizada por un profesional acreditado". — [Ejemplo informe](https://www.housepricing.cl/ejemplos/informe-de-tasacion/); [HousePricing FAQ](https://www.housepricing.cl/preguntas-frecuentes/)

**Gratis vs. pagado y planes (precios con IVA incluido, página de precios a dic-2026)**
- Plan Gratis ($0, 1 usuario, sin tarjeta): 2 informes de antecedentes/mes y 100 búsquedas de mapa/mes; informes de tasación se compran sueltos a $11.990. FAQ: "Tu primera tasación es gratis"; el plan gratis no incluye el PDF del informe de tasación. — [HousePricing precios](https://www.housepricing.cl/precios/); [HousePricing FAQ](https://www.housepricing.cl/preguntas-frecuentes/)
- Cambio reciente del freemium: las cuentas creadas antes del 24-dic-2026 conservan las tasaciones mensuales del Plan Gratis solo hasta su última renovación, a más tardar el 24-feb-2027 (es decir, HousePricing está recortando las tasaciones gratuitas recurrentes). — [HousePricing precios](https://www.housepricing.cl/precios/)
- Informe suelto: $11.990. Packs (validez 365 días, sin renovación automática, no incluyen antecedentes ni mapa): 3 por $29.990; 5 por $42.990; 10 por $72.990. — [HousePricing precios](https://www.housepricing.cl/precios/)
- Plan Básico: $37.990/mes (promocional $32.292; anual $387.498, −15%); 1 usuario; 20 tasaciones/mes, 10 informes de tasación/mes, 20 informes de antecedentes/mes, 500 búsquedas de mapa; Panel de Ofertas Publicadas; personalización del informe; informe adicional $4.990. — [HousePricing precios](https://www.housepricing.cl/precios/)
- Plan Profesional: $89.990/mes (promocional $76.492; anual $917.898, −15%); 5 usuarios; 60 tasaciones, 30 informes de tasación, 60 antecedentes/mes, 1.500 búsquedas de mapa; **Panel de Ventas Reales (CBR) solo desde este plan**; informe adicional $4.990. — [HousePricing precios](https://www.housepricing.cl/precios/)
- Plan Empresa: "A medida"; informes según necesidad, mapa ilimitado, **API y tasaciones en bulk solo en este plan**, paneles de inteligencia. FAQ: el acceso API "se evalúa caso a caso, según el volumen y el tipo de uso". Existe documentación en /api/v2/docs/. — [HousePricing precios](https://www.housepricing.cl/precios/); [HousePricing FAQ](https://www.housepricing.cl/preguntas-frecuentes/); [HousePricing home](https://www.housepricing.cl/)
- Medios de pago: tarjetas; transferencia para Profesional/Empresa; boleta y factura. Los informes de suscripción no se acumulan; los de packs sí (1 año). — [HousePricing precios](https://www.housepricing.cl/precios/)
- Histórico: en octubre 2022 la prensa describía el tasador como "100% gratuito". — [Diario Estrategia, 24-oct-2022](https://www.diarioestrategia.cl/texto-diario/mostrar/3939539/tasacion-propiedades-plataforma-digital-hace-tiempo-record-intermediarios)

**Clientes y segmento**
- El FAQ de portada dice que está "pensado principalmente para corredores de propiedades, tasadores y empresas", aunque "cualquier persona puede usarlo". — [HousePricing home](https://www.housepricing.cl/)
- Logos de "confían en HousePricing": Assetplan, Banco Falabella, Ministerio de Bienes Nacionales, Fuenzalida, REMAX, Century 21, La Casa de Juana, Ventana Urbana, Grupo Premium. El sitio no describe la naturaleza de cada relación. — [HousePricing home](https://www.housepricing.cl/)
- Una nota de prensa afirma que Banco Falabella usó HousePricing para revalorizar su cartera de propiedades **[snippet, no verificado en la página; la fuente (The Clinic / EcosistemaStartup, 2025) devolvió 403]**. — [The Clinic, 1-jul-2025](https://www.theclinic.cl/2025/07/01/housepricing-startup-chilena-valora-tu-propiedad/); [EcosistemaStartup](https://ecosistemastartup.com/?p=38756)

**Fuentes de datos y metodología declaradas**
- Portada: "Datos oficiales del Conservador, del SII y de portales inmobiliarios"; "millones de transacciones reales". — [HousePricing home](https://www.housepricing.cl/)
- FAQ: la tasación combina "Información pública del Conservador de Bienes Raíces (CBR)", "Publicaciones inmobiliarias" y "Modelos estadísticos y de machine learning desarrollados por HousePricing". No nombra portales específicos ni frecuencia de actualización. — [HousePricing FAQ](https://www.housepricing.cl/preguntas-frecuentes/)
- La página pública de mercado atribuye las compraventas y el avalúo fiscal al **SII** (no menciona CBR), los arriendos/días en mercado/precios publicados a portales inmobiliarios, y la tasa hipotecaria (4,1%, nov-2026) al Banco Central; actualización mensual; licencia CC BY 4.0. Metodología: medianas de compraventas SII (nuevas y usadas) con monto válido, excluyendo ventas entre parientes; dormitorios y superficie de deptos son estimaciones de modelo. — [HousePricing Mercado Chile](https://www.housepricing.cl/mercado/chile/)
- Prensa oct-2024: modelos propios incluyendo K-Nearest Neighbors (tamaño, año, ubicación y datos adicionales); deduplicación de avisos; estimación del año de construcción a partir de imágenes cuando falta; monitoreo de "más de 200.000" avisos diarios; datos históricos de ventas "del SII"; respuesta en ~5 segundos. — [Portal Innova, 16-oct-2024](https://portalinnova.cl/plataforma-combate-el-sobreprecio-en-los-arriendos-y-ventas-de-propiedades/)
- Prensa oct-2022: "nuestro sitio analiza la data de las publicaciones de los portales más grandes de Chile" (en esa fecha no se mencionaban transacciones). — [Diario Estrategia, 24-oct-2022](https://www.diarioestrategia.cl/texto-diario/mostrar/3939539/tasacion-propiedades-plataforma-digital-hace-tiempo-record-intermediarios)

**Precisión declarada (todas son afirmaciones de la empresa; ninguna trae metodología ni desglose)**
- Dic-2026, sitio: "En el sector habitacional nuestro algoritmo tiene +90% de precisión con precios finales de cierre". No define la métrica. — [HousePricing home](https://www.housepricing.cl/)
- Oct-2024, prensa: "tasa de precisión de 98%". — [Portal Innova, 16-oct-2024](https://portalinnova.cl/plataforma-combate-el-sobreprecio-en-los-arriendos-y-ventas-de-propiedades/)
- Oct-2022, prensa: la tasación "suele desviarse menos de un 5%" respecto de la tasación bancaria final; el CEO la llama "la más precisa del mercado". — [Diario Estrategia, 24-oct-2022](https://www.diarioestrategia.cl/texto-diario/mostrar/3939539/tasacion-propiedades-plataforma-digital-hace-tiempo-record-intermediarios)
- En el informe de ejemplo, el estimado HP (103,36 UF/m²) queda ~1% sobre el promedio de las 20 compraventas comparables (102,3 UF/m²; rango 85,71–111,22). — [Ejemplo informe HousePricing](https://www.housepricing.cl/ejemplos/informe-de-tasacion/)

**Datos de mercado que publica gratis (lanzamiento dic-2026)**
- El 17-dic-2026 la prensa informó el lanzamiento de un sitio gratuito de mercado (www.housepricing.cl/mercado/chile/) con 1.342 páginas (país, regiones, comunas, barrios), y que la empresa trabaja en una herramienta de IA para incorporar antecedentes como el estado de conservación **[snippet, no verificado en la página: G5 devolvió pantalla anti-bot]**. — [G5 Noticias, 17-dic-2026](https://g5noticias.cl/2026/12/17/lanzan-plataforma-gratuita-que-permite-conocer-cuanto-cuesta-realmente-comprar-o-arrendar-una-vivienda-en-chile/)
- Cifras nacionales publicadas (casas y deptos, datos 2025, "Actualizado diciembre 2026"): 43,7 UF/m² pagado (+1,4% vs 2024; +10% vs 2020); precio típico 2.450 UF; RM 56,9 UF/m² (más alta) y Maule 27,4 UF/m² (más baja); cap rate bruto 4,9%; arriendo 3D $680 mil; **"Lo escriturado quedó 11% bajo lo publicado en propiedades comparables"** (también 11% en 2024); usadas tardaron 98 días en venderse (109 un año antes). — [HousePricing Mercado Chile](https://www.housepricing.cl/mercado/chile/)
- Volumen: 173.515 ventas inscritas en 2025 (179.497 en 2024; 182.109 en 2020); RM 71.194 (41% del total). La base de precios usa 134.491 compraventas (la página no explica la diferencia). Se excluyen regiones con <20 ventas con precio. — [HousePricing Mercado Chile](https://www.housepricing.cl/mercado/chile/)

**Empresa**
- Fundada en 2020 por Matías Echeverría (ingeniero civil industrial), plataforma SaaS que estima valor de mercado en menos de 10 segundos **[snippet; The Clinic devolvió 403]**. Portal Innova lo cita como "CEO y cofundador" (no se identificaron los demás cofundadores). — [The Clinic, 1-jul-2025](https://www.theclinic.cl/2025/07/01/housepricing-startup-chilena-valora-tu-propiedad/); [Portal Innova, 16-oct-2024](https://portalinnova.cl/plataforma-combate-el-sobreprecio-en-los-arriendos-y-ventas-de-propiedades/)
- HousePricing también hace PR con estudios de mercado (p. ej. ranking de comunas donde más subió el precio, cubriendo 200+ comunas) **[snippet]**. — [Diario Financiero, Señal DF](https://www.df.cl/senal-df/el-deal/cuales-son-las-20-comunas-donde-mas-subio-el-precio-de-las-viviendas)

### Inferences
- El "rango" de venta del informe de ejemplo (UF 3.349–4.093 sobre UF 3.721) equivale exactamente a ±10% del valor central (3.721×0,9=3.349; ×1,1=4.093), y se explica como ajuste por estado de conservación. Parece una banda fija/heurística, no un intervalo de confianza derivado del modelo ni de la dispersión de comparables. Sumado a que el informe no muestra nivel de confianza, hay espacio para diferenciarse con intervalos y scores de confianza genuinos y explicados.
- Las tres cifras de precisión (<5% vs. tasación bancaria en 2022; 98% en 2024; "+90% con precios de cierre" en 2026) miden cosas distintas y no son comparables; la más reciente es la más conservadora. Ninguna equivale a un MAPE/mediana de error publicado por comuna o tipología.
- "Comparables CBR" probablemente se nutren de datos de compraventas obtenidos vía SII (la página de mercado atribuye las compraventas al SII, y la prensa de 2024 habla de ventas históricas "del SII"); el marketing los llama "Conservador"/"CBR". Esto sugiere que la fuente de precios de transacción accesible en la práctica es la data SII de compraventas inscritas, no un feed directo de los Conservadores. (Validar con el investigador de fuentes de datos.)
- La trayectoria es: 2022 tasador B2C gratuito basado en avisos → 2024 incorporación de transacciones → 2026 SaaS B2B con paywall, API y recorte del freemium (24-dic-2026). El B2C gratuito sirve hoy como embudo/SEO (1.342 páginas de mercado con licencia CC BY).
- Distinción de cuotas: "tasaciones" (cálculo en pantalla) vs. "informes de tasación" (PDF) se cuentan por separado (20 vs 10 en Básico), lo que indica que el PDF es la unidad monetizada (~$3.800–$12.000 por informe según plan).
- No hay evidencia pública de rondas de capital; parece bootstrapped o financiada privadamente. Tratar como hipótesis.

### Gaps
- Financiamiento, inversionistas, ingresos, tamaño de equipo y cofundadores adicionales: no divulgados públicamente en las fuentes accesibles (The Clinic y EcosistemaStartup devolvieron 403; no se consultó Crunchbase/LinkedIn).
- Definición de "+90% de precisión" (¿% de casos dentro de ±10%? ¿1−MAPE?), tamaño de muestra, error por comuna/tipología: no publicado.
- Precios del plan Empresa/API y condiciones de licencia de datos: no publicados ("a medida").
- Naturaleza contractual de las relaciones con Banco Falabella, Ministerio de Bienes Nacionales, Assetplan, etc.: no verificada.
- Portales específicos de los que se obtienen los avisos y base legal de esa captura: no divulgados.
- No se pudo leer el texto completo de la nota G5 (17-dic-2026) ni de The Clinic (jul-2025); las cifras tomadas de ellas son de snippets.

---

## 2. Competidores y sustitutos chilenos de valorización automatizada

### Takeaway
El mercado ya no es "HousePricing solo": a dic-2026 hay al menos seis ofertas automatizadas activas (HousePricing, Propiteq/Transsa, Data Inmobiliaria, TOCTOC, Tinsa Chile, Calcular.cl) más AVM de tasadoras tradicionales (Valuaciones de Chile), con un precio de referencia de ~$8.000–$12.000 por informe PDF y suscripciones profesionales de ~$34.000–$120.000/mes. Varias ya integran transacciones inscritas (CBR/SII), mapas gratuitos y conectores de IA; ninguna publica métricas de error auditables.

### Cited Findings

**Propiteq (spin-off proptech de Transsa)**
- "Somos parte de Transsa"; cita "+40 años de Transsa tasando en Chile", "+500.000 tasaciones realizadas", "+300 profesionales", "+200 corredores asociados". — [Propiteq](https://www.propiteq.com/)
- Productos: tasación online con rango, arriendo estimado y rentabilidad bruta (el PDF se desbloquea pagando); tasación presencial vía Transsa (hipotecaria/legal); mapa de propiedades; informes personalizados para corredores; API para empresas; conector para consultar datos "directamente desde ChatGPT o Claude"; asistente IA (beta); servicios de venta, oferta de compra y leaseback. — [Propiteq](https://www.propiteq.com/)
- Precios: buscar es gratis; informe $9.990 IVA incl.; packs 3 por $24.990 y 5 por $34.990 "sin fecha de vencimiento"; planes con Wallet (créditos "desde 0,5 UF") + Capas de Información (Base/Plus/Pro); plan recomendado para corredores "Wallet 1 UF + Capas Plus" a "3 UF + IVA al mes". — [Propiteq](https://www.propiteq.com/)
- Fuentes declaradas: SII, Conservadores de Bienes Raíces, portales inmobiliarios, tasaciones de Transsa, Censo, normativa urbana; "desfase máximo de un mes"; muestra el origen de cada dato. Aclara que la tasación online es "una estimación hecha con modelos" y "no reemplaza una tasación presencial". — [Propiteq](https://www.propiteq.com/)
- Ene-2026: lanzó "Mapa Inmobiliario" gratuito con avalúos fiscales, contribuciones y valores estimados de venta y arriendo de "todas las casas y departamentos de Chile"; CEO Felipe Respaldiza: "Hoy, no existe otra plataforma en el país que integre modelos predictivos". — [T13, 14-ene-2026](https://www.t13.cl/noticia/te-puede-servir/tendencias/lanzan-app-para-ver-avaluo-casas-departamentos-chile-revisa-como-funciona-aqui-14-1)
- Transsa (matriz): tasaciones comerciales, habitacionales, agrícolas, IFRS; estudios con big data e IA y "valoración masiva de activos"; clientes en instituciones financieras, aseguradoras y empresas; precios por cotización "en menos de 24 horas hábiles". — [Transsa](https://www.transsa.com/)

**Data Inmobiliaria (datainmobiliaria.cl)**
- Plataforma de datos: mapa interactivo, fichas de propiedad por dirección o ROL (avalúo, contribuciones, compraventas), conector de IA (Claude, ChatGPT, Gemini), chat propio, y para empresas API REST, acceso a data warehouse, dashboards y white label. — [Data Inmobiliaria](https://www.datainmobiliaria.cl/)
- Cobertura declarada: 9,6 millones de roles, 346 comunas, 28 años de compraventas (desde 1998), avalúos y contribuciones desde 2012; "140.000+ informes generados". Fuentes: compraventas de CBR; avalúos/contribuciones del SII; TGR; planes reguladores; portales. — [Data Inmobiliaria](https://www.datainmobiliaria.cl/)
- Planes (+IVA): Gratis $0; Profesional $33.990/mes ($339.900/año); Profesional Plus $59.990/mes ($599.900/año), que incluye "Tasación simple" con 100 consultas/día ("no reemplaza una tasación profesional ni tiene valor legal"); Oficina $99.990/mes ($999.900/año) con 5 cuentas Plus y 600 créditos API/mes. API REST con documentación pública y sandbox. — [Data Inmobiliaria](https://www.datainmobiliaria.cl/)
- Hace PR con análisis de transacciones: procesó "más de 981 mil compraventas" 2022–2025 para un estudio de inversionistas en regiones (Concón 53,3% de compras por inversionistas; Iquique 41,1%; Pucón 40,5%; Concepción 38,4%). — [24 Horas, 28-may-2026](https://www.24horas.cl/actualidad/economia/las-ciudades-fuera-de-la-rm-con-mayor-presencia-de-inversionistas)

**TOCTOC (portal; ligado históricamente a Iconstruye/CChC)** — sus páginas devolvieron 403; todo lo siguiente es **[snippet, no verificado en la página]**
- Ofrece un "Tasador de propiedades" 100% online que estima valor de venta y de arriendo; el FAQ dice que usa ofertas y transacciones reales similares del entorno inmediato. — [Ayuda TOCTOC – FAQ Tasador](https://ayuda.toctoc.com/hc/es-419/articles/31299078267291-Preguntar-frecuentes-Tasador-de-propiedades); [Blog TOCTOC](https://blog.toctoc.com/tasar-una-propiedad/)
- Un post del blog indica que el modelo usa transacciones del CBR, datos del SII y precios de oferta, y fue desarrollado con el ESE Business School (U. de los Andes); el informe pagado incluye plusvalía y proyección (últimos 3 años) e historial de propietarios obtenido del SII. — [Blog TOCTOC – Tasador](https://blog.toctoc.com/tasador-de-propiedades-toctoc-rapido-y-facil-de-usar/)
- Precios en conflicto según la página: $9.990 (tasación online), $39.990 ("Servicio Tasación Web") y $59.900 IVA incl. ("Tasaciones para la reforma"); páginas sin fecha clara. Existe un artículo de ayuda "Nuevo tasador de propiedades". — [TOCTOC Retásalo](https://www.toctoc.com/retasalo/vistaprevia); [TOCTOC Tasación Web](https://www.toctoc.com/Ayuda/TasacionWeb); [tasacion.toctoc.com](http://tasacion.toctoc.com/); [Ayuda TOCTOC – Nuevo tasador](https://ayuda.toctoc.com/hc/es-419/articles/32040911628827-Nuevo-tasador-de-propiedades)
- Antecedente histórico: TocToc se lanzó (desarrollado por Iconstruye, ligada a la CChC) ofreciendo tasar gratis; nota de archivo sin fecha visible. — [vLex](https://vlex.cl/vid/toctoc-llega-tasar-casas-gratis-468613886)

**Tinsa Chile (tasadora multinacional)**
- Ofrece a particulares una "estimación online": "Obtén un valor estimado de tu casa o departamento en minutos", a 0,25 UF IVA incl. (FAQ); y "Radar", un informe único con ventas comparables, valor estimado y superficie, a precio de lanzamiento $7.990 por informe. — [Tinsa Chile](https://www.tinsa.cl/)
- Tasación presencial de vivienda desde $117.000 ($105.000 pagando online); hipotecaria "Válido para cualquier banco". — [Tinsa Chile](https://www.tinsa.cl/)
- B2B: valoraciones para bancos, inmobiliarias, fondos y organismos públicos; Incoin (inteligencia de mercado, "más de 1.000 estudios inmobiliarios"); Accumin ("Valora en tiempo real tu portafolio inmobiliario"). — [Tinsa Chile](https://www.tinsa.cl/)
- Tinsa (grupo) es accionista mayoritario de la chilena Ondac; su AVM en España está certificado por la European AVM Alliance (no se encontró certificación equivalente para Chile). — [Tinsa – Ondac](https://www.tinsa.es/sala-de-prensa/notas-de-prensa/adquisicion_ondac/); [Tinsa AVM](https://www.tinsa.es/tasaciones-y-valoraciones/avm-inmobiliaria/)
- Según Tinsa, 50% de la demanda de tasaciones se concentra en la RM (oct-2024). — [Diario Financiero, suplemento 18-oct-2024](https://www.df.cl/noticias/site/docs/20241017/20241017183319/suplemento_20241018.pdf)

**Calcular.cl (tasador gratuito dentro de un sitio de calculadoras)**
- "Gratis · Sin registro · Con datos oficiales": búsqueda por dirección o ROL con datos prellenados (superficie, año, tipología); entrega valor en UF y CLP con rango mín–máx, precio por m², comparables del mismo edificio y sector, arriendo estimado y rentabilidad, avalúo fiscal SII y su brecha con el mercado, plusvalía a 1/3/5 años, proyectos nuevos cercanos y mapa de evidencia. — [Calcular.cl Tasación](https://www.calcular.cl/tasacion)
- Cobertura: 60 comunas (RM y capitales/ciudades de varias regiones). Fuentes: catastro y avalúos SII, avisos de portales, Banco Central (IPV y UF). Método: mediana y dispersión del precio/m² de la **oferta vigente** "calibrada con valores de cierre". Aclara que es referencial y no reemplaza tasación bancaria. — [Calcular.cl Tasación](https://www.calcular.cl/tasacion)

**Valuaciones de Chile (tasadora tradicional con AVM)**
- Declara ofrecer "servicio de valoración automática (AVM), tasación remota y uso de drones", un marketplace digital para comprar tasaciones con 10% de descuento, certificación ISO 27001, red de 90+ tasadores, y clientes "casi todos los bancos del país" y entidades como SII, EFE, ENAP (publirreportaje). Su gerente general describe AVM que seleccionan comparables "ya sea de la oferta de mercado o de ventas efectivas". — [Diario Financiero, suplemento 18-oct-2024](https://www.df.cl/noticias/site/docs/20241017/20241017183319/suplemento_20241018.pdf)

**Otros sustitutos**
- ValorTotal (valortotal.cl): aparece como "Tasación de propiedades online: valor comercial"; el sitio devolvió pantalla anti-bot, sin detalles verificables. — [ValorTotal](https://valortotal.cl/)
- Portalinmobiliario (Mercado Libre): no se encontró un estimador/cotizador de precio propio; solo una guía de blog que distingue tasación bancaria de la "de mercado", basada en precios de oferta y no en el valor real de transacción, y sugiere comparar con inmuebles similares. — [Portalinmobiliario blog](https://www.portalinmobiliario.com/h/blog/tasacion-inmobiliaria)
- Tasadores profesionales por marketplace (2x3.cl): modalidad online con envío de documentos/fotos; precios promedio $60.000–$200.000; informe en 48–72 h **[snippet]**. — [2x3.cl](https://www.2x3.cl/p/precios-tasacion-propiedad-chile)
- Tasación bancaria (sustituto obligatorio para hipotecas): 2,5–4,5 UF para vivienda urbana y 3–5 días **[snippet]**. — [Mercado Libre blog](https://www.mercadolibre.cl/blog/re-solicitar-tasacion-bancaria)
- Tasadoras tradicionales citadas en prensa sectorial (Colliers – área de tasaciones, Protasa, ServiActiva): servicios presenciales con apoyo tecnológico; un ejecutivo de Protasa advierte que los resultados de AVM deben revisarse manualmente porque se nutren de datos "que no siempre son correctos o confiables" y que la IA tomará más fuerza en tasaciones masivas de edificaciones nuevas que en propiedades complejas. — [Diario Financiero, suplemento 18-oct-2024](https://www.df.cl/noticias/site/docs/20241017/20241017183319/suplemento_20241018.pdf)
- Capitalizarme adquirió el portal GoPlaceIt (monto no revelado); no se encontró herramienta de valorización pública de Capitalizarme, GoPlaceIt, Houm ni Buydepa en esta búsqueda. — [Online Marketplaces](https://onlinemarketplaces.com/articles/chilean-real-estate-investment-specialist-capitalizarme-acquires-goplaceit-portal)

**Tabla resumen (precios públicos a dic-2026)**

| Actor | Tipo | Gratis | Precio informe | Suscripción | Datos declarados | Fuente |
|---|---|---|---|---|---|---|
| HousePricing | AVM SaaS B2B + freemium | 1ª tasación; 2 antecedentes/mes; mapa 100 búsq. | $11.990 (packs hasta $7.299 c/u) | $37.990 / $89.990 mes; Empresa a medida | CBR/SII, portales | [precios](https://www.housepricing.cl/precios/) |
| Propiteq (Transsa) | AVM + mapa + API | Búsqueda y mapa | $9.990 | 3 UF + IVA/mes (corredores) | SII, CBR, portales, tasaciones Transsa, Censo | [sitio](https://www.propiteq.com/) |
| Data Inmobiliaria | Plataforma de datos + "tasación simple" | Plan gratis | n/d (créditos) | $33.990 / $59.990 / $99.990 + IVA mes | CBR, SII, TGR, PRC, portales | [sitio](https://www.datainmobiliaria.cl/) |
| TOCTOC | Portal + tasador | n/d | $9.990 (conflicto con otras páginas) [snippet] | n/d | CBR, SII, ofertas [snippet] | [ayuda](https://ayuda.toctoc.com/hc/es-419/articles/31299078267291-Preguntar-frecuentes-Tasador-de-propiedades) |
| Tinsa Chile | Tasadora + estimación online | No | 0,25 UF (estimación); $7.990 (Radar) | n/d | no detallado | [sitio](https://www.tinsa.cl/) |
| Calcular.cl | Calculadora gratuita | Todo | $0 | — | SII, portales, Banco Central | [sitio](https://www.calcular.cl/tasacion) |
| Valuaciones de Chile | Tasadora con AVM | n/d | n/d | n/d | oferta y ventas efectivas | [DF](https://www.df.cl/noticias/site/docs/20241017/20241017183319/suplemento_20241018.pdf) |

### Inferences
- El precio de mercado del informe automático B2C está anclado en ~$8.000–$12.000 (0,2–0,3 UF); un entrante difícilmente puede cobrar más por un PDF equivalente y deberá competir en contenido (confianza, explicabilidad, herramientas de inversión) o en la capa gratuita.
- La capa gratuita ya es amplia en el mercado (Calcular.cl entrega gratis y sin registro casi todo lo que el brief pide como salida; Propiteq y Data Inmobiliaria tienen mapa/búsqueda gratis; HousePricing publica mercado por comuna gratis). "Estimación gratis" no es diferenciador; es requisito de entrada.
- Los dos jugadores con respaldo de tasadoras (Propiteq/Transsa, Tinsa) tienen una ventaja de datos difícil de replicar: tasaciones presenciales históricas propias como ground truth, y el upsell natural a tasación bancaria.
- Data Inmobiliaria (API REST con sandbox y créditos) y Propiteq (API) son tanto competidores como posibles **proveedores de datos** para un MVP: comprar acceso a compraventas/roles puede ser más barato que construir la ingesta propia. Verificar licencias de redistribución.
- La integración con asistentes de IA (conectores para ChatGPT/Claude/Gemini en Propiteq y Data Inmobiliaria) ya existe en Chile; no es un diferenciador nuevo en 2026.
- Portalinmobiliario, el mayor portal, no parece tener estimador propio: el "Zestimate chileno" integrado a un portal líder sigue ausente (TOCTOC es el portal que sí lo tiene).

### Gaps
- TOCTOC: no se pudo acceder a ninguna página propia (403); precio vigente, contenido exacto del informe, cobertura y si existe línea B2B de datos ("TOCTOC Data"/estudios) quedan sin verificar.
- Inciti, Arenas & Cayo, Mapcity, Colliers (producto digital), Houm, Capitalizarme/GoPlaceIt, Buydepa: no se encontraron productos públicos de valorización automatizada en las búsquedas realizadas; no implica que no existan (no se revisaron sus sitios uno a uno).
- Simuladores/"valorizadores" de bancos y calculadoras tipo UF.cl: no investigados.
- ValorTotal.cl: existe pero no se pudo leer (anti-bot).
- Ningún competidor publica métricas de error (MAE/MAPE), ni cuota de mercado, ni número de usuarios pagados verificable.
- Pista no explorada: tesis U. de Chile "Desarrollo de un servicio de predicción de precios de venta y arriendo para inmuebles en Chile, Colombia y México" (posible referencia metodológica y de error) — [Repositorio U. Chile](https://repositorio.uchile.cl/handle/2250/189446).

---

## 3. ¿Quién muestra precios de transacción inscritos (CBR/SII) y quién solo precios de aviso?

### Takeaway
A dic-2026, HousePricing, Propiteq, Data Inmobiliaria y (según sus propios textos) TOCTOC declaran usar y/o mostrar compraventas inscritas; Calcular.cl se basa en oferta vigente "calibrada" con cierres, y Portalinmobiliario solo tiene precios de aviso. En HousePricing el detalle transaccional masivo ("Panel de Ventas Reales CBR") está detrás del plan Profesional.

### Cited Findings
- HousePricing: el informe de tasación lista 20 compraventas comparables y las ventas inscritas del mismo edificio, con rol, dirección, fecha y precio en UF; el "Panel de Ventas Reales (CBR)" solo está en planes Profesional y Empresa; el mapa muestra "transacciones del Conservador". — [Ejemplo informe](https://www.housepricing.cl/ejemplos/informe-de-tasacion/); [Precios](https://www.housepricing.cl/precios/); [Home](https://www.housepricing.cl/)
- HousePricing atribuye las compraventas agregadas de su página de mercado al SII (compraventas registradas), y mide la brecha entre lo escriturado y lo publicado: 11% bajo el precio de aviso en 2025 y 2024. — [HousePricing Mercado Chile](https://www.housepricing.cl/mercado/chile/)
- Data Inmobiliaria: fichas por dirección/ROL con compraventas (CBR) desde 1998, avalúos y contribuciones (SII); API de "Propiedades por rol, compraventas y avalúos". — [Data Inmobiliaria](https://www.datainmobiliaria.cl/)
- Propiteq: declara como fuentes SII, Conservadores y portales, y que la estimación se basa en "transacciones reales y propiedades comparables"; ofrece a corredores "ventas comparables". La nota de T13 sobre el mapa gratuito habla de avalúos, contribuciones y valores estimados, sin mencionar explícitamente precios de transacción individuales en la capa gratuita. — [Propiteq](https://www.propiteq.com/); [T13, 14-ene-2026](https://www.t13.cl/noticia/te-puede-servir/tendencias/lanzan-app-para-ver-avaluo-casas-departamentos-chile-revisa-como-funciona-aqui-14-1)
- TOCTOC: el FAQ dice que el tasador usa ofertas y transacciones reales similares del entorno; el blog menciona CBR y SII **[snippet, no verificado]**. — [Ayuda TOCTOC](https://ayuda.toctoc.com/hc/es-419/articles/31299078267291-Preguntar-frecuentes-Tasador-de-propiedades); [Blog TOCTOC](https://blog.toctoc.com/tasador-de-propiedades-toctoc-rapido-y-facil-de-usar/)
- Tinsa Radar: informe con "ventas comparables", valor estimado y superficie; no detalla si son transacciones inscritas u ofertas. — [Tinsa Chile](https://www.tinsa.cl/)
- Calcular.cl: comparables de **venta vigentes** (avisos) y mediana de oferta "calibrada con valores de cierre"; fuentes declaradas SII (catastro/avalúos), portales y Banco Central — no declara mostrar transacciones individuales. — [Calcular.cl](https://www.calcular.cl/tasacion)
- Portalinmobiliario: su propia guía reconoce que la tasación "de mercado" se apoya en precios de oferta y no en el valor real de transacción. — [Portalinmobiliario blog](https://www.portalinmobiliario.com/h/blog/tasacion-inmobiliaria)
- Tasadoras: Valuaciones de Chile afirma que sus algoritmos seleccionan comparables "de la oferta de mercado o de ventas efectivas"; Protasa menciona acceso a "transferencias efectivas" "en amplia parte del país". — [DF, suplemento 18-oct-2024](https://www.df.cl/noticias/site/docs/20241017/20241017183319/suplemento_20241018.pdf)
- Contexto de la fuente: el Banco Central usa las transacciones residenciales del catastro/SII para su indicador de valor de mercado de la vivienda, y el SII compara compraventas informadas por notarios y conservadores **[snippet]**. — [Banco Central, Nota técnica VMV](https://www.bcentral.cl/documents/33528/3662096/Nota-tecnica-VMV.pdf)

### Inferences
- Mostrar compraventas inscritas con rol, dirección, fecha y precio ya es práctica comercial establecida en Chile por al menos tres actores (HousePricing, Data Inmobiliaria, Propiteq); el dato transaccional existe y es licenciable/obtenible, pero suele estar tras paywall profesional.
- La brecha publicada de 11% entre precio de aviso y precio escriturado es un dato clave para el producto: un AVM basado solo en avisos sobreestima sistemáticamente en ese orden de magnitud, salvo que se calibre.
- La cobertura de "transferencias efectivas" no es uniforme en el país ("en amplia parte", exclusión de regiones con <20 ventas), lo que afectará la confianza del modelo en comunas pequeñas.

### Gaps
- Cómo obtienen exactamente estos actores los datos de compraventa (convenio/transparencia SII, compra a Conservadores, terceros) y bajo qué licencia: no divulgado por ninguno. Corresponde al investigador de fuentes de datos.
- Rezago real entre inscripción y disponibilidad del dato: solo Propiteq declara "desfase máximo de un mes"; no verificado.

---

## 4. Referencias internacionales (benchmarks de producto y precisión publicada)

### Takeaway
Los líderes de EE. UU. publican tablas de error estandarizadas y actualizadas: ~1,8–2,0% de error mediano en propiedades en venta y ~7,2–8,0% fuera de mercado; ese formato (mediana de error + % dentro de ±5/10/20%, separado on/off-market y por zona) es el estándar de transparencia que ningún actor chileno replica. Para España (idealista, BBVA Valora) no se encontraron cifras oficiales de error.

### Cited Findings
- Redfin Estimate (última actualización 26-dic-2026): on-market, 2.937.111 estimaciones, error mediano 2,01%, 78,65% dentro de ±5%, 91,86% dentro de ±10%, 97,33% dentro de ±20%; off-market, 135.959.734 estimaciones, error mediano 7,99%, 34,72% / 57,90% / 80,11% dentro de ±5/10/20%. — [Redfin Estimate](https://www.redfin.com/redfin-estimate)
- Zillow Zestimate: error mediano nacional 1,77–1,80% on-market y 7,20–7,22% off-market (cifras de 2026); el error varía mucho por zona (p. ej. 11,21% off-market en el área de Pittsburgh; 12,7% en Vermont) **[snippet; zillow.com devolvió 403]**. — [Zillow Zestimate](https://www.zillow.com/z/zestimate/); [Boston Globe, 23-oct-2026](https://www.bostonglobe.com/2026/10/23/real-estate/home-value-estimates-zillow-redfin/)
- BBVA Valora (España): estimación orientativa que usa información catastral (geoposición, m², año, características) para apoyar la negociación; "nunca sustituye a la tasación oficial"; BBVA Valora View entrega precios recomendados de compra y alquiler **[snippet]**. — [BBVA Valora](https://www.bbva.es/personas/banca-online/bbva-valora.html); [BBVA – innovación](https://www.bbva.com/es/innovacion/bbva-valora-big-data-disposicion-elegir-una-casa/)
- Idealista (España): una guía de comparación advierte que sus valoraciones pueden estar algo infladas porque se basan en precios de oferta y no de venta, y que la precisión baja cuando hay pocas propiedades similares **[snippet]**. — [HelpMyCash](https://www.helpmycash.com/cat/vender-piso/tasacion-vivienda-online/)
- Tinsa (España): vende tasación online "Stima"; define la tasación online como estimación automática con técnicas matemáticas sobre datos estadísticos/públicos, sin carácter oficial; su AVM está certificado por la European AVM Alliance y alineado con la Circular 4/2017 del Banco de España **[snippet]**. — [Tinsa Stima](https://www.tinsa.es/store/tasacion-online-stima/); [Tinsa AVM](https://www.tinsa.es/tasaciones-y-valoraciones/avm-inmobiliaria/)
- Un artículo de Rankia cita un margen de error de 10–20% para simuladores online en España, sin fuente verificable (tratar con cautela). — [Rankia](https://www.rankia.com/blog/mejores-hipotecas/4051370-cuanto-vale-casa-herramientas-gratuitas-opciones-pago-tips)

### Inferences
- La diferencia on-market (~2%) vs. off-market (~7–8%) muestra que conocer el precio de lista reduce el error ~4×; para Chile, donde el caso de uso típico es "¿cuánto vale mi propiedad (no publicada)?", el benchmark realista es el off-market, y con datos menos ricos que en EE. UU. un error mediano de dos dígitos sería esperable en muchas comunas (hipótesis a validar en el Entregable 4).
- El formato de reporte de Redfin/Zillow es directamente adoptable como tabla pública de validación (por comuna y tipología) y sería un diferenciador de transparencia frente a los "+90%" no definidos del mercado local.

### Gaps
- Cifras oficiales de error de idealista/data, BBVA Valora y Tinsa Stima: no encontradas.
- No se leyó directamente la página de Zillow (403); cifras desde snippet del buscador y prensa.

---

## 5. Brechas del mercado chileno aprovechables por un nuevo entrante

### Takeaway
Las brechas más defendibles no están en "dar un precio gratis" (ya cubierto) sino en (1) transparencia verificable de precisión y confianza, (2) calidad fuera de la RM, (3) herramientas de inversión integradas más allá del cap rate, y (4) un B2C simple a bajo precio mientras el líder migra a B2B y recorta su freemium.

### Cited Findings
- Ningún actor revisado publica error por comuna/tipología; HousePricing declara "+90% de precisión" sin definir la métrica y su informe de ejemplo no muestra nivel de confianza. — [HousePricing home](https://www.housepricing.cl/); [Ejemplo informe](https://www.housepricing.cl/ejemplos/informe-de-tasacion/)
- HousePricing recorta tasaciones gratuitas recurrentes desde el 24-dic-2026 y se define como "pensado principalmente para corredores de propiedades, tasadores y empresas". — [HousePricing precios](https://www.housepricing.cl/precios/); [HousePricing home](https://www.housepricing.cl/)
- 59% de las ventas inscritas de 2025 ocurrió fuera de la RM (RM = 71.194 de 173.515, 41%), pero la demanda de tasaciones se concentra 50% en la RM (Tinsa) y la cobertura de datos efectivos es desigual ("en amplia parte del país"; regiones con <20 ventas con precio se excluyen). Calcular.cl cubre solo 60 comunas. — [HousePricing Mercado Chile](https://www.housepricing.cl/mercado/chile/); [DF, suplemento 18-oct-2024](https://www.df.cl/noticias/site/docs/20241017/20241017183319/suplemento_20241018.pdf); [Calcular.cl](https://www.calcular.cl/tasacion)
- Existe apetito inversor en regiones: la participación de inversionistas en regiones subió de 16,2% a 22,4% en cuatro años (Concón 53,3%, Iquique 41,1%, Concepción 38,4%). — [24 Horas, 28-may-2026](https://www.24horas.cl/actualidad/economia/las-ciudades-fuera-de-la-rm-con-mayor-presencia-de-inversionistas)
- Herramientas de inversión existentes: HousePricing ofrece cap rate en el informe y una calculadora de TIR "nueva"; Propiteq y Calcular.cl entregan arriendo estimado y rentabilidad bruta; Tinsa Accumin valora portafolios (B2B). No se encontró, en los sitios revisados, simulación hipotecaria integrada al informe, detección de oportunidades bajo valor de mercado ni seguimiento de patrimonio para personas. — [HousePricing home](https://www.housepricing.cl/); [Propiteq](https://www.propiteq.com/); [Calcular.cl](https://www.calcular.cl/tasacion); [Tinsa Chile](https://www.tinsa.cl/)
- Brecha oferta–cierre de 11% y tiempos de venta de 98 días (usadas) son datos que el mercado valora y que solo HousePricing publica de forma sistemática. — [HousePricing Mercado Chile](https://www.housepricing.cl/mercado/chile/)
- Los propios tasadores señalan el punto débil de los AVM: datos "que no siempre son correctos o confiables" y tratamiento de cada propiedad como "objeto" descontextualizado de su estado físico. HousePricing dice estar trabajando en IA para incorporar el estado de conservación **[snippet]**. — [DF, suplemento 18-oct-2024](https://www.df.cl/noticias/site/docs/20241017/20241017183319/suplemento_20241018.pdf); [G5 Noticias, 17-dic-2026](https://g5noticias.cl/2026/12/17/lanzan-plataforma-gratuita-que-permite-conocer-cuanto-cuesta-realmente-comprar-o-arrendar-una-vivienda-en-chile/)

### Inferences
- **Transparencia como posicionamiento**: publicar una tabla de validación (error mediano, % dentro de ±10/20%, por comuna y tipología, con n) y un score de confianza por estimación basado en cantidad/recencia/dispersión de comparables sería único en Chile y coherente con la regla "no generar tasaciones aparentemente precisas sin evidencia".
- **Regiones prioritarias (Valparaíso, Biobío, Maule)**: hay volumen (59% de ventas fuera de RM) y creciente inversión, pero los incumbentes muestran señales de menor profundidad allí. Riesgo: menos comparables → intervalos más anchos; el producto debe comunicarlo, no ocultarlo.
- **B2C barato + plan pro para inversionistas/corredores pequeños**: con el líder en $37.990–$89.990/mes y orientado a corredoras, hay espacio para un plan individual más barato o por uso; pero la competencia por precio del PDF (~$8–12 mil) es dura y Calcular.cl regala lo básico.
- **Inversión**: el cap rate y la TIR ya existen; la brecha está en el flujo completo (arriendo → rentabilidad neta con contribuciones/gastos → dividendo hipotecario → comparación entre comunas → alertas de oportunidades → portafolio personal).
- **Riesgo competitivo alto**: en 12 meses (ene–dic 2026) Propiteq lanzó mapa nacional gratuito, HousePricing lanzó 1.342 páginas de mercado gratuitas y calculadora TIR, y Tinsa lanzó Radar a $7.990. El mercado se está moviendo rápido y los incumbentes tienen datos transaccionales y marca; un entrante sin acceso a compraventas inscritas quedaría en desventaja estructural (sesgo de ~11% de avisos).

### Gaps
- No hay datos públicos de tamaño de mercado (n.º de informes vendidos/año, usuarios pagos, ARPU) para ningún actor; el dimensionamiento comercial queda sin base cuantitativa.
- No se evaluó la calidad real de los estimadores en regiones (requeriría pruebas con propiedades de referencia).
- La ausencia de funciones de inversión avanzadas en competidores se basa en lo visible en sus páginas públicas; podrían existir tras login.

---

## 6. Chequeo de nombre: ¿existe ya algo llamado "tasador online" en Chile?

### Takeaway
El dominio tasadoronline.cl **ya está registrado** en NIC Chile (desde feb-2023, vigente hasta feb-2027) a nombre de una persona natural, y "tasador online"/"tasación online" es un término genérico que ya usan Calcular.cl, TOCTOC y HousePricing para describir sus productos; el nombre provisional es poco distintivo y el .cl exacto no está disponible.

### Cited Findings
- WHOIS NIC Chile: tasadoronline.cl registrado; creación 2023-02-08, expiración 2027-02-08; titular persona natural (sin organización); registrador NIC Chile. — [NIC Chile WHOIS](https://www.nic.cl/registry/Whois.do?d=tasadoronline.cl)
- Calcular.cl se presenta como "tasador online" gratuito de casas y departamentos. — [Calcular.cl](https://www.calcular.cl/tasacion)
- TOCTOC usa "Tasador de propiedades" y "Tasación online de propiedades: 3 pasos…" como nombres de producto/página **[snippet]**. — [TOCTOC Retásalo](https://www.toctoc.com/retasalo/vistaprevia); [Blog TOCTOC](https://blog.toctoc.com/tasador-de-propiedades-toctoc-rapido-y-facil-de-usar/)
- Tinsa Chile vende una "estimación online"; ValorTotal se titula "Tasación de propiedades online". — [Tinsa Chile](https://www.tinsa.cl/); [ValorTotal](https://valortotal.cl/)
- Las búsquedas web no encontraron un servicio operativo bajo la marca "Tasador Online"/"TasadorOnline.cl", "tasaonline" ni "tasacionesonline". — [Búsqueda: Calcular.cl como resultado más cercano](https://www.calcular.cl/tasacion)

### Inferences
- Al ser una expresión descriptiva de uso común en el rubro, "Tasador Online" tendría baja distintividad como marca (probable dificultad de registro en INAPI como marca denominativa y nula defensa frente a competidores que usen el término). Conviene una marca de fantasía con el descriptor como tagline/SEO.
- El término "tasador/tasación" además choca con la regla de no presentarse como tasación oficial: todos los competidores añaden el disclaimer "no reemplaza una tasación bancaria/profesional"; "valorización" o "estimación" es más seguro regulatoriamente.

### Gaps
- No se pudo abrir www.tasadoronline.cl: el host no resolvió desde el entorno de investigación (puede no tener sitio activo, o estar fuera de los dominios de red permitidos de la sesión; habría que permitirlo en la configuración de red para comprobarlo). No se sabe si hay un servicio operando ahí.
- No se consultó la base de marcas de INAPI ni la disponibilidad de variantes (.com, tasadoronline.com, tasador.cl, etc.).
