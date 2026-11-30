"""Guion oral de la defensa, con la skill «guion-defensa-grupal» como referencia (no como regla fija).

Una entrada por lámina, con el titular exacto de la lámina como clave. armar.py reemplaza las notas con esto y calcula el
tiempo de cada lámina desde las palabras: 130 por minuto, más 1 s por clic y 1,5 s por pausa.

Marcas:  /  pausa breve · [PAUSA 1.5s] dejar procesar un dato fuerte · [Clic: …] lo que aparece en ese momento ·
<u>…</u> énfasis tonal (verbos de acción y cifras clave; el equipo no usa negritas de énfasis) · [indicación escénica].
Las cifras exactas están en pantalla; al hablar se dicen como magnitud («casi siete de cada diez»). Toda cifra sale del
informe final; las aproximaciones van con «unos», «casi», «más de» o «cerca de».
"""

G = {
# ------------------------------------------------------------------ apertura (Diego y Lukas)
'Portada: Tu mismo auto, ahora híbrido': [
 '[Posición central, manos a la altura del abdomen, silencio de 2 segundos mirando a la comisión] ¿Qué puede hacer quien trabaja con su auto cuando la bencina sube <u>370 pesos</u> por litro de un día para otro? [PAUSA 1.5s] Hoy, solo pagar. [PAUSA 1.5s] Buenos días, estimada comisión. Somos Diego Alarcón, Benjamín Torres y Lukas Verdugo, de Lumine Motors.',
 'Venimos a demostrar que hay otra respuesta: que ese mismo auto puede <u>gastar menos sin cambiarlo</u>, / y que el taller que lo haría <u>crea valor</u>. Lo recorremos en tres pasos: el problema, la evidencia y los números.'],
'La bencina subió $370 por litro en un solo día': [
 'Esa alza ocurrió el 26 de marzo: / la mayor de los combustibles desde que existen registros.',
 '[Clic: dependencia del petróleo] Y nos golpea de lleno, porque el transporte depende casi por completo del petróleo. [Clic: meta 2035] La respuesta del Estado <u>mira al auto nuevo</u>: la meta es que, desde 2035, solo se vendan autos cero emisiones. [PAUSA 1.5s] ¿Y qué pasa con el que ya circula?'],

# ------------------------------------------------------------------ Lukas: lámina 3
'Quien trabaja con su auto paga cada alza sin alternativa': [
 'Ese auto lo usa, sobre todo, quien trabaja con él: taxis, colectivos y autos de aplicación, <u>más de 160 mil</u> en la Región Metropolitana.',
 '[Clic: costo por jornada] Con 200 kilómetros al día, el alza significó unos $7.400 más por jornada. [Clic: eléctrico más barato] Y cambiar de auto no es opción: el eléctrico más barato equivale a unos <u>20 meses</u> de ingreso. / Y cuánto le pesa el alza depende de cuánto maneje.'],

# ------------------------------------------------------------------ Torres: láminas 4 a 17 (Fases 1 y 2 e inicio de la Fase 3)
'Cuanto más se maneja, más pesa cada alza': [
 'Con 120 kilómetros al día, la bencina ronda los <u>480 mil pesos</u> al mes; con 213, nuestro colectivo de referencia, <u>supera los 850 mil</u>. Lo rayado es lo que sumó el alza.',
 '[Clic: roles] Pero usa el conductor y decide el dueño, aunque no maneje: más de uno de cada diez conductores de aplicación arrienda su auto.',
 '[Clic: prioridad] Por eso priorizamos al <u>dueño</u>: paga la bencina y se queda con el ahorro.'],
'Las salidas actuales excluyen al auto con años o exigen cambiarlo': [
 '¿Qué puede hacer hoy? El eléctrico con subsidio exige entregar su auto; el gas solo admite autos con hasta siete años; lo informal no se certifica. / Y la mayoría paga cada alza.',
 '[Clic: la brecha] En un país que transfiere 3,4 usados por cada auto nuevo, <u>el auto con años queda sin salida formal</u>.'],
'Dos motores eléctricos atrás y el motor original, intacto': [
 'Esa es la brecha que tomamos. Lumine sería un taller que <u>hibrida el auto que el cliente ya tiene</u>: dos motores en las ruedas traseras, una batería que se carga al frenar y una unidad de control por modelo.',
 '[Clic: ahorro] Con Plus, gastaría <u>entre unos 86 mil y 153 mil pesos menos</u> al mes, según cuánto maneje; es una simulación que falta medir. [Clic: sin enchufe] Sin enchufe y sin tocar el motor ni los frenos.'],
'Entorno favorable moderado: +1,85, con la norma pendiente': [
 'Para saber si el entorno respalda la propuesta, partimos por el macroentorno. El PESTEL da <u>+1,85</u> en una escala de −5 a +5: favorable moderado.',
 '[Clic: oportunidades] Tres hechos la habilitan: la vía de los proyectos experimentales permite probar en la calle una tecnología que la norma aún no contempla; la tecnología ya se fabrica a escala; y el conductor chileno conserva su auto, justo lo que el kit necesita. [Clic: amenazas] En contra, falta la norma: se puede probar, pero no vender, y <u>el obstáculo es el plazo, no la legalidad</u>. / Y el dólar y el litio encarecen el kit.'],
'Industria de atractivo medio: los sustitutos son la fuerza principal': [
 'Nuestra industria son las alternativas para gastar menos combustible. El análisis de la industria con las cinco fuerzas nos permite concluir que su atractivo es medio, y las fuerzas que lo determinan son dos. La más intensa son los nuevos entrantes: la misma vía experimental queda abierta a otros, así que llegar primero solo sirve si en ese tiempo acumulamos calibraciones.',
 '[Clic: sustitutos] Y la que más pesa son <u>los sustitutos</u>: el conductor tiene opciones sin riesgo regulatorio, / o simplemente no hacer nada.'],
'Nadie más conserva el auto con más de siete años': [
 'El gas es la alternativa más barata, pero solo hasta siete años, y el híbrido y el eléctrico nuevos exigen cambiar de auto. A Lumine le falta la certificación, que llega con la norma.',
 '[Clic: se destaca la fila] Fijémonos en la fila que decide: <u>el auto con más de siete años no tiene hoy ninguna alternativa formal</u>. Ahí nos diferenciamos: el mismo auto, sin enchufe ni límite de antigüedad.'],
'Las amenazas son la norma y el costo del kit': [
 'El FODA lo resume: las amenazas que más pesan son <u>la norma y el costo del kit</u>.',
 '[Clic: tres temas] De sus cruces salen tres temas: habilitación formal, acceso comercial, y conocimiento y escala.'],
'Entrada: 73.908 autos laborales y meta de 2.850 en cinco años': [
 '¿Cuánto mercado hay? Más de cuatro millones de autos a combustión en el país, [Clic: disponible] casi 1,7 millones en la Región Metropolitana.',
 '[Clic: segmento de entrada] Entramos por unos 74 mil autos de trabajo con alto kilometraje. [Clic: techo] Con la intención que medimos, el techo sería de unos 22 mil. [Clic: meta] Y la meta son <u>2.850 instalaciones</u> en cinco años: / poco más de una de cada ocho de ese techo.'],
'La biblioteca de calibraciones une los nueve bloques del modelo': [
 'Con eso armamos el modelo de negocio: la propuesta va al dueño de un auto de alto kilometraje, que nos llega por la plataforma y el taller y paga una vez, en cuotas con terceros. Para entregarla calibramos, instalamos y formamos técnicos, con proveedores, el 3CV y las aseguradoras como socios.',
 'Nuestra estrategia es la <u>diferenciación enfocada</u>, y la sostienen dos ventajas que no se copian: la <u>biblioteca de calibraciones</u>, porque cada modelo frena y acelera distinto, y calibrarlo se paga una vez y sirve para todos los autos de ese modelo; y el método Lumine, donde el diagnóstico, el informe a tres meses, la formación y la red se refuerzan entre sí. / Otras ventajas, como llegar primero o la reputación del ahorro medido, duran hasta que llegue otro.'],
'Cinco preguntas abiertas antes de invertir': [
 'Hasta aquí concluimos tres cosas: el problema existe, nadie atiende al auto con años y la biblioteca sostiene el modelo. Pero estas cinco preguntas <u>solo podía responderlas el mercado</u>. [PAUSA 1.5s] Sin esas respuestas, no había plan comercial.'],
'Investigamos en cuatro etapas, de escuchar a medir': [
 'Para responderlas investigamos en cuatro etapas. Cuatro entrevistas exploratorias nos dieron el lenguaje del cliente.',
 '[Clic: expertos] Cinco expertos fijaron las condiciones técnicas y legales. [Clic: encuesta] Una encuesta midió intención, precio y forma de pago, con 196 respuestas válidas. [Clic: profundidad] Y cuatro entrevistas en profundidad nos ayudaron a interpretarla.'],
'Cinco expertos, cinco miradas: Estado, academia, industria y técnica': [
 'Alfonso Cádiz Soto, desde el Estado, validó la vía del proyecto experimental. Julio Villalobos, desde el transporte, el seguimiento del ahorro. Gonzalo Pacheco, que ya hibrida camiones, la prueba antes de vender. Claudio Villavicencio, la seguridad y la garantía de la batería. Y Esteban Gómez Sotta, que sin comprensión no hay adopción. [PAUSA 1.5s] Cinco miradas distintas, / y una sola condición en común.'],

'Los cinco coincidieron: probar en autos reales antes de vender': [
 'Esa condición es <u>probar en autos reales antes de vender</u>, con la medición de un tercero.',
 '[Clic: tres coincidencias] También, en que la autorización es por taller y modelo, que la barrera es la confianza y que la batería necesita garantía. [Clic: cuestionamiento] Y nos cuestionaron: los motores en rueda suelen ser de baja potencia; lo responden la garantía y el proyecto experimental.'],
'De lo que escuchamos salieron seis hipótesis medibles': [
 'Con eso formulamos seis hipótesis, <u>antes de ver los datos</u>, cada una medible con una pregunta de la encuesta. [PAUSA 1.5s] Faltaba saber si los datos las sostenían.'],

# ------------------------------------------------------------------ Diego: láminas 18 a 28 (núcleo de la Fase 3)
'196 conductores encuestados, con cuotas por tipo de uso': [
 'Para saberlo, aplicamos una encuesta en línea, por cuotas de uso laboral y particular: de 201 respuestas, quedaron 196 válidas.',
 '[Clic: limitación] En estricto rigor, la muestra no es probabilística: una aleatoria habría exigido 385 casos, y no existe un listado de conductores. Por eso <u>leemos los resultados como indicativos</u>.'],
'El uso laboral quiere más: 69,4% frente a 41,2%': [
 '<u>El uso laboral quiere más</u>: casi siete de cada diez lo instalarían, frente a cuatro de cada diez particulares.',
 '[Clic: H1 a H3] Y lo explica el <u>kilometraje</u>: con 4.000 kilómetros o más al mes, las chances suben unas dos veces y media. La edad y el género no la explican, y el ahorro fue el motivo mejor valorado. [Clic: H4 a H6] Dos no se cumplieron: el precio pesa igual que el temor al daño, y convence más la garantía escrita.'],
'Pagarían si pueden financiarlo y si ven el ahorro medido': [
 'Al cruzar expertos y encuesta, la conclusión es una: <u>pagarían si pueden financiarlo y si ven el ahorro medido</u>. Coinciden en probar antes de vender, [Clic: garantía] en la garantía [Clic: financiamiento] y en el financiamiento: entre un cuarto y la mitad aceptaría el precio de Plus.',
 'Difieren en algo: los expertos ponían la confianza como barrera principal, / y la encuesta mostró que el precio pesa igual.'],
'La evidencia cambió cinco decisiones del plan': [
 'Eso cambió el plan. / Mantuvimos la prioridad del uso laboral.',
 '[Clic: cinco cambios] Cambiamos cinco decisiones; la principal, <u>vender después de medir</u>. [Clic: descartes] Y descartamos segmentar por edad o género.'],
'Meta del primer año: 270 autos y la promesa cumplida en 80%': [
 'Con eso fijamos las metas para el dueño de un auto de alto kilometraje en la Región Metropolitana: el primer año, <u>270 instalaciones</u>, con una conversión que sube de 15% a 30%.',
 '[Clic: metas] Que Plus llegue al 60% de las ventas, y que ocho de cada diez clientes cumplan el ahorro informado / y nos califiquen con 4 o 5 en confianza.'],
'Entrada con producto nuevo, crecimiento por profundidad': [
 'Entramos con un producto nuevo, porque en Chile no existe hibridación aditiva para autos livianos. Después crecemos con <u>más autos sobre cada modelo ya calibrado</u>, y desde el tercer año, con la red.',
 '[Clic: mapa] En el mapa quedamos solos: autos sin límite de antigüedad, con una inversión de entre un cuarto y un tercio de un híbrido nuevo.'],
'Cada variable del mix responde a una duda que medimos': [
 'Cada variable del mix responde a lo que medimos. Producto: Esencial o Plus, con tres años de garantía para la batería. Precio por valor: <u>con Plus, el colectivo recupera la inversión en menos de tres años</u>.',
 '[Clic: plaza y promoción] Plaza: el taller propio y, desde el tercer año, la red. Promoción educativa, con casos medidos. [Clic: personas, procesos y evidencia] Personas formadas por nosotros, un procedimiento por modelo y el informe a los tres meses como evidencia.'],
'La puerta del canal directo ya está construida': [
 'Esa mezcla ya tiene su herramienta. La plataforma comercial es <u>la puerta de entrada del canal directo</u>: el conductor conoce la propuesta, calcula su ahorro, [Clic: verifica] verifica si su auto es compatible [Clic: agenda] y agenda un diagnóstico. [Clic: aviso] Ojo: el estimador entrega una referencia, no un ahorro garantizado. / Pueden probarla con el código.'],
'La captación limita las ventas, no el tamaño del mercado': [
 '¿Cuánto venderíamos? <u>270 instalaciones el primer año y 785 el quinto</u>, estimadas de abajo hacia arriba. El mercado no es el límite: atenderíamos cerca de la mitad de la demanda alcanzable.',
 '[Clic: ingresos y cotización] Los ingresos suben de unos 1.100 a casi 3.400 millones, con cotizaciones a unos $10.000 cada una. [Clic: presupuesto] Y el marketing cuesta apenas 2,3% de los ingresos.'],
'Un auto por jornada de dúo, con cuatro controles': [
 'Así se cumple la promesa: un dúo instala el kit en una jornada, con cuatro controles que detienen el avance, y el Responsable Técnico firma el certificado.',
 '[Clic: capacidad] Cada dúo instala 15 autos al mes. [Clic: límite diario] En la operación diaria, <u>el límite lo ponen las horas de los dúos y la llegada de los kits</u>.'],
'Estructura simple, con técnicos formados en casa': [
 'Para ejecutarlo, una estructura simple: <u>un solo nivel de jefaturas</u>. El Responsable Técnico dirige el taller y firma cada auto, e Ingeniería de Calibración protege la biblioteca.',
 '[Clic: competencias] El cargo crítico es el técnico, y no existe armado: según nuestra estimación, ninguna formación en Chile entrega 24 de sus 39 competencias. Por eso <u>lo formamos en casa</u>.',
 '[Clic: dotación] De 13 personas el primer año pasamos a 25 el quinto. [PAUSA 1.5s] Formar así exige una herramienta que el mercado tampoco tiene.'],

# ------------------------------------------------------------------ Lukas: cierre de la Fase 3 y Fase 4
'La formación propia ya tiene su plataforma: Lumine Habilita': [
 'Esa herramienta ya existe: <u>Lumine Habilita</u>. Selecciona con una prueba, una jornada técnica y una entrevista; [Clic: forma] el técnico avanza solo cuando demuestra lo anterior; [Clic: valida] la seguridad la valida un evaluador externo, [Clic: escala] y la red pagaría una suscripción por técnico. / La demo está en el código.'],
'Primero probar, luego normar y recién después abrir': [
 'El orden es uno solo: <u>probar, normar y recién después abrir</u>. En 2027, el proyecto experimental prueba el kit en tres autos, sin cobrar; suponemos la norma en enero de 2028.',
 '[Clic: preapertura y apertura] Con ella parte la preapertura, y el taller abre en julio con un dúo. [Clic: red y presupuesto] Desde el tercer año, la red suma 3, 8 y 16 talleres. El primer año cuesta unos 161 millones en personas y 66 en operación. [PAUSA 1.5s] Sabemos qué vender y qué cuesta ejecutarlo; falta saber si conviene invertir.'],
'Abrir el taller exige $402,1 millones en el año 0': [
 '¿Cuánto cuesta abrir? <u>Más de 400 millones</u> en el año cero. Algo más de un quinto son equipos, con el dinamómetro que alimenta la biblioteca; casi otro quinto, la puesta en marcha; / y más de la mitad, capital de trabajo.'],
'La caja toca fondo en el décimo mes de operación': [
 '¿Por qué tanto capital de trabajo? Porque la caja <u>toca fondo en el décimo mes</u>.',
 '[Clic: déficit] El mayor déficit operativo llega a casi 181 millones. [Clic: causa] La causa es el ciclo del kit: lo pagamos al pedirlo y al embarcarlo, viaja cerca de dos meses, y el cliente paga al instalar.'],
'De cada $100 de ingreso, el kit se lleva $76,8': [
 'De cada 100 pesos de ingreso, <u>el kit se lleva casi 77</u>. Ningún otro número pesa tanto. Lo costeamos pieza por pieza, al precio publicado más bajo y sin descuentos por volumen.',
 '[Clic: margen] Después de garantía, medios de pago y comisiones, queda un margen de cerca de 0,8 millones por instalación desde el tercer año.'],
'Consume caja el primer año y la genera desde el segundo': [
 'Con eso, el flujo puro <u>consume caja solo el primer año</u> y la genera desde el segundo.',
 '[Clic: recuperaciones] El quinto suma las recuperaciones: el capital de trabajo, el valor de desecho y la garantía de arriendo.'],
'Ku de 8,13%: dos industrias, según su peso': [
 '¿Contra qué tasa lo medimos? No hay una industria igual a la nuestra, así que combinamos dos según su peso: autopartes, porque el kit es una pieza, y servicio automotriz, porque lo instalamos.',
 '[Clic: CAPM] Con el CAPM, la tasa exigida sin deuda llega a <u>8,13%</u>. [Clic: idea] Dicho simple: si vendemos una pieza y un servicio, nuestro riesgo es la mezcla de ambos.'],
'Como sus comparables: 70% socios y 30% crédito': [
 'Como lo hacen sus comparables: <u>70% socios y 30% crédito</u>.',
 '[Clic: montos] Los socios ponen casi 280 millones y el banco, unos 123. [Clic: condiciones] El crédito es a cinco años, con un costo real de 7,86%, y una empresa sin historia accedería a él con garantías estatales.'],
'Con el crédito, el socio aporta menos y gana más': [
 'Con el crédito, <u>el socio aporta menos y gana más</u>: su flujo es negativo el primer año y positivo desde el segundo.',
 '[Clic: exigencia] Lo que exige sube apenas a 8,22%, / [Clic: resultado] y como la deuda cuesta menos de lo que rinde el proyecto, su TIR sube a <u>18,41%</u>, con un VAN de casi 145 millones.'],
'Crea valor: TIR de 16,13% contra un Ku de 8,13%': [
 'El resultado del proyecto puro: <u>crea valor</u>. Su TIR es casi el doble de lo que exige. [Clic: VAN] Su VAN supera los 140 millones.',
 '[Clic: equilibrio] Y desde el segundo año opera sobre el punto de equilibrio. / Ahora, ¿cómo lo financiamos?'],
'Según la demanda, el VAN va de −$522,7 a +$470,5 millones': [
 'Pero ese resultado depende de lo que la investigación no pudo medir: <u>el costo por cotización y la conversión</u>. En el central, el socio recupera su aporte en menos de cinco años.',
 '[Clic: pesimista] En el pesimista, el VAN cae a −$522,7 millones. [Clic: optimista] En el optimista, sube a $470,5 millones.'],
'El costo del kit pesa más que la conversión del primer año': [
 '¿Qué variable pesa más? <u>El costo del kit</u>. La conversión mueve el VAN en unos 38 millones; el kit, en más de 600.',
 '[Clic: punto cero] Con un alza de 2,3% en el kit, el VAN queda en cero; y si las cruzamos, con el kit 5% más caro ninguna conversión lo salva. [Clic: dólar] Y cada 10 pesos de alza del dólar suman $25.229 al kit: / bastarían unos 30 pesos más para llegar a ese umbral.'],
'Si el kit cotiza sobre $3,31 M, no se invierte': [
 'Justamente por eso fijamos una regla: <u>si el kit cotiza sobre $3,31 millones, no se invierte</u>.',
 '[Clic: mitigación] El suministro se licita con precio fijo por doce meses, y cada embarque se cubre con un forward de dólares. [Clic: otro riesgo] Y un riesgo más, a la vista: sin las recuperaciones del quinto año, el VAN puro sería levemente negativo.'],

# ------------------------------------------------------------------ conclusión y cierre
'Invertir por etapas: probar, normar y recién vender': [
 '<b>Lukas:</b> [Clic: entorno] En síntesis: la necesidad es real y ninguna oferta la cubre. El entorno es favorable moderado; el factor crítico es el plazo de la norma.',
 '<b>Torres:</b> [Clic: mercado y plan] El cliente existe y se mide por su kilometraje. La operación cabe en un taller, y Habilita resuelve la falta de técnicos.',
 '<b>Diego:</b> [Clic: números y etapas] Con financiamiento mixto, los números cierran, con poco margen. El mayor riesgo es el kit, y lo acotan el precio fijo, el forward y una regla: si el kit cotiza sobre 3,31 millones, no se invierte. [PAUSA 1.5s] Por eso recomendamos <u>invertir por etapas</u>: probar en 2027 y abrir solo con la norma y el ahorro medido.'],
'Cierre: Lumine Motors, tu mismo auto, ahora híbrido': [
 '<b>Diego:</b> Lumine Motors.', '<b>Torres:</b> [Clic] Tu mismo auto,', '<b>Lukas:</b> [Clic] ahora híbrido. [PAUSA 1.5s] Muchas gracias.'],
}

