"""Anexos de apoyo para las preguntas tipo de la comisión (cuestionario de Integrador II).

Cada anexo responde un grupo de preguntas del cuestionario y usa solo tablas y cifras del informe final. armar.py los
agrega después del A16. GRUPOS ordena el índice por área y PREGUNTAS_TIPO dice qué anexo abrir para cada pregunta.
"""

def T(cab, filas, num=(), anchos=None):
    """Tabla compacta de 24 px. num: índices de columnas numéricas (alineadas a la derecha)."""
    th = ''.join(f'<th class="{"r" if i in num else ""}"{f" style={chr(34)}width:{anchos[i]}{chr(34)}" if anchos and anchos[i] else ""}>{c}</th>' for i, c in enumerate(cab))
    tr = ''
    for f in filas:
        if isinstance(f, str):
            tr += f'<tr class="grupo"><td colspan="{len(cab)}">{f}</td></tr>'
            continue
        clase = ' class="total"' if f[0].startswith('Total') or f[0].startswith('Inversión total') or f[0].startswith('Flujo de caja') else ''
        tr += f'<tr{clase}>' + ''.join(f'<td class="{"r" if i in num else ""}">{c}</td>' for i, c in enumerate(f)) + '</tr>'
    return f'<table class="tabla t24{" t28" if len(filas) <= 8 else ""}"><tr>{th}</tr>{tr}</table>'

def NOTA(t):
    return f'<p class="leyenda" style="margin-top:16px;max-width:none;font-size:26px">{t}</p>'

ANEXOS = []
def ax(code, titulo, pregunta, claves, cuerpo, fuente, fondo='blanco'):
    ANEXOS.append(dict(code=code, titulo=titulo, pregunta=pregunta, claves=claves, cuerpo=cuerpo, fuente=fuente, fondo=fondo))

A5 = [str(a) for a in range(1, 6)]
AN = ['Año 1', 'Año 2', 'Año 3', 'Año 4', 'Año 5']

# ------------------------------------------------------------------ Estrategia
ax('A17', 'Herramientas del análisis', '¿Qué herramientas usaron y qué les dio cada una?', ['herramientas', 'macroentorno', 'microentorno', 'PESTEL', 'análisis estratégico'],
   T(['Herramienta', 'Qué analiza', 'Resultado'], [
       ('PESTEL ponderado', 'Macroentorno: seis factores con su peso', '+1,85: favorable moderado'),
       ('Cinco fuerzas de Porter', 'Microentorno: las alternativas para gastar menos combustible', '3,12 de 5: atractivo medio'),
       ('Benchmarking', 'Competidores en cinco atributos', 'Ninguno sirve al auto con más de siete años'),
       ('Cadena de valor', 'Actividades primarias y de apoyo', 'La diferenciación está en operaciones, posventa y desarrollo'),
       ('Recursos según Barney', 'Qué recurso es valioso, raro y difícil de imitar', 'Dos ventajas sostenibles'),
       ('FODA y cruce de Weihrich', 'Síntesis del entorno y de la empresa', 'Once estrategias en tres temas')], anchos=['22%', '42%', '36%']),
   'Fuente: Elaboración propia con base en Porter (1985 y 2008), Barney (1995) y Weihrich (1982).')

ax('A18', 'Cinco fuerzas de Porter', '¿Cómo aplicaron las cinco fuerzas y cuál es el atractivo?', ['Porter', 'cinco fuerzas', 'atractivo', 'industria', 'rivalidad', 'sustitutos'],
   T(['Fuerza', 'Peso', 'Intensidad', 'Aporte', 'Lectura'], [
       ('Rivalidad', '10%', '1,63', '0,16', 'Sin competidores directos'),
       ('Nuevos entrantes', '20%', '3,75', '0,75', 'La barrera regulatoria pesa igual para todos'),
       ('Sustitutos', '30%', '3,67', '1,10', 'Gas, híbrido nuevo y eléctrico nuevo'),
       ('Proveedores', '15%', '2,67', '0,40', 'Insumos estandarizados, comprador pequeño'),
       ('Clientes', '25%', '2,83', '0,71', 'Sensibles al precio y con inercia'),
       ('Total', '100%', '3,12', '', 'Intensidad media: industria de atractivo medio')], num=(1, 2, 3)),
   'Fuente: Elaboración propia con base en Porter (2008). Intensidad de 0 a 5.')

ax('A19', 'Cadena de valor', '¿Para qué usaron la cadena de valor?', ['cadena de valor', 'actividades', 'diferenciación', 'Porter 1985'],
   T(['Actividad', 'Qué haría Lumine', 'Aporta'], [
       'Actividades primarias',
       ('Logística de entrada', 'Kits por pedido mensual; baterías en bodega clase 9', 'Costo'),
       ('Operaciones', 'Instalar con secuencia fija, calibrar y probar en dinamómetro', 'Diferenciación y costo'),
       ('Logística de salida', 'Entrega con certificado individual', 'Diferenciación'),
       ('Marketing y ventas', 'Plataforma con verificador y estimador; cuotas con terceros', 'Diferenciación'),
       ('Posventa', 'Garantía e informe de ahorro a tres meses', 'Diferenciación'),
       'Actividades de apoyo',
       ('Infraestructura', 'Gestión regulatoria, administración y finanzas', 'Condición para vender'),
       ('Recursos humanos', 'Selección y formación por competencias', 'Diferenciación y seguridad'),
       ('Desarrollo tecnológico', 'Calibración por modelo y biblioteca de calibraciones', 'Diferenciación'),
       ('Abastecimiento', 'Licitación y contrato a precio fijo por doce meses', 'Costo')], anchos=['24%', '56%', '20%']),
   'Fuente: Elaboración propia con base en Porter (1985).')

