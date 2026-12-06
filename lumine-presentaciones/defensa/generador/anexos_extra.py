"""Anexos de apoyo para las preguntas tipo de la comisión (cuestionario de Integrador II).

Cada anexo responde un grupo de preguntas del cuestionario y usa solo tablas y cifras del informe final. armar.py los
agrega después del A16. GRUPOS ordena el índice por área y PREGUNTAS_TIPO dice qué anexo abrir para cada pregunta.
"""

def T(cab, filas, num=(), anchos=None, grande=False):
    """Tabla compacta de 24 px. num: índices de columnas numéricas (alineadas a la derecha)."""
    th = ''.join(f'<th class="{"r" if i in num else ""}"{f" style={chr(34)}width:{anchos[i]}{chr(34)}" if anchos and anchos[i] else ""}>{c}</th>' for i, c in enumerate(cab))
    tr = ''
    for f in filas:
        if isinstance(f, str):
            tr += f'<tr class="grupo"><td colspan="{len(cab)}">{f}</td></tr>'
            continue
        clase = ' class="total"' if f[0].startswith('Total') or f[0].startswith('Inversión total') or f[0].startswith('Flujo de caja') else ''
        tr += f'<tr{clase}>' + ''.join(f'<td class="{"r" if i in num else ""}">{c}</td>' for i, c in enumerate(f)) + '</tr>'
    return f'<table class="tabla t24{" t28" if grande or len(filas) <= 8 else ""}"><tr>{th}</tr>{tr}</table>'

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
   NOTA('Estrategia: diferenciación enfocada · Inimitable por: trayectoria (modelo a modelo) y encaje de actividades · Protección: Ley N° 19.039, art. 86 · cifrado en la unidad de control · licencia sin archivos · confidencialidad'),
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
       ('Error y confianza', 'Aleatoria con 95% y 5%: n = 1,96² × 0,5 × 0,5 / 0,05² = 384,2 → 385 · sin marco muestral: indicativos')], anchos=['22%', '78%']),
   'Fuente: Encuesta del equipo, n = 196, 2026.')

ax('A26', 'Hipótesis y pruebas', '¿Qué hipótesis plantearon y cuáles se cumplieron?', ['hipótesis', 'pruebas', 'chi-cuadrado', 'significancia', 'encuesta', 'resultados'],
   T(['Hipótesis', 'Prueba', 'Resultado'], [
       ('H1. Más intención en el uso laboral', 'z de dos proporciones', 'Se confirmó: 69,4% frente a 41,2% (z&nbsp;=&nbsp;3,95; p&nbsp;<&nbsp;0,001)'),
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
       ('Meses hasta la apertura (n)', '5', '4', '3', '2', '1', '0', ''),
       ('Equivalente en la apertura', '6,8', '26,9', '48,5', '54,3', '20,9', '63,9', '221,3')], num=(1, 2, 3, 4, 5, 6, 7), grande=True) +
   NOTA('Equivalente = desembolso × (1 + i)ⁿ · i = (1 + Ku)^(1/12) − 1 = 1,0813^(1/12) − 1 = <b style="color:var(--ac)">0,65% mensual</b>') +
   NOTA('Costo financiero del calendario: +$2,7 M · todo en enero: +$7,2 M').replace('margin-top:16px', 'margin-top:4px'),
   'Fuente: Elaboración propia con base en Sapag Chain et al. (2014). Millones de pesos, de enero a junio de 2028; la apertura es en julio de 2028.')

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

# ------------------------------------------------------------------ Ayuda de memoria para la defensa (06-12)
# Complementan los anexos con lo que la comisión pregunta de teoría: herramienta, supuesto, alternativa, fórmula y
# cifra. Solo datos y palabras clave, nunca la respuesta redactada. «*»: cálculo propio para la defensa, rehecho con
# los flujos del informe.
PROPIO = ' * Cálculo propio con las cifras del proyecto.'
F_AUT = 'Fuente: Elaboración propia con base en los autores citados.'

ax('A52', 'PESTEL ponderado', '¿Cómo ponderaron el macroentorno?', ['PESTEL', 'macroentorno', 'pesos', 'puntaje', 'balance', 'entorno', 'legal'],
   T(['Factor', 'Peso', 'Puntaje', 'Aporte', 'Lo que pesa'], [
       ('Político', '10%', '+1', '+0,10', 'Dirección climática; nada para el auto en uso'),
       ('Económico', '15%', '−1', '−0,15', 'Combustible caro; pago en caída; dólar y litio al alza'),
       ('Social', '15%', '+3', '+0,45', 'El conductor conserva su auto'),
       ('Tecnológico', '25%', '+4', '+1,00', 'Tecnología a escala, vendida como kit en otros mercados'),
       ('Ambiental', '10%', '+2', '+0,20', 'Ciudad saturada; reduce emisiones sin eliminarlas'),
       ('Legal', '25%', '+1', '+0,25', 'Ley de 2026 y vía experimental; sin norma no se vende'),
       ('Total', '100%', '', '+1,85', 'Favorable moderado')], num=(1, 2, 3), anchos=['16%', '9%', '11%', '10%', '54%']) +
   NOTA('Escala −5 a +5 · 25%: si el negocio existe · 15%: tamaño de la demanda · 10%: resto · Legal en −1: +1,35*'),
   'Fuente: Elaboración propia.' + PROPIO)