# Quién dice cada lámina cuando cambia respecto de armar.py (orden acordado por el equipo, 28-11).
QUIEN = {'Portada: Tu mismo auto, ahora híbrido': 'Diego', 'La bencina subió $370 por litro en un solo día': 'Diego',
         'Quien trabaja con su auto paga cada alza sin alternativa': 'Lukas',
         'Los cinco coincidieron: probar en autos reales antes de vender': 'Torres', 'De lo que escuchamos salieron seis hipótesis medibles': 'Torres'}

# Qué cortar primero si la comisión reduce el tiempo (las láminas pasan al anexo; el guion de las siguientes no cambia).
RECORTE = [
 ('De lo que escuchamos salieron seis hipótesis medibles', 'las hipótesis se nombran al dar los resultados'),
 ('Consume caja el primer año y la genera desde el segundo', 'el resultado se dice en la lámina de la TIR'),
 ('Con el crédito, el socio aporta menos y gana más', 'la TIR del socio, 18,41%, se dice al cerrar la lámina del financiamiento'),
 ('La biblioteca de calibraciones une los nueve bloques del modelo', 'la ventaja sostenible se nombra en la conclusión'),
 ('Industria de atractivo medio: los sustitutos son la fuerza principal', 'los sustitutos aparecen en la lámina de competidores'),
 ('Entrada con producto nuevo, crecimiento por profundidad', 'el crecimiento por profundidad se dice en el mix'),
 ('Según la demanda, el VAN va de −$522,7 a +$470,5 millones', 'los escenarios quedan en el anexo A6'),
]