ax('A20', 'Ventaja competitiva sostenible', '¿Cuál es su ventaja competitiva y por qué se sostiene?', ['ventaja competitiva', 'Barney', 'VRIO', 'biblioteca', 'sostenible', 'recursos'],
   T(['Recurso o capacidad', 'Valioso', 'Raro', 'Difícil de imitar', 'Resultado'], [
       ('Taller, equipos, kit y convenios', 'Sí', 'No', 'No', 'Paridad'),
       ('Dinamómetro y posición regulatoria temprana', 'Sí', 'Sí', 'No', 'Temporal'),
       ('Técnicos habilitados y capacidad de calibrar', 'Sí', 'Sí', 'No', 'Temporal'),
       ('Reputación por ahorro medido y Red Lumine', 'Sí', 'Sí', 'No', 'Temporal'),
       ('Biblioteca de calibraciones y base de consumo medido', 'Sí', 'Sí', 'Sí', '<b>Sostenible</b>'),
       ('Método Lumine (diagnóstico, calibración, informe, formación y red)', 'Sí', 'Sí', 'Sí', '<b>Sostenible</b>')], anchos=['52%', '11%', '9%', '14%', '14%']) +
   NOTA('Estrategia: diferenciación enfocada. La ventaja es la biblioteca; la estrategia es cómo se usa.'),
   'Fuente: Elaboración propia con base en Barney (1995) y Grant (2010). Todos los recursos están organizados para aprovecharse.')

ax('A21', 'Cuadro de Mando Integral', '¿Cómo se controla la estrategia?', ['Balanced Scorecard', 'BSC', 'Cuadro de Mando', 'control estratégico', 'indicadores', 'Kaplan'],
   T(['Perspectiva', 'Objetivo', 'Meta'], [
       ('Financiera', 'Rentar sobre el costo del capital', 'VAN mayor que cero a 8,13%; equilibrio desde el año 2'),
       ('Financiera', 'Margen por instalación', 'Al menos $0,68 M el año 1; kit hasta $3,23 M'),
       ('Clientes', 'Cumplir la promesa de ahorro', 'Al menos 80% de clientes sobre el límite informado'),
       ('Clientes', 'Adquisición del segmento', 'Conversión de 15% a 30%; 270 el año 1'),
       ('Procesos', 'Proyecto experimental entregado', 'Solicitud en el primer trimestre de 2027'),
       ('Procesos', 'Control técnico completo', '100% de las órdenes con todos los controles'),
       ('Aprendizaje', 'Biblioteca de calibraciones', '11 modelos el año 1 y 31 el año 5'),
       ('Aprendizaje', 'Técnicos habilitados', '100% antes de tareas críticas')], anchos=['18%', '38%', '44%']) +
   NOTA('Veinte objetivos en total, cada uno con indicador, meta y responsable.'),
   'Fuente: Elaboración propia con base en Kaplan y Norton (1997 y 2004).')

# ------------------------------------------------------------------ Mercado e investigación
ax('A22', 'Segmentación', '¿Cómo segmentaron y con qué variables?', ['segmentación', 'B2C', 'B2B', 'variables', 'perfil', 'Lambin', 'concentrada'],
   T(['Variable', 'Cómo se usa'], [
       ('Geográfica', 'La Región Metropolitana primero; regiones con la red desde el año 3'),
       ('Demográfica', 'Decide el dueño efectivo; edad y género no segmentan (H2)'),
       ('Psicográfica', 'Ahorro, novedad, ambiente y apego al auto: definen el argumento de venta'),
       ('Conductual', 'Intensidad y tipo de uso: ordenan la prioridad'),
       ('Empresas (B2B)', 'Arrendadores de autos de aplicación, unos 14.473 en la RM; talleres de la red'),
       ('Estrategia', 'Segmentación concentrada, coherente con la diferenciación enfocada')], anchos=['22%', '78%']),
   'Fuente: Elaboración propia con base en Lambin (macro y microsegmentación) e INE (2025).')

ax('A23', 'Pronóstico de ventas', '¿Cómo determinaron la demanda y el pronóstico?', ['pronóstico', 'demanda', 'ventas', 'cotizaciones', 'pedidos', 'crecimiento', 'ingresos'],
   T(['Concepto'] + AN, [
       ('Demanda atendible', '586', '890', '1.181', '1.492', '1.770'),
       ('Cotizaciones', '1.710', '2.160', '2.760', '2.760', '3.360'),
       ('Pedidos nuevos', '291', '516', '660', '660', '804'),
       ('Capacidad de los dúos', '384', '720', '891', '900', '1.071'),
       ('Instalaciones', '270', '505', '640', '650', '785'),
       ('Ingresos totales (MM$)', '1.113,6', '2.109,3', '2.710,2', '2.780,9', '3.393,5')], num=(1, 2, 3, 4, 5)) +
   NOTA('De abajo hacia arriba: cotizaciones × conversión, con la capacidad de los dúos como techo. Total: 2.850 instalaciones.'),
   'Fuente: Elaboración propia. Pesos de 2026, netos de IVA.')