ax('A53', 'Factores críticos de éxito', '¿Qué exige la industria a cualquier actor?', ['factores críticos', 'FCE', 'Grant', 'industria', 'condición de entrada'],
   T(['Factor', 'Qué exige', 'Rol'], [
       ('Gestión regulatoria continua', 'Proyecto experimental; autorizar taller, kit y modelo', 'Condición de entrada'),
       ('Facilidades de pago', 'Fraccionar varios millones', 'Condición de entrada'),
       ('Integración y calibración por modelo', 'Calibración que no se compra', 'Calidad · lenta'),
       ('Técnicos de alta tensión', 'Sobre 60 V en continua; escasez país', 'Calidad · lenta'),
       ('Logística de insumos críticos', 'Baterías como mercancía peligrosa', 'Margen en régimen'),
       ('Estandarización del taller', 'Secuencia fija: costo, capacidad, réplica', 'Margen en régimen'),
       ('Credibilidad del ahorro', 'Probar y observar antes de comprar', 'Interés → compra')], anchos=['34%', '44%', '22%']) +
   NOTA('Factor crítico (industria): técnicos de alta tensión → fortaleza (Lumine): F4, Habilita → ventaja sostenible: biblioteca'),
   'Fuente: Elaboración propia con base en Grant (2010) y Rogers (2003).')

def _cuad(nombre, items):
    filas = ''.join(f'<p style="font:400 24px/1.25 Archivo,sans-serif;padding:7px 0;border-bottom:1px solid var(--ln);white-space:nowrap">'
                    f'<b style="font:700 24px ArchivoC,sans-serif;color:var(--ac);display:inline-block;width:50px">{c}</b>{t}</p>' for c, t in items)
    return (f'<div><p style="font:500 24px ArchivoSC,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--ac);'
            f'border-bottom:2px solid var(--fg);padding-bottom:6px">{nombre}</p>{filas}</div>')
ax('A54', 'FODA con sus códigos', '¿Qué dice cada código del FODA?', ['FODA', 'fortalezas', 'debilidades', 'oportunidades', 'amenazas', 'códigos'],
   '<div style="display:grid;grid-template-columns:1fr 1fr;gap:30px 56px">' +
   _cuad('Fortalezas', [('F1', 'Integración propia: calibración por modelo'), ('F2', 'Biblioteca de calibraciones y consumo medido'),
                        ('F3', 'Ahorro estimado antes y medido a tres meses'), ('F4', 'Formación y validación propias de técnicos'),
                        ('F5', 'Plataforma comercial con verificador y estimador')]) +
   _cuad('Debilidades', [('D1', 'Ahorro variable: promesa como intervalo'), ('D2', 'Gestión técnica modelo a modelo'), ('D3', 'Alto precio al contado')]) +
   _cuad('Oportunidades', [('O1', 'Segmento sin competidores directos (rivalidad)'), ('O2', 'Vía formal para probar (legal)'),
                           ('O3', 'Gasto alto en un parque que se conserva'), ('O4', 'Componentes maduros a escala (tecnológico)'),
                           ('O5', 'Metas climáticas sin solución al auto en uso')]) +
   _cuad('Amenazas', [('A1', 'Sin norma no hay venta ni certificado (legal)'), ('A2', 'Vía abierta a entrantes: Movener, Reborn'),
                      ('A3', 'Sustitutos sin riesgo regulatorio e inercia'), ('A4', 'Kit importado; dólar y litio al alza'),
                      ('A5', 'Economía en contracción (económico)'), ('A6', 'Escasez de técnicos de alta tensión')]) + '</div>',
   'Fuente: Elaboración propia. Entre paréntesis, la herramienta de origen.')