# Blindaje: preguntas difíciles probables, con una respuesta de 20 a 30 segundos y quién la toma.
PREGUNTAS = [
 ('Diego', '¿Su cliente es el uso laboral o el que maneja mucho?',
  'El que maneja mucho. El uso laboral muestra más intención, pero en la regresión logística deja de ser significativo cuando se controla por kilometraje: con 4.000 km o más al mes, la razón de probabilidades es 2,59. Entramos por el uso laboral porque ahí se concentra el alto kilometraje, y dentro de él va primero el dueño del auto, que paga la bencina.', 'A26'),
 ('Diego', 'El ahorro de 18,0% es una simulación. ¿Por qué deberíamos creerlo?',
  'Tiene razón: es una simulación de ingeniería, no una medición en autos chilenos. Por eso la venta parte después del proyecto experimental, con tres autos y la verificación de un tercero, y el ahorro se informa con un intervalo. Si el ahorro urbano queda bajo 12%, se rediseña antes de vender.', 'A2 y A3'),
 ('Diego', 'La muestra no es probabilística. ¿Cómo proyectan demanda con ella?',
  'No proyectamos demanda con la encuesta. La encuesta compara grupos y orienta decisiones; la demanda sale de la captación: costo por cotización y conversión. Lo que no pudimos medir está en los escenarios, y por eso la inversión va por etapas.', 'A5, A6 y A12'),
 ('Lukas', '¿Qué pasa si la norma no llega en enero de 2028?',
  'La fecha es un supuesto, y lo declaramos. El taller no abre sin norma: el proyecto experimental sigue bajo el D.S. 67 y lo que se posterga es la preapertura, que es donde empieza el gasto grande.', 'A2'),
 ('Lukas', 'El kit pesa 76,8% del ingreso y depende del dólar. ¿No es demasiado frágil?',
  'Es el mayor riesgo, y por eso es una regla: con 2,3% de alza en el kit, el VAN queda en cero. Licitamos con contrato a precio fijo por doce meses, cubrimos cada embarque con un forward respaldado por COBEX y no comprometemos la inversión comercial si el kit cotiza sobre $3,31 millones.', 'A1 y A16'),
 ('Torres', 'Un experto dijo que los motores en rueda son de baja potencia y quedan expuestos.',
  'Es el cuestionamiento que recibimos, y lo tomamos. El kit no reemplaza al motor: asiste en ciudad, y el freno, el ABS y el control de estabilidad originales mandan. La batería tiene tres años de garantía, y el proyecto experimental mide frenado y batería antes de vender.', 'A2'),
 ('Lukas', '¿Por qué el VAN depende tanto del quinto año?',
  'Porque el quinto año recupera el capital de trabajo, el valor de desecho y la garantía de arriendo; sin eso, el VAN puro sería levemente negativo. Lo mostramos a propósito: el plan exige operar el horizonte completo, y cada año se mide contra la meta de instalaciones.', 'A9'),
]