ax('A24', 'Presupuesto de marketing', '¿Qué incluye el presupuesto de marketing?', ['presupuesto de marketing', 'pauta', 'comisiones', 'promoción', 'marketing'],
   T(['Partida'] + AN, [
       ('Lanzamiento y demostraciones', '1,5', '–', '–', '–', '–'),
       ('Pauta digital', '13,5', '18,0', '24,0', '24,0', '30,0'),
       ('Casos con ahorro medido', '2,4', '4,8', '4,8', '4,8', '4,8'),
       ('Material para mecánicos y paraderos', '3,0', '2,0', '3,5', '2,0', '3,5'),
       ('Convenios con líneas de colectivos', '–', '–', '4,0', '4,0', '4,0'),
       ('Promoción de la red entre talleres', '–', '–', '10,0', '5,0', '5,0'),
       ('Comisiones de venta, sello y referidos', '7,9', '14,7', '19,9', '20,8', '25,8'),
       ('Comisiones por talleres incorporados', '–', '–', '1,0', '1,7', '2,7'),
       ('Total', '28,3', '39,5', '67,2', '62,3', '75,8'),
       ('Porcentaje de los ingresos', '2,5%', '1,9%', '2,5%', '2,2%', '2,2%')], num=(1, 2, 3, 4, 5)),
   'Fuente: Elaboración propia. Millones de pesos, netos de IVA. Total en cinco años: $273,1 millones (2,3% de los ingresos).')

ax('A25', 'Muestra y trabajo de campo', '¿Cómo se hizo la encuesta y cuánto vale la muestra?', ['muestra', 'trabajo de campo', 'margen de error', 'confiabilidad', 'encuesta web', 'población', 'muestreo'],
   T(['Aspecto', 'Detalle'], [
       ('Población', 'Quien conduce o paga los gastos de un auto a combustión'),
       ('Muestreo', 'No probabilístico, por cuotas: al menos 40 de uso laboral y 40 particulares'),
       ('Aplicación', 'Formulario en línea, 15 de octubre al 12 de noviembre de 2026'),
       ('Difusión', 'Redes sociales, gremios, plataformas de transporte, escuelas de conductores y universidades'),
       ('Respuestas', '201 recibidas, 5 excluidas, 196 válidas: 111 de uso laboral y 85 particulares'),
       ('Error y confianza', 'Una muestra aleatoria con 95% de confianza y 5% de error habría exigido 385 casos; sin marco muestral, los resultados son indicativos')], anchos=['22%', '78%']),
   'Fuente: Encuesta del equipo, n = 196, 2026.')

ax('A26', 'Hipótesis y pruebas', '¿Qué hipótesis plantearon y cuáles se cumplieron?', ['hipótesis', 'pruebas', 'chi-cuadrado', 'significancia', 'encuesta', 'resultados'],
   T(['Hipótesis', 'Prueba', 'Resultado'], [
       ('H1. Más intención en el uso laboral', 'z de dos proporciones', 'Se confirmó: 69,4% frente a 41,2% (p < 0,001)'),
       ('H1 con kilometraje', 'Regresión logística', 'El uso laboral deja de ser significativo; 4.000 km o más al mes: razón de probabilidades 2,59'),
       ('H2. Edad y género no cambian la intención', 'Chi-cuadrado', 'Sin diferencia (p = 0,278 y 0,709)'),
       ('H3. Predomina el ahorro, con otro motivo', 'Binomial exacta', 'Se confirmó: ahorro 4,40 de 5'),
       ('H4. Pesa más la confianza que el precio', 'Binomial exacta', 'No se cumplió: 60 y 60'),
       ('H5. El respaldo externo da más confianza', 't y Wilcoxon', 'No se cumplió: 3,96 frente a 4,13'),
       ('H6. Prefieren hibridar a las alternativas', 'Binomial exacta', 'Se confirmó: 89,3% de los interesados')], anchos=['40%', '20%', '40%']),
   'Fuente: Encuesta del equipo, n = 196, 2026. Significancia de 5%; resultados indicativos.')

ax('A27', 'Del mercado total al SOM', '¿Cuál es su mercado potencial y su mercado meta?', ['mercado potencial', 'mercado meta', 'TAM', 'SAM', 'SOM', 'techo de adopción'],
   T(['Paso', 'Cantidad', 'Tipo'], [
       ('Mercado total (TAM): autos y taxis a combustión del país', '4.409.729', 'Dato'),
       ('Mercado disponible (SAM): los mismos, en la RM', '1.685.930', 'Dato'),
       ('Taxis y colectivos de la RM', '35.820', 'Dato'),
       ('Autos de aplicación de alto kilometraje', '38.088', 'Supuesto del equipo'),
       ('Mercado potencial del segmento de entrada', '73.908', 'Suma'),
       ('Usan bencina × intención definitiva', '95,8% × 31,9%', 'Encuesta'),
       ('Techo de adopción', '22.561', 'Cálculo'),
       ('Mercado que obtendría Lumine (SOM)', '2.850', 'Pronóstico')], num=(1,), anchos=['58%', '20%', '22%']),
   'Fuente: Elaboración propia con base en INE (2025) y la encuesta del equipo, n = 196, 2026.')