ax('A55', 'Cruce FODA: once estrategias', '¿De qué cruce sale cada estrategia?', ['cruce', 'FODA', 'Weihrich', 'TOWS', 'estrategias', 'FO', 'FA', 'DO', 'DA', 'temas'],
   T(['N°', 'Estrategia', 'Cruce', 'Tema'], [
       ('FO1', 'Calibrar primero los modelos más frecuentes del alto kilometraje', 'F1, F2 · O1, O3', 'Acceso comercial'),
       ('FO2', 'Proyecto experimental y sus resultados para la norma', 'F1, F3 · O2', 'Habilitación formal'),
       ('FO3', 'Licenciar el método a talleres de regiones, con norma', 'F2, F4 · O1, O2', 'Conocimiento y escala'),
       ('FA1', 'Mismo auto, sin enchufe ni límite de antigüedad; ahorro frente a cuota', 'F1, F3 · A3', 'Acceso comercial'),
       ('FA2', 'Validar a cada técnico antes de la alta tensión', 'F4 · A6', 'Conocimiento y escala'),
       ('FA3', 'Calibraciones como secreto empresarial; retener técnicos', 'F2 · A2', 'Conocimiento y escala'),
       ('FA4', 'Convenios con aseguradora y planta de revisión técnica', 'F3 · A1', 'Habilitación formal'),
       ('DO1', 'Medir con línea base y un tercero antes de comunicar', 'D1 · O2', 'Conocimiento y escala'),
       ('DO2', 'Cuotas con procesador de pagos, sin crédito propio', 'D3 · O3', 'Acceso comercial'),
       ('DO3', 'Procedimiento común de calibración', 'D2 · O4', 'Conocimiento y escala'),
       ('DA1', 'Licitación, precio fijo por doce meses y cobertura cambiaria', 'D3 · A4', 'Acceso comercial')],
     anchos=['7%', '57%', '16%', '20%']),
   'Fuente: Elaboración propia con base en Weihrich (1982) y Kaplan y Norton (2004).')

# Curva de Bass dibujada con la fórmula (forma, no cifras): central y contraste bajo.
def _bass_svg(w=820, h=470):
    import math
    x0, x1, y0, y1, T_ = 70, w - 20, h - 70, 30, 15
    def F(t, p, q): return (1 - math.exp(-(p + q) * t)) / (1 + q / p * math.exp(-(p + q) * t))
    def pts(fn):
        return ' '.join(f'{x0 + (x1 - x0) * t / T_:.1f},{y0 - (y0 - y1) * fn(t):.1f}' for t in [i / 10 for i in range(0, T_ * 10 + 1)])
    nuevas = [F(t + .1, .03, .38) - F(t, .03, .38) for t in [i / 10 for i in range(0, T_ * 10)]]
    mx = max(nuevas)
    camp = ' '.join(f'{x0 + (x1 - x0) * (i / 10) / T_:.1f},{y0 - (y0 - y1) * .55 * v / mx:.1f}' for i, v in enumerate(nuevas))
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="overflow:visible">'
            f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="var(--fg)" stroke-width="2"/>'
            f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="var(--fg)" stroke-width="2"/>'
            f'<polyline points="{camp}" fill="none" stroke="var(--mu)" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>'
            f'<polyline points="{pts(lambda t: F(t, .0026, .53))}" fill="none" stroke="var(--fg)" stroke-width="3" stroke-dasharray="14 10"/>'
            f'<polyline points="{pts(lambda t: F(t, .03, .38))}" fill="none" stroke="var(--ac)" stroke-width="5"/>'
            f'<text x="{x0 - 14}" y="{y1 + 8}" text-anchor="end" style="font:500 22px ArchivoC,sans-serif;fill:var(--mu)">m</text>'
            f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="var(--ln)" stroke-width="1.5" stroke-dasharray="6 6"/>'
            f'<text x="{x1}" y="{y0 + 40}" text-anchor="end" style="font:400 22px Archivo,sans-serif;fill:var(--mu)">tiempo →</text>'
            + ''.join(f'<line x1="{x0 + 24}" y1="{y1 + 38 + k * 36}" x2="{x0 + 70}" y2="{y1 + 38 + k * 36}" stroke="{c}" stroke-width="{sw}"{da}/>'
                      f'<text x="{x0 + 82}" y="{y1 + 46 + k * 36}" style="font:500 22px Archivo,sans-serif;fill:var(--fg)">{t}</text>'
                      for k, (c, sw, da, t) in enumerate([('var(--ac)', 5, '', 'Acumulada, central'), ('var(--fg)', 3, ' stroke-dasharray="14 10"', 'Acumulada, contraste bajo'),
                                                          ('var(--mu)', 3, ' stroke-dasharray="2 8" stroke-linecap="round"', 'Nuevas por período, central')]))
            + '</svg>')
ax('A56', 'Modelo de Bass', '¿Cómo se reparte la adopción en el tiempo?', ['Bass', 'difusión', 'adopción', 'p', 'q', 'innovación', 'imitación', 'curva S', 'Sultan'],
   '<div style="display:grid;grid-template-columns:820px 1fr;gap:56px;align-items:start">' + _bass_svg() +
   T(['', 'Central', 'Contraste bajo'], [
       ('p (innovación)', '0,03', '0,0026'),
       ('q (imitación)', '0,38', '0,53'),
       ('Origen', '213 aplicaciones (Sultan et al., 1990)', 'Híbridos en Chile, 2018–2025'),
       ('Demanda', '807 → 2.212 autos al año', '≈ 1.100 atendibles en 5 años')], anchos=['26%', '40%', '34%']) + '</div>' +
   NOTA('m = 22.561 · adopción en t ÷ no adoptantes = p + q × F(t) · instalaciones = mín(pedidos, dúos, kits): 44% a 57% de la demanda atendible'),
   'Fuente: Elaboración propia con base en Bass (1969), Sultan, Farley y Lehmann (1990) y Massiani y Gohs. Curva ilustrativa.')