# ------------------------------------------------------------------ Operaciones
ax('A28', 'Equipamiento del taller', '¿Qué equipos necesita el taller y cuánto cuestan?', ['equipamiento', 'dinamómetro', 'activo fijo', 'layout', 'local', 'operaciones'],
   T(['Partida', 'Monto', 'Referencia'], [
       ('Dinamómetro de chasis', '31,2', 'Dynocom 2WD 5000 Series, importado'),
       ('Habilitación del local', '26,6', 'Piso epóxico en 360 m², electricidad, oficina'),
       ('Bodega de baterías clase 9', '17,0', 'Dos armarios DENIOS y autorización sanitaria'),
       ('Mobiliario y computadores', '8,6', 'Cinco portátiles y mobiliario de taller'),
       ('Elevador del primer puesto', '2,4', 'JAK de dos columnas'),
       ('Herramientas de alta tensión', '1,8', 'Juego aislado y multímetro de aislamiento'),
       ('Escáner automotriz', '0,8', 'Launch X431'),
       ('Total', '88,4', '')], num=(1,), anchos=['36%', '12%', '52%']),
   'Fuente: Elaboración propia con precios de proveedores del 14 y 15 de noviembre de 2026. Millones de pesos, netos de IVA.')

ax('A29', 'Gasto de operación', '¿Qué incluye el presupuesto de operaciones?', ['presupuesto de operaciones', 'arriendo', 'gasto', 'costos fijos', 'operación'],
   T(['Partida', 'Preap.'] + AN, [
       ('Arriendo', '18,0', '43,2', '43,2', '43,2', '43,2', '43,2'),
       ('Servicios básicos', '3,5', '8,4', '8,4', '8,4', '8,4', '8,4'),
       ('Seguros', '3,0', '7,2', '7,2', '7,2', '7,2', '7,2'),
       ('Mantención de equipos', '–', '2,8', '3,0', '3,2', '3,2', '3,3'),
       ('Cursos y protección de técnicos', '1,5', '4,5', '1,5', '–', '1,5', '–'),
       ('Total', '26,0', '66,1', '63,3', '62,0', '63,5', '62,1')], num=(1, 2, 3, 4, 5, 6)) +
   NOTA('Sin kits ni personas: los kits son costo variable y las personas van en el presupuesto de recursos humanos.'),
   'Fuente: Elaboración propia. Millones de pesos, netos de IVA. Servicios, seguros y mantención: supuestos del equipo.')

# ------------------------------------------------------------------ Personas
ax('A30', 'Estructura y dotación', '¿Qué estructura tiene la empresa y cómo crece?', ['estructura', 'organigrama', 'dotación', 'cargos', 'Mintzberg', 'personas'],
   '<div class="g2" style="grid-template-columns:1fr 1fr;gap:56px;align-items:start;height:auto">'
   '<div class="organi"><p class="o1">Gerencia General</p><div class="o2"><p>Responsable Técnico<small>jefe de taller y dúos de técnicos</small></p><p>Comercial y Posventa</p>'
   '<p>Ingeniería de Calibración</p><p>Administración y Personas</p></div>'
   '<p class="leyenda" style="font-size:26px;margin-top:18px">Estructura simple: un solo nivel de jefaturas (Mintzberg).</p></div>' +
   T(['Personas al cierre', 'Técnicos', 'Demás', 'Total'], [
       ('Preapertura', '2', '2', '4'), ('Año 1', '8', '5', '13'), ('Año 2', '10', '5', '15'),
       ('Año 3', '10', '9', '19'), ('Año 4', '12', '12', '24'), ('Año 5', '12', '13', '25')], num=(1, 2, 3)) + '</div>' +
   NOTA('Un dúo nuevo cuando los pedidos superan el 80% de la capacidad; cada técnico entra dos meses antes para formarse.'),
   'Fuente: Elaboración propia con base en Mintzberg.')

ax('A31', 'Remuneraciones', '¿Qué considera la política de remuneraciones?', ['remuneraciones', 'renta', 'sueldo', 'bono', 'nivel', 'compensaciones'],
   '<div class="g2" style="grid-template-columns:1.25fr 1fr;gap:48px;align-items:start;height:auto">' +
   T(['Cargo', 'Renta bruta'], [
       ('Gerencia General', '$2.470.000'), ('Responsable Técnico', '$1.700.000'), ('Ingeniería de Calibración', '$1.500.000'),
       ('Administración y Personas', '$900.000'), ('Comercial y Posventa', '$850.000 + comisión'), ('Asistente de posventa', '$692.000')], num=(1,)) +
   T(['Nivel del técnico', 'Renta', 'Bono'], [
       ('1. Aprendiz asistido', '$700.000', '–'), ('2. Habilitado', '$770.000', '$140.000'),
       ('3. Autónomo', '$840.000', '$140.000'), ('4. Formador', '$900.000', '$120.000')], num=(1, 2)) + '</div>' +
   NOTA('Cada renta tiene una referencia de mercado; el técnico sube de renta al validar cada nivel.'),
   'Fuente: Elaboración propia. Pesos de 2026, renta bruta mensual.')

ax('A32', 'Presupuesto de personas', '¿Cuánto cuesta la dotación?', ['presupuesto de recursos humanos', 'nómina', 'costo empresa', 'remuneraciones'],
   T(['Área o cargo', 'Preap.'] + AN, [
       ('Gerencia General', '–', '32,8', '32,9', '33,4', '33,5', '33,5'),
       ('Responsable Técnico', '11,2', '22,6', '22,6', '23,0', '23,0', '23,0'),
       ('Ingeniería de Calibración', '6,6', '19,9', '20,0', '20,3', '35,6', '40,7'),
       ('Técnicos, con bonos', '3,1', '62,0', '98,4', '120,9', '125,2', '145,5'),
       ('Comercial y Posventa', '–', '11,3', '11,3', '28,5', '41,9', '53,3'),
       ('Plataforma y soporte de la red', '–', '–', '–', '16,1', '17,6', '19,6'),
       ('Administración y Personas', '–', '12,0', '12,0', '12,2', '12,2', '12,2'),
       ('Total', '20,9', '160,6', '197,1', '254,4', '289,0', '327,9')], num=(1, 2, 3, 4, 5, 6)),
   'Fuente: Elaboración propia. Millones de pesos a costo empresa; las comisiones van en marketing.')

# ------------------------------------------------------------------ Números
ax('A33', 'Inversión del año 0', '¿Qué incluye la inversión inicial?', ['inversión inicial', 'activo fijo', 'activo nominal', 'capital de trabajo', 'inversión'],
   T(['Partida', 'Monto', 'Contenido'], [
       ('Activo fijo', '88,4', 'Equipamiento del taller'),
       ('Activo nominal', '77,0', 'Puesta en marcha y software'),
       ('Capital de trabajo antes de abrir', '49,6', 'Primeros kits en tránsito e IVA por recuperar'),
       ('Garantía de arriendo', '3,6', 'Un mes de arriendo'),
       ('Costo financiero del calendario', '2,7', 'Desembolsos llevados a la apertura'),
       ('Capital de trabajo al abrir', '180,8', 'Mayor déficit de la caja, en el mes 10'),
       ('Inversión total del año 0', '402,1', '')], num=(1,), anchos=['36%', '12%', '52%']) +
   NOTA('El ítem que más pesa es el capital de trabajo: $230,4 millones, más de la mitad.'),
   'Fuente: Elaboración propia. Millones de pesos.')

ax('A34', 'Calendario de la preapertura', '¿Cuándo se desembolsa la inversión?', ['calendario de inversiones', 'preapertura', 'desembolsos', 'valor futuro'],
   T(['Partida', 'Ene.', 'Feb.', 'Mar.', 'Abr.', 'May.', 'Jun.', 'Total'], [
       ('Activos fijos', '3,1', '13,3', '32,9', '36,7', '0,0', '2,4', '88,4'),
       ('Puesta en marcha', '2,9', '6,8', '8,4', '9,9', '10,9', '11,5', '50,4'),
       ('Kits e IVA por recuperar', '0,6', '2,5', '6,3', '7,0', '9,9', '23,4', '49,6'),
       ('Garantía de arriendo', '0,0', '3,6', '0,0', '0,0', '0,0', '0,0', '3,6'),
       ('Software', '0,0', '0,0', '0,0', '0,0', '0,0', '26,6', '26,6'),
       ('Desembolso', '6,6', '26,2', '47,6', '53,6', '20,8', '63,9', '218,6'),
       ('Equivalente en la apertura', '6,8', '26,9', '48,5', '54,3', '20,9', '63,9', '221,3')], num=(1, 2, 3, 4, 5, 6, 7)),
   'Fuente: Elaboración propia. Millones de pesos, de enero a junio de 2028; la apertura es en julio de 2028.')

ax('A35', 'Depreciación y valor de desecho', '¿Cómo calcularon la depreciación y el valor de desecho?', ['depreciación', 'valor de desecho', 'valor residual', 'vida útil', 'amortización', 'valor libro'],
   T(['Ítem', 'Inversión', 'Vida útil', 'Valor libro año 5'], [
       ('Dinamómetro de chasis', '31,2', '15', '20,8'),
       ('Habilitación del local', '26,6', '10', '13,3'),
       ('Bodega de baterías', '17,0', '10', '8,5'),
       ('Mobiliario y computadores', '8,6', '7', '2,4'),
       ('Elevadores', '2,4', '8', '7,7'),
       ('Herramientas de alta tensión', '1,8', '3', '1,2'),
       ('Escáner automotriz', '0,8', '6', '0,1'),
       ('Total', '88,4', '', '54,1')], num=(1, 2, 3)) +
   NOTA('Lineal y sin valor residual, con la vida útil del SII. Desecho por el método contable (valor libro), porque no hay mercado de segunda mano observable.'),
   'Fuente: Elaboración propia con base en Sapag Chain et al. (2014) y SII, tabla de vida útil. Millones de pesos.')

ax('A36', 'Estado de resultados', '¿Cuál es el EBITDA y cuáles son los costos variables?', ['estado de resultados', 'EBITDA', 'costos variables', 'margen de contribución', 'utilidad', 'impuesto'],
   T(['Concepto'] + AN, [
       ('Ingresos', '1.113,6', '2.109,3', '2.710,2', '2.780,9', '3.393,5'),
       ('Costo de los kits', '−872,9', '−1.632,6', '−2.069,1', '−2.101,4', '−2.537,9'),
       ('Garantía, pagos y otros variables', '−57,0', '−97,1', '−121,3', '−123,6', '−147,7'),
       ('Margen de contribución', '183,6', '379,6', '519,8', '555,8', '707,9'),
       ('Costos fijos de operación', '−170,6', '−204,3', '−226,2', '−247,3', '−271,3'),
       ('Administración y ventas', '−81,0', '−85,4', '−141,5', '−151,1', '−174,1'),
       ('EBITDA', '−68,0', '89,8', '152,1', '157,4', '262,6'),
       ('Depreciación y amortización', '−35,6', '−37,1', '−38,0', '−10,9', '−10,8'),
       ('Impuesto a la renta', '0,0', '0,0', '−1,5', '−31,4', '−73,2'),
       ('Resultado después de impuesto', '−103,6', '52,7', '112,6', '115,1', '178,6')], num=(1, 2, 3, 4, 5)),
   'Fuente: Elaboración propia. Millones de pesos; flujo puro, sin gasto financiero.')