ax('A57', 'Fórmulas de las tasas', '¿Cómo se calcula cada tasa?', ['fórmulas', 'CAPM', 'Ku', 'Ke', 'Kd', 'Fisher', 'Hamada', 'beta', 'WACC', 'VAN ajustado', 'Myers', 'pizarra'],
   T(['Concepto', 'Fórmula', 'Con las cifras de Lumine'], [
       ('Ku (CAPM, Sharpe)', 'Rf + βu × (Rm − Rf)', '2,63% + 1,03 × 5,33% = 8,13%'),
       ('Premio (Rm − Rf)', 'Mercado maduro + riesgo país', '4,23% + 1,10% = 5,33%'),
       ('βu ponderado', 'w × 1,13 + (1 − w) × 0,71', 'w = 76,8% (kit / ingreso) → 1,03'),
       ('Kd real (Fisher)', '(1 + nominal) / (1 + inflación) − 1', '1,111 / 1,03 − 1 = 7,86%'),
       ('βd', '(Kd − Rf) / (Rm − Rf)', '(7,86% − 2,63%) / 5,33% = 0,98'),
       ('βl, Hamada general', 'βu + (βu − βd) × (1 − t) × D/P', '1,03 + 0,05 × 0,77 × 42,37% = 1,05'),
       ('βl, Hamada clásico', 'βu × [1 + (1 − t) × D/P]', '1,03 × 1,326 = 1,37*'),
       ('Ke', 'Rf + βl × (Rm − Rf)', '2,63% + 1,05 × 5,33% = 8,22%'),
       ('WACC (referencia)', 'P/V × Ke + D/V × Kd × (1 − t)', '70,24% × 8,22% + 29,76% × 7,86% × 0,77 = 7,58%'),
       ('VAN ajustado (Myers)', 'VAN puro + VP del ahorro tributario', '140,2 + 5,2 = $145,4 M')], anchos=['22%', '36%', '42%'], grande=True),
   'Fuente: Elaboración propia con base en Damodaran (2026a y 2026b) y Banco Central de Chile (2026).' + PROPIO)

ax('A58', 'Fórmulas del flujo', '¿Cómo se calcula cada indicador del flujo?', ['fórmulas', 'VAN', 'TIR', 'recuperación', 'cuota francesa', 'calendario', 'equilibrio', 'escudo tributario', 'pizarra'],
   T(['Concepto', 'Fórmula', 'Con las cifras de Lumine'], [
       ('VAN', 'Σ FCₜ / (1 + k)ᵗ', '$140,2 M a Ku · $144,6 M a Ke'),
       ('TIR', 'Σ FCₜ / (1 + TIR)ᵗ = 0', '16,13% · 18,41% · signos − − + + + +'),
       ('Recuperación', 'Año previo + saldo / flujo siguiente', '4 + 66,7 / 419,4 = 4,16'),
       ('Recuperación descontada', 'Con los flujos descontados', '4 + 143,5 / 283,7 = 4,51'),
       ('Calendario de inversiones', 'Σ desembolso × (1 + i)ⁿ', 'i = 1,0813^(1/12) − 1 = 0,65% al mes'),
       ('Cuota francesa', 'D × Kd / [1 − (1 + Kd)⁻ⁿ]', '122,6 × 7,86% / [1 − 1,0786⁻⁵] = 30,6'),
       ('Ahorro tributario', 't × intereses', '23% × 30,4 = 7,0 → a Kd: 5,2'),
       ('Capital de trabajo', 'Compras antes de abrir + déficit máximo', '49,6 + 180,8 (mes 10) = 230,4'),
       ('Valor de desecho contable', 'Valor libro + garantía', '54,1 + 3,6 = 57,7'),
       ('Equilibrio', '(CF + D y A − aporte red) / margen ponderado', '60% Plus · 40% Esencial → 423 · 435')], anchos=['24%', '36%', '40%'], grande=True),
   'Fuente: Elaboración propia con base en Sapag Chain et al. (2014). Millones de pesos.')