ax('A37', 'Capital de trabajo', '¿Cómo calcularon el capital de trabajo?', ['capital de trabajo', 'déficit acumulado', 'kits en tránsito', 'anticipos', 'IVA'],
   T(['Concepto', 'Año 0'] + AN, [
       ('Kits en tránsito y anticipos', '32,3', '173,0', '97,0', '106,7', '121,2', '126,1'),
       ('IVA por recuperar', '17,3', '0,0', '0,0', '0,0', '0,0', '0,0'),
       ('(−) Anticipos de clientes', '0,0', '−20,2', '−18,9', '−29,0', '−26,5', '−32,8'),
       ('Saldo al cierre', '49,6', '152,8', '78,0', '77,6', '94,7', '93,2'),
       ('Inversión (−) o liberación (+)', '−230,4', '0,0', '74,7', '0,4', '−17,1', '1,5')], num=(1, 2, 3, 4, 5, 6)) +
   NOTA('Método del déficit acumulado máximo, mes a mes: $180,8 millones en el mes 10. Lo aumentan un kit más caro, un dólar más alto o un embarque más lento.'),
   'Fuente: Elaboración propia con base en Sapag Chain et al. (2014). Millones de pesos; recuperación al cierre: $170,8 millones.')

ax('A38', 'Flujo puro y del inversionista', '¿Qué diferencia hay entre el flujo puro y el financiado?', ['flujo de caja', 'flujo puro', 'flujo del inversionista', 'financiado', 'económico', 'financiero'],
   T(['Concepto', 'Año 0'] + AN, [
       ('Flujo de caja puro', '−402,1', '−80,6', '160,3', '151,0', '104,7', '419,4'),
       ('Préstamo y amortización', '122,6', '−21,0', '−22,6', '−24,4', '−26,3', '−28,4'),
       ('Interés', '', '−9,6', '−8,0', '−6,2', '−4,3', '−2,2'),
       ('Flujo de caja del inversionista', '−279,5', '−111,2', '129,7', '121,9', '78,5', '389,8')], num=(1, 2, 3, 4, 5, 6)) +
   NOTA('El flujo puro se descuenta a Ku (8,13%) y el del inversionista, a Ke (8,22%). Con el crédito, el VAN pasa de $140,2 a $144,6 millones.'),
   'Fuente: Elaboración propia. Millones de pesos. El interés también cambia el impuesto.')

ax('A39', 'Indicadores financieros', '¿Qué dicen el VAN, la TIR y el período de recuperación?', ['VAN', 'TIR', 'payback', 'recuperación', 'indicadores'],
   T(['Indicador', 'Flujo puro', 'Flujo del inversionista'], [
       ('Tasa de descuento', 'Ku = 8,13%', 'Ke = 8,22%'),
       ('Inversión o aporte del año 0', '$402,1 millones', '$279,5 millones'),
       ('VAN', '$140,2 millones', '$144,6 millones'),
       ('TIR', '16,13%', '18,41%'),
       ('Recuperación simple', '4,16 años', '4,16 años'),
       ('Recuperación descontada', '4,51 años', '4,45 años')], num=(1, 2)) +
   NOTA('VAN ajustado (VAN puro + VAN de la deuda): $145,4 millones.'),
   'Fuente: Elaboración propia.')

ax('A40', 'Punto de equilibrio', '¿Cuál es el punto de equilibrio?', ['punto de equilibrio', 'equilibrio', 'margen unitario', 'costos fijos'],
   T(['Concepto'] + AN, [
       ('Instalaciones proyectadas', '270', '505', '640', '650', '785'),
       ('Margen unitario (millones)', '0,68', '0,75', '0,78', '0,78', '0,78'),
       ('Costos fijos y depreciación (millones)', '287,2', '326,8', '382,5', '358,2', '361,9'),
       ('Equilibrio (instalaciones)', '423', '435', '493', '462', '463'),
       ('Ventas de equilibrio (millones)', '1.741,7', '1.816,2', '2.068,7', '1.936,2', '1.944,0'),
       ('Sobre (bajo) el equilibrio', '−153', '70', '147', '188', '322')], num=(1, 2, 3, 4, 5)),
   'Fuente: Elaboración propia.')

ax('A41', 'Riesgo, inflación y dólar', '¿Qué riesgos tiene el negocio y qué pasa con la inflación o el dólar?', ['riesgo', 'sistemático', 'no sistemático', 'inflación', 'devaluación', 'dólar'],
   T(['Riesgo', 'Cómo entra en la evaluación'], [
       ('De mercado y país (sistemático)', 'En la tasa: beta de 1,03 sin deuda, premio de 4,23% y riesgo país de 1,10%'),
       ('Del proyecto (propio)', 'La norma, el costo del kit y la captación: reglas de etapas y escenarios'),
       ('Inflación', 'Flujos en pesos reales de 2026; la deuda se lleva a costo real con 3% de inflación. A octubre, la inflación llegó a 4,5%'),
       ('Dólar', 'Cada $10 de alza suma $25.229 al kit; unos $30 más dejan el VAN puro en cero'),
       ('Mitigación', 'Contrato a precio fijo por doce meses y forward por embarque')], anchos=['28%', '72%']),
   'Fuente: Elaboración propia con base en Damodaran (2026a y 2026b), Banco Central de Chile (2026) e INE (2026).')