ax('A59', 'Fórmulas del mercado', '¿Cómo se calcula cada cifra del mercado?', ['fórmulas', 'techo', 'muestra', 'costo por cotización', 'conversión', 'capacidad', 'razón de probabilidades', 'pizarra'],
   T(['Concepto', 'Fórmula', 'Con las cifras de Lumine'], [
       ('Techo de adopción (m)', 'Potencial × usa bencina × intención', '73.908 × 95,8% × 31,9% ≈ 22.561'),
       ('Costo por cotización', 'Costo por clic ÷ conversión del clic', 'US$0,70 ÷ 7,52% × $984,49 = $9.164'),
       ('Conversión a pedido', 'Mes 1 → mes 12', '15% (< 20,9%) → 30% (< 31,9%)'),
       ('Capacidad', 'Autos al mes por dúo', '15 · 60% y 80% al partir · dúo nuevo sobre 80%'),
       ('Instalaciones', 'mín(pedidos, capacidad, kits)', '2.850 = 12,6% del techo'),
       ('Muestra aleatoria', 'n = z² × p × (1 − p) / e²', '1,96² × 0,25 / 0,05² = 384,2 → 385'),
       ('Razón de probabilidades', 'Chances ≥ 4.000 km ÷ chances < 4.000 km', '2,59'),
       ('Recuperación del cliente', 'Precio ÷ ahorro mensual', '$5.290.000 ÷ $153.286 = 34,5 meses')], anchos=['26%', '36%', '38%']),
   'Fuente: Elaboración propia con base en INE (2025) y la encuesta del equipo, n = 196, 2026.')

ax('A60', 'Variantes de las tasas', '¿Y con otro método o con otra tasa?', ['variantes', 'Hamada clásico', 'recargo', 'autopartes', 'riesgo país', 'WACC', 'tasa', 'otro método'],
   T(['Variante', 'Resultado', 'Caso base'], [
       ('Hamada clásico*', 'βl 1,37 · Ke 9,93% · VAN del socio ≈ $115 M', 'βl 1,05 · Ke 8,22% · $144,6 M'),
       ('Kd sin recargo', 'Kd 4,95% · βd 0,44* · βl 1,23* · Ke 9,17%*', 'Kd 7,86% · βd 0,98 · Ke 8,22%'),
       ('Solo autopartes', 'Ku 8,65%', 'Ku 8,13%'),
       ('Riesgo país sin beta*', 'Ku 8,10%', 'Ku 8,13%'),
       ('Ku de 10%*', 'VAN puro ≈ $102,5 M', '$140,2 M'),
       ('WACC de 7,58%*', 'VAN puro ≈ $152 M', 'VAN ajustado $145,4 M'),
       ('TIR del flujo puro', 'VAN = 0 a 16,13%', 'Ku 8,13%')], anchos=['24%', '42%', '34%']),
   'Fuente: Elaboración propia.' + PROPIO)

ax('A61', 'Variantes del flujo', '¿Y si cambia un supuesto del flujo?', ['variantes', 'valor de desecho', 'recuperaciones', 'proyecto experimental', 'desfase', 'umbral', 'pago contra embarque'],
   T(['Variante', 'Resultado', 'Caso base'], [
       ('Sin recuperaciones del año 5', 'VAN puro −$14,4 M · socio −$9,4 M', 'Recuperaciones $228,5 M'),
       ('Desecho económico*', '≈ $2.200 M', 'Contable $57,7 M'),
       ('Con el proyecto experimental', 'Inversión $443,8 M · VAN $104,9 M', '$402,1 M · $140,2 M'),
       ('Capital de trabajo por desfase, 60 días*', '≈ $194 M', 'Déficit máximo $180,8 M'),
       ('Pago contra embarque 5 años', 'VAN puro $118,7 M · +$27,1 M el año 2', '$140,2 M'),
       ('Toda la preapertura en enero', '+$7,2 M', 'Escalonada +$2,7 M'),
       ('VAN puro = 0', 'Kit +2,3% (≈ $75.000) · precio −1,96% · dólar ≈ +$30', 'Kit $3,23 M · tope $3,31 M'),
       ('Equilibrio', '423 el año 1 · 435 el año 2', '270 · 505 instalaciones')], anchos=['30%', '42%', '28%']),
   'Fuente: Elaboración propia. Millones de pesos.' + PROPIO)

def _paso(cuando, que, ac=False):
    return (f'<div style="border-top:5px solid {"var(--ac)" if ac else "var(--fg)"};padding-top:14px">'
            f'<p style="font:700 34px/1.1 ArchivoC,sans-serif;color:{"var(--ac)" if ac else "var(--fg)"}">{cuando}</p>'
            f'<p style="font:400 24px/1.3 Archivo,sans-serif;color:var(--fg);margin-top:8px">{que}</p></div>')
def _lista(nombre, items):
    return (f'<div><p style="font:500 24px ArchivoSC,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--ac);border-bottom:2px solid var(--fg);padding-bottom:6px">{nombre}</p>'
            + ''.join(f'<p style="font:400 24px/1.3 Archivo,sans-serif;padding:8px 0;border-bottom:1px solid var(--ln)">{i}</p>' for i in items) + '</div>')
ax('A62', 'Ruta crítica de la preapertura', '¿Por qué la preapertura dura seis meses?', ['ruta crítica', 'dinamómetro', 'preapertura', 'Gantt', 'plazo', 'atraso', 'seis meses'],
   '<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:22px">' +
   _paso('Mes −5', 'Orden del dinamómetro, 10% de anticipo', True) + _paso('6 a 8 sem.', 'Fabricación a pedido') + _paso('27 días', 'Flete marítimo a San Antonio') +
   _paso('≈ 1 sem.', 'Aduana y traslado') + _paso('2 meses', 'Instalar y calibrar') + _paso('Julio 2028', 'Apertura del taller', True) + '</div>'
   '<div style="position:relative;height:56px;margin-top:14px"><div style="position:absolute;left:0;width:calc(66.6% - 14px);top:8px;height:16px;border:2px solid var(--ac);border-top:0"></div>'
   '<p style="position:absolute;left:0;width:calc(66.6% - 14px);top:26px;text-align:center;font:700 26px ArchivoC,sans-serif;color:var(--ac)">11 a 13 semanas desde la orden</p></div>'
   '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:48px;margin-top:22px">' +
   _lista('En paralelo', ['Habilitación del local', 'Autorización sanitaria de la bodega', 'Kits: pedidos los dos últimos meses']) +
   _lista('Personas', ['Responsable Técnico: mes 1', 'Ingeniería de Calibración: mes 3', 'Dos técnicos: dos meses antes']) +
   _lista('Fuera de Lumine', ['Norma para sistemas aditivos', 'Autorización del taller', 'Atraso de la norma: posterga, no cambia el VAN']) + '</div>',
   'Fuente: Elaboración propia con plazos de proveedores de noviembre de 2026. Mes −5: enero de 2028.')

ax('A63', 'Recorridos de coherencia', '¿De dónde sale cada meta y dónde pesa en el flujo?', ['coherencia', 'recorrido', 'meta', 'CMI', 'FODA', 'flujo', 'hilo', 'F1', 'F2', 'F3', 'C2', 'A2'],
   T(['Meta del CMI', 'Origen', 'Dónde se ejecuta', 'En el flujo'], [
       ('F2 · kit hasta $3,23 M (alerta $3,31 M)', 'D3 × A4 → DA1', 'Abastecimiento: precio fijo y forward', 'Kit 76,8% del ingreso; $3,31 M: VAN puro = 0'),
       ('C2 · 80% con ahorro sobre el límite', 'D1 × O2 → DO1', 'Posventa: informe a tres meses', 'Conversión → instalaciones (inductor de F1)'),
       ('F3 · 3, 8 y 16 talleres', 'F2, F4 × O1, O2 → FO3', 'Ansoff: diversificación relacionada', 'Red: $24,1 · $52,8 · $97,0 M'),
       ('A2 · técnicos válidos al 100%', 'F4 × A6 → FA2', 'Lumine Habilita', '15 autos al mes por dúo → capacidad'),
       ('F1 · VAN > 0; equilibrio año 2', 'Cima del mapa', 'Teoría de evaluación', '$140,2 M · 505 frente a 435')], anchos=['29%', '19%', '25%', '27%']) +
   NOTA('Hilo: alza → segmento · PESTEL y Porter → O y A · cadena → F y D · cruce → 11 estrategias, 3 temas · CMI · planes → flujo'),
   'Fuente: Elaboración propia con base en Kaplan y Norton (2004) y Weihrich (1982).')

ax('A64', 'Estimador de ahorro', '¿Cómo se estimó el ahorro?', ['estimador', 'simulador', 'Willans', 'FASTSim', 'aprendizaje automático', 'conductores sintéticos', 'validación', 'cobertura'],
   T(['Perfil', 'Esencial', 'P10 a P90', 'Plus', 'P10 a P90'], [
       ('Colectivo', '14,5%', '13,1% a 15,9%', '18,0%', '16,4% a 19,5%'),
       ('Aplicación', '12,2%', '11,0% a 13,9%', '14,9%', '13,4% a 16,5%'),
       ('Particular', '11,8%', '10,2% a 13,0%', '14,1%', '12,5% a 15,7%')], num=(1, 2, 3, 4)) +
   T(['Etapa', 'Dato'], [
       ('Simulador', '1.300 kg · línea de Willans contra FASTSim, error 3,4% · asistencia bajo 70 km/h'),
       ('Conductores', '300 sintéticos (100 por perfil) · 1.037 tramos con GPS y 32 ciclos estándar'),
       ('Validación', '45 jornadas de 21 vehículos: error 1,1 → 2,0 puntos · cobertura del intervalo de 80%: 33% → 78%'),
       ('Alternativas', 'Datos del fabricante · ICCT · prueba en ruta (proyecto experimental)')], anchos=['18%', '82%']).replace('<table class="tabla', '<table style="margin-top:26px" class="tabla', 1),
   'Fuente: Elaboración propia. Ahorro mediano simulado, sin medición en autos chilenos.')