ax('A42', 'Gasto y ahorro por kilometraje', '¿Y si el conductor maneja menos?', ['kilometraje', 'gasto en bencina', 'ahorro', 'recuperación', 'intensidad de uso', 'rango'],
   T(['Km diarios', 'Gasto al mes', 'Ahorro Esencial', 'Meses', 'Ahorro Plus', 'Meses'], [
       ('80', '$319.845', '$46.377', '99,0', '$57.572', '91,9'),
       ('120', '$479.767', '$69.566', '66,0', '$86.358', '61,3'),
       ('150', '$599.709', '$86.958', '52,8', '$107.948', '49,0'),
       ('200', '$799.612', '$115.944', '39,6', '$143.930', '36,8'),
       ('213 (referencia)', '$851.587', '$123.480', '37,2', '$153.286', '34,5'),
       ('250', '$999.515', '$144.930', '31,7', '$179.913', '29,4')], num=(1, 2, 3, 4, 5)) +
   NOTA('Meses para recuperar el precio con IVA. Con 120 km diarios o menos, Plus tarda más de cinco años en pagarse.'),
   'Fuente: Elaboración propia. Seis días a la semana, 10 km por litro (supuesto), bencina 93 a $1.538,9 y ahorro simulado de 14,5% y 18,0%.')

def FIG(nombre, alt):
    return f'<figure class="fig-anx"><img src="img/anexos/{nombre}.png" alt="{alt}"></figure>'

# Figuras del informe (entregadas por el equipo en Full HD).
ax('A43', 'Organigrama', '¿Cómo se organiza la empresa?', ['organigrama', 'estructura', 'cargos', 'jefaturas', 'red'],
   FIG('organigrama', 'Organigrama de Lumine Motors'), 'Fuente: Elaboración propia. Los cargos de la red entran desde el tercer año.', fondo='blanco')
ax('A44', 'La operación año a año', '¿Cómo crece la operación en cinco años?', ['operación', 'dúos', 'pauta', 'biblioteca', 'red', 'Gantt', 'crecimiento'],
   FIG('operacion-5-anos', 'Carta Gantt de la operación, años 1 a 5'), 'Fuente: Elaboración propia con el libro de cálculo del proyecto. Año de operación: julio a junio; escenario central.')
ax('A45', 'El kit, vista superior', '¿Cómo va montado el kit en el auto?', ['kit', 'vista superior', 'motores en rueda', 'batería', 'unidad de control', 'freno'],
   FIG('kit-vista-superior', 'Kit de hibridación aditiva, vista superior'), 'Fuente: Elaboración propia. Imagen esquemática.')
ax('A46', 'Mapa estratégico', '¿Cómo se conectan los objetivos de la estrategia?', ['mapa estratégico', 'Kaplan', 'Norton', 'objetivos', 'perspectivas', 'BSC'],
   FIG('mapa-estrategico', 'Mapa estratégico de Lumine Motors'), 'Fuente: Elaboración propia con base en Kaplan y Norton (2004).')
ax('A47', 'Puesta en marcha 2027 y 2028', '¿Qué pasa antes de abrir el taller?', ['puesta en marcha', 'Gantt', 'cronograma', 'proyecto experimental', 'preapertura', 'norma'],
   FIG('puesta-en-marcha', 'Carta Gantt de la puesta en marcha'), 'Fuente: Elaboración propia con los plazos del Decreto Supremo N° 67 de 2020. Fecha de la norma y plazo de la autorización: supuestos del equipo.')
ax('A48', 'Flujo operacional', '¿Cómo funciona la operación, de la cotización a la posventa?', ['flujo operacional', 'proceso', 'diagrama', 'layout', 'funcionamiento', 'posventa'],
   FIG('flujo-operacional', 'Flujo operacional de Lumine Motors'), 'Fuente: Elaboración propia. RT: Responsable Técnico; IC: Ingeniería de Calibración; REP: responsabilidad extendida del productor.')
ax('A49', 'Matriz de Ansoff', '¿Cómo entra y cómo crece Lumine?', ['Ansoff', 'crecimiento', 'desarrollo de producto', 'penetración', 'diversificación'],
   FIG('ansoff', 'Matriz de Ansoff y ruta de crecimiento'), 'Fuente: Elaboración propia con base en Ansoff (1957).')
ax('A50', 'Mapa de posicionamiento', '¿Dónde se ubica Lumine frente a las alternativas?', ['posicionamiento', 'mapa perceptual', 'competidores', 'precio', 'antigüedad'],
   FIG('posicionamiento', 'Mapa de posicionamiento'), 'Fuente: Elaboración propia con base en BioBioChile (2026), Gasco (s.f.), Subsecretaría de Transportes (2026a), Chileautos (2026), Autofact (2026) y Autocosmos (2026).')
ax('A51', 'Modelo de negocio completo', '¿Cómo es el modelo de negocio, bloque por bloque?', ['Canvas', 'lienzo', 'modelo de negocio', 'Osterwalder', 'nueve bloques'],
   FIG('canvas', 'Modelo de negocio en nueve bloques'), 'Fuente: Elaboración propia con base en Osterwalder y Pigneur (2012).')

# Rótulos cortos para el índice, cuando el título no cabe.
CORTO = {'A2': 'Proyecto experimental', 'A12': 'Encuesta: precio y pago'}

# Índice por área (cada código aparece una vez).
GRUPOS = [
 ('Estrategia e investigación', ['A51', 'A17', 'A18', 'A19', 'A20', 'A21', 'A46', 'A13', 'A22', 'A27', 'A25', 'A26']),
 ('Plan comercial', ['A45', 'A42', 'A3', 'A4', 'A49', 'A50', 'A14', 'A12', 'A5', 'A23', 'A24']),
 ('Operación y personas', ['A47', 'A2', 'A48', 'A9', 'A44', 'A28', 'A29', 'A43', 'A30', 'A11', 'A31', 'A32', 'A10']),
 ('Números', ['A1', 'A33', 'A34', 'A35', 'A36', 'A37', 'A15', 'A38', 'A7', 'A8', 'A39', 'A40', 'A6', 'A16', 'A41']),
]

# Preguntas tipo del cuestionario de Integrador II y el anexo que las respalda.
PREGUNTAS_TIPO = [
 ('Análisis estratégico', '1 y 2', 'Herramientas del macro y microentorno', 'A17'),
 ('Análisis estratégico', '3 y 4', 'Cinco fuerzas y atractivo de la industria', 'A18'),
 ('Análisis estratégico', '5', 'Cadena de valor', 'A19'),
 ('Análisis estratégico', '6', 'FODA', 'lámina 10'),
 ('Análisis estratégico', '7 a 11', 'Estrategia genérica y ventaja competitiva', 'A13 y A20'),
 ('Análisis estratégico', '12 a 15', 'Control estratégico, Cuadro de Mando Integral y mapa estratégico', 'A21 y A46'),
 ('Modelo de negocios', '16 a 24', 'Lienzo, propuesta de valor, recursos, costos y canales', 'lámina 12 y A51'),
 ('Plan de marketing', '25 a 29 y 34', 'Segmentación y perfil de clientes', 'A22'),
 ('Plan de marketing', '30 y 31', 'Demanda y pronóstico de ventas', 'A23 y A5'),
 ('Plan de marketing', '33', 'Matriz de Ansoff y posicionamiento', 'A49 y A50'),
 ('Plan de marketing', '35 y 37', 'Indicadores de marketing', 'A21'),
 ('Plan de marketing', '36', 'Mix de marketing', 'lámina 24 y A4'),
 ('Plan de marketing', '38', 'Presupuesto de marketing', 'A24'),
 ('Investigación de mercados', '39 a 41', 'Datos, objetivo y tipo de investigación', 'láminas 14 y 15'),
 ('Investigación de mercados', '42 a 49', 'Población, muestra, error y trabajo de campo', 'A25'),
 ('Investigación de mercados', '48 y 50', 'Gráficos e hipótesis', 'lámina 19 y A26'),
 ('Investigación de mercados', '51', 'Entrevistas a expertos', 'láminas 15 y 16'),
 ('Investigación de mercados', '52 a 54', 'Mercado potencial, meta y demanda', 'A27'),
 ('Plan de operaciones', '56 y 57', 'Flujo operacional y equipamiento del taller', 'A48 y A28'),
 ('Plan de operaciones', '58', 'Rendimiento operacional', 'A21, A9 y A44'),
 ('Plan de operaciones', '59 y 60', 'Presupuesto e inversión de operaciones', 'A29 y A28'),
 ('Plan de recursos humanos', '61 y 65', 'Estructura organizacional', 'A43 y A30'),
 ('Plan de recursos humanos', '62, 66 y 67', 'Selección, análisis de puestos y formación', 'A11'),
 ('Plan de recursos humanos', '63', 'Remuneraciones', 'A31'),
 ('Plan de recursos humanos', '68', 'Presupuesto de recursos humanos', 'A32'),
 ('Plan financiero', '69, 102 y 105', 'Flujo de caja, flujo puro y financiado', 'A38 y A36'),
 ('Plan financiero', '70', 'VAN, TIR y período de recuperación', 'A39'),
 ('Plan financiero', '71 a 77 y 101', 'Tasas, CAPM, WACC y beta', 'A7'),
 ('Plan financiero', '78, 88, 97 y 100', 'Financiamiento y estructura de capital', 'A8 y A38'),
 ('Plan financiero', '79', 'Punto de equilibrio', 'A40'),
 ('Plan financiero', '80', 'Sensibilizaciones', 'A16 y A6'),
 ('Plan financiero', '81 a 83 y 103', 'Depreciación y valor de desecho', 'A35'),
 ('Plan financiero', '84 a 87 y 104', 'Inversión inicial y su calendario', 'A33 y A34'),
 ('Plan financiero', '90 a 92', 'Capital de trabajo', 'A37 y A15'),
 ('Plan financiero', '93 y 99', 'Costos variables y EBITDA', 'A36 y A1'),
 ('Plan financiero', '94 y 95', 'Supuestos de demanda y crecimiento', 'A23 y A44'),
 ('Plan financiero', '74, 96, 98 y 106', 'Riesgo, inflación y dólar', 'A41'),
]