_MET = ['Herramienta', 'Supuesto clave', 'Alternativas']
_AM = ['26%', '34%', '40%']
ax('A65', 'Métodos de la estrategia', '¿Por qué esa herramienta y no otra? (estrategia)', ['métodos', 'alternativas', 'supuestos', 'teoría', 'autores', 'por qué no'],
   T(_MET, [
       ('PESTEL ponderado', 'Pesos y puntajes por juicio', 'PEST · STEEPLE · matriz EFE (David)'),
       ('Cinco fuerzas (Porter)', 'Industria definida; fuerzas estables', 'Grupos estratégicos · red de valor'),
       ('Factores críticos (Grant)', 'Reglas comunes antes de operar', 'Perfil competitivo (David)'),
       ('Cadena de valor (Porter)', 'Actividades separables', 'Recursos (Grant) · tienda de valor'),
       ('FODA cruzado (Weihrich)', 'Interno controlable; externo no', 'FODA simple · PEYEA · interna-externa'),
       ('Genérica (Porter)', 'Costo y diferenciación no se combinan', 'Reloj de Bowman · océano azul'),
       ('VRIO (Barney)', 'Recursos heterogéneos e inmóviles', 'Clasificación de Grant'),
       ('CMI (Kaplan y Norton)', 'Causa y efecto como hipótesis', 'Tableau de bord · OKR'),
       ('Canvas (Osterwalder)', 'Describe; no evalúa ni proyecta', 'Lean Canvas (Maurya)')], anchos=_AM, grande=True),
   F_AUT)

ax('A66', 'Métodos del mercado', '¿Por qué esa herramienta y no otra? (mercado)', ['métodos', 'alternativas', 'supuestos', 'Lambin', 'Bass', 'muestreo', 'precio', 'por qué no'],
   T(_MET, [
       ('Segmentación (Lambin)', 'Segmentos medibles, accesibles, distintos', 'A posteriori, por conglomerados'),
       ('Ansoff', '«Existente»: autos que circulan', 'BCG · integración vertical'),
       ('Posicionamiento', 'Beneficio y ocasión de uso', 'Calidad · ecológico · rostro conocido'),
       ('Precio por valor (Nagle)', 'Piso: costo · techo: ahorro', 'Costo más margen · competencia'),
       ('Escalera de precios', 'Puede anclar al alza', 'Van Westendorp · Gabor-Granger · conjunto'),
       ('Bass', 'm fijo; compra única; p y q estables', 'Exponencial · logístico · Delphi'),
       ('Tamaño (Sapag Chain)', 'Mínimo entre demanda y capacidad', 'Solo demanda · economías de escala'),
       ('Muestreo por cuotas', 'Sin marco muestral: indicativo', 'Aleatorio (385) · estratificado'),
       ('Intención declarada', 'Sobrestima la compra', 'Solo «definitiva y precio» · Juster')], anchos=_AM, grande=True),
   F_AUT)

ax('A67', 'Métodos de las finanzas', '¿Por qué ese método y no otro? (finanzas y operación)', ['métodos', 'alternativas', 'supuestos', 'CAPM', 'Hamada', 'Myers', 'Sapag', 'Mintzberg', 'por qué no'],
   T(_MET, [
       ('CAPM (Sharpe)', 'Solo premia el riesgo sistemático', 'Fama y French · APT · acumulación'),
       ('Hamada, forma general', 'Deuda con riesgo (βd)', 'Hamada clásico · Miles y Ezzell'),
       ('VAN ajustado (Myers)', 'Separa negocio y deuda', 'WACC: D/V fija, escudo inmediato'),
       ('Capital de trabajo', 'Déficit acumulado máximo, mes a mes', 'Contable · período de desfase'),
       ('Valor de desecho contable', 'Taller en marcha', 'Comercial · económico'),
       ('Escenarios y sensibilidad', 'Sin probabilidades', 'Monte Carlo · opciones reales'),
       ('Estructura simple (Mintzberg)', 'Empresa joven y pequeña', 'Funcional · burocracia profesional'),
       ('Formación (Becker, Spencer)', 'Específica: la paga la empresa', 'Formación general'),
       ('Carta Gantt', 'Duraciones conocidas; ruta crítica', 'PERT')], anchos=_AM, grande=True),
   F_AUT)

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
 ('Estrategia', ['A51', 'A17', 'A52', 'A18', 'A53', 'A19', 'A54', 'A55', 'A20', 'A13', 'A21', 'A46', 'A63', 'A65', 'A49', 'A50']),
 ('Mercado e investigación', ['A22', 'A25', 'A26', 'A12', 'A27', 'A56', 'A23', 'A5', 'A3', 'A64', 'A42', 'A4', 'A14', 'A24', 'A45', 'A59', 'A66']),
 ('Operación y personas', ['A47', 'A62', 'A2', 'A48', 'A9', 'A44', 'A28', 'A29', 'A1', 'A15', 'A43', 'A30', 'A11', 'A31', 'A32', 'A10']),
 ('Números', ['A33', 'A34', 'A35', 'A36', 'A37', 'A38', 'A39', 'A40', 'A7', 'A57', 'A8', 'A58', 'A6', 'A16', 'A41', 'A60', 'A61', 'A67']),
]

# Preguntas tipo del cuestionario de Integrador II y el anexo que las respalda.
PREGUNTAS_TIPO = [
 ('Análisis estratégico', '1 y 2', 'Herramientas del macro y microentorno', 'A17 y A52'),
 ('Análisis estratégico', '3 y 4', 'Cinco fuerzas y atractivo de la industria', 'A18'),
 ('Análisis estratégico', '5', 'Cadena de valor', 'A19'),
 ('Análisis estratégico', '6', 'FODA y su cruce', 'lámina 10, A54 y A55'),
 ('Análisis estratégico', '7 a 11', 'Estrategia genérica y ventaja competitiva', 'A13 y A20'),
 ('Análisis estratégico', '12 a 15', 'Control estratégico, Cuadro de Mando Integral y mapa estratégico', 'A21 y A46'),
 ('Modelo de negocios', '16 a 24', 'Lienzo, propuesta de valor, recursos, costos y canales', 'lámina 12 y A51'),
 ('Plan de marketing', '25 a 29 y 34', 'Segmentación y perfil de clientes', 'A22'),
 ('Plan de marketing', '30 y 31', 'Demanda y pronóstico de ventas', 'A23, A5 y A56'),
 ('Plan de marketing', '33', 'Matriz de Ansoff y posicionamiento', 'A49 y A50'),
 ('Plan de marketing', '35 y 37', 'Indicadores de marketing', 'A21'),
 ('Plan de marketing', '36', 'Mix de marketing', 'lámina 24 y A4'),
 ('Plan de marketing', '38', 'Presupuesto de marketing', 'A24'),
 ('Investigación de mercados', '39 a 41', 'Datos, objetivo y tipo de investigación', 'láminas 14 y 15'),
 ('Investigación de mercados', '42 a 49', 'Población, muestra, error y trabajo de campo', 'A25'),
 ('Investigación de mercados', '48 y 50', 'Gráficos e hipótesis', 'lámina 19 y A26'),
 ('Investigación de mercados', '51', 'Entrevistas a expertos', 'láminas 15 y 16'),
 ('Investigación de mercados', '52 a 54', 'Mercado potencial, meta y demanda', 'A27 y A59'),
 ('Plan de operaciones', '56 y 57', 'Flujo operacional y equipamiento del taller', 'A48 y A28'),
 ('Plan de operaciones', '58', 'Rendimiento operacional', 'A21, A9 y A44'),
 ('Plan de operaciones', '59 y 60', 'Presupuesto e inversión de operaciones', 'A29 y A28'),
 ('Plan de recursos humanos', '61 y 65', 'Estructura organizacional', 'A43 y A30'),
 ('Plan de recursos humanos', '62, 66 y 67', 'Selección, análisis de puestos y formación', 'A11'),
 ('Plan de recursos humanos', '63', 'Remuneraciones', 'A31'),
 ('Plan de recursos humanos', '68', 'Presupuesto de recursos humanos', 'A32'),
 ('Plan financiero', '69, 102 y 105', 'Flujo de caja, flujo puro y financiado', 'A38 y A36'),
 ('Plan financiero', '70', 'VAN, TIR y período de recuperación', 'A39'),
 ('Plan financiero', '71 a 77 y 101', 'Tasas, CAPM, WACC y beta', 'A7, A57 y A60'),
 ('Plan financiero', '78, 88, 97 y 100', 'Financiamiento y estructura de capital', 'A8 y A38'),
 ('Plan financiero', '79', 'Punto de equilibrio', 'A40'),
 ('Plan financiero', '80', 'Sensibilizaciones', 'A16, A6 y A61'),
 ('Plan financiero', '81 a 83 y 103', 'Depreciación y valor de desecho', 'A35'),
 ('Plan financiero', '84 a 87 y 104', 'Inversión inicial y su calendario', 'A33, A34 y A62'),
 ('Plan financiero', '90 a 92', 'Capital de trabajo', 'A37 y A15'),
 ('Plan financiero', '93 y 99', 'Costos variables y EBITDA', 'A36 y A1'),
 ('Plan financiero', '94 y 95', 'Supuestos de demanda y crecimiento', 'A23 y A44'),
 ('Plan financiero', '74, 96, 98 y 106', 'Riesgo, inflación y dólar', 'A41'),
 ('Teoría y método', '', '¿Por qué esa herramienta y no otra?', 'A65, A66 y A67'),
 ('Teoría y método', '', '¿Y con otro método o supuesto?', 'A60 y A61'),
 ('Teoría y método', '', 'Fórmulas para la pizarra', 'A57, A58 y A59'),
 ('Teoría y método', '', 'Recorrido de una meta, del FODA al flujo', 'A63'),
 ('Teoría y método', '', 'Estimador de ahorro', 'A64 y A3'),
]
