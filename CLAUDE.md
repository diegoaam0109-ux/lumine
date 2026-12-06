# Lumine Motors · contexto para Claude

Lee esto antes de trabajar. Resume lo que el equipo le fue enseñando a Claude en las sesiones anteriores:
la app de capacitación y la página comercial (chat "A") y la presentación de Control de Gestión.

## Quiénes y qué

- **Lumine Motors Chile SpA**: kit de hibridación aditiva para autos a combustión de **tracción delantera**. Suma **dos motores
  eléctricos, uno en cada rueda trasera**, un banco de baterías de **litio-titanato** y una unidad de control (así lo dice el
  informe final; el equipo lo confirmó el 05-12-2026: «Son 2 motores»); el motor original, la transmisión
  y la alimentación quedan intactos. El freno, el ABS y el control de estabilidad originales siempre mandan sobre el kit.
- La empresa es **preoperativa**: sin taller, personal, clientes ni flujo de caja. No hay estados financieros (el Plan
  Financiero no existe aún).
- Equipo: **Diego Alarcón** (dueño de esta cuenta y del repositorio), **Benjamín Torres** y **Lukas Verdugo**. UNAB.
- Segmento: alto kilometraje, prioridad a colectiveros y conductores de aplicación; luego taxi básico y particular de
  trayecto largo. La página comercial vende a **particulares y flotas, nunca a talleres**.
- Ahorro: "hasta 20% menos bencina en ciudad" es una **estimación de ingeniería, no medida en autos chilenos**. Dilo así.
- Marco legal: Ley N° 21.793 publicada (14-01-2026) **sin reglamento**; la única referencia es el borrador del MTT de 2021.

## Cómo trabajar con el equipo

- Escribe siempre en **español** (Chile), directo y sin relleno.
- **Nunca inventes datos.** En la página comercial lo que no existe **no se muestra** (precio, % de ahorro, garantía, tiempo
  de instalación, WhatsApp, correo: todos `null` en `ventas/src/lib/datos.ts`); desde el 05-12-2026 el equipo pidió quitar
  las marcas «Por confirmar» y el relleno. En presentaciones e informes, lo pendiente se sigue marcando. Normas o cifras sin
  fuente: no van.
- **Ninguna crítica u observación se da por cierta sin contrastarla** (Diego, 29-11), venga del equipo, de un compañero o de
  Claude: primero contra la guía de Brito, su retroalimentación y las decisiones ya tomadas (abajo). Si choca, se dice y se
  propone una salida antes de cambiar nada. Ejemplo: sacar la segmentación de la lámina 4 parecía correcto, pero la guía la pide ahí.
- Tienes autorización amplia para mejorar diseño y experiencia ("te autorizo a hacer todo, mándate"), pero las decisiones
  de negocio abiertas (abajo) se preguntan.
- **Al terminar un bloque de trabajo**: actualiza los artefactos publicados **y** entrega el código base actualizado
  (zip con `git archive`). Lo pidieron explícitamente.
- Haz commit y push en la rama de la sesión. **No abras pull requests** salvo que lo pidan.
- El listón visual es alto: si algo se ve básico, de baja calidad o en "blanco nativo", lo rechazan. Crea los recursos
  visuales que hagan falta en alta resolución; verifica con capturas en PC y teléfono, modo oscuro y claro.
- **El repositorio es público.** No subas secretos, claves ni documentos internos del curso sin preguntar.

## Mapa del repositorio

| Ruta | Qué es | Cómo se trabaja |
|---|---|---|
| `src/`, `build.py`, `manifest.json`, `dist/`, `tests/` | **Lumine Habilita**: app de capacitación y habilitación del técnico instalador (JS sin dependencias). | `python3 build.py`; `npm test`; `npm run e2e`. Detalle en `README.md` y decisiones en `CAMBIOS.md`. |
| `ventas/` | **Página comercial** (Vite + React 19 + TS + Tailwind 4 + framer-motion + Radix, estructura shadcn hecha a mano). | `npm run typecheck`, `npm run build:artefacto` (un HTML en `dist-artefacto/`), `npm run e2e`. Ver `ventas/README.md`. |
| `control-de-gestion/` | **Presentación del curso** Control de Gestión (Teoría, ICMA901, Sección 500, NRC 4118): PPT, PDF, `GUION.md`, `fuentes/`. | `generador/`: `deck.js` (pptxgenjs) + `guion.js` (fuente única del guion y las notas) + `render.sh`. |
| `integrador-2/` | **Integrador II: Taller de Empresas** (ICMA 1001, Grupo 1, prof. Roberto Brito), Fase 3 cap. III. `identidad/`: kit de marca listo (logo, fondos, 20 imágenes, fuentes, `paleta.css`). | Presentación en `presentacion/`, mismo método que `control-de-gestion/generador/`. El .docx del informe no se sube. |
| `.claude/skills/ui-ux-pro-max/` | Skill de diseño de interfaces (MIT). | `python3 .claude/skills/ui-ux-pro-max/scripts/search.py "<consulta>" --design-system` |
| `.claude/skills/presentaciones/` | Skill con el método de presentaciones del equipo: lámina como apoyo y no como guion, tiempo según la rúbrica, anexo para la defensa y un plan aprobado antes de construir. | Úsala con `lumine-marca` para cualquier presentación nueva. |
| `.claude/skills/lumine-marca/` | Skill con el sistema visual de Lumine (colores, tipografías, motivos, recursos). | Úsala para cualquier pieza nueva con la marca. |
| `.claude/skills/tiktok-lumine/` | Skill con el método para videos verticales de la marca (guion, voz de Lukas, sincronización, escenas, render y control de calidad, ideas de próximos videos). | Úsala con `lumine-marca`; `videos/narracion/preparar.sh` instala las herramientas y la skill oficial `remotion-best-practices` (no se sube). |
| `entrega3/`, `entrega4/` | **Trabajo final de IA aplicada** (UNAB, Grupo 1, NRC 4153): estimador de ahorro con IA, prototipo, informe técnico del modelo matemático y revisión cruzada con varias IA. | Pasos para reproducir en `entrega3/README.md`; resultados de la Entrega 4 en `entrega4/Resultados_mejoras_modelo_E4.md`. |
| `material-ia/` | **Plan de material visual con IA**: imágenes y fotogramas en ChatGPT (blanco y negro) y cuatro tomas héroe en Higgsfield para un film de marca de 30 s, con referencias numeradas y paleta. | `python3 material-ia/construir.py` arma `plan-higgsfield.html` desde la plantilla. Lo que llegue se integra en página, láminas, pitch y TikTok. |
| `videos/` | **Videos** (Remotion): comercial de 20 s (lámina 8), Lumine Habilita de 18 s (lámina 14) y «El kit, para el curioso» vertical con narración; MP4 y portadas en `salida/`. | `bash render.sh [Tiktok]`; `npm run studio`; narración en `narracion/`. Detalle en `NOTA_PRODUCCION.md`. |
| `lumine-presentaciones/` | **Sitio de presentaciones** (GitHub Pages): motor propio `engine/` (orador, lupa, láser, anexos con P, sin red), Fase 3, Fase 4, IA aplicada y `defensa/` (defensa final publicada; contenido en `defensa/generador/armar.py`, conceptos descartados en `defensa/conceptos/`). | Pruebas en `engine/tests/` con un servidor en el puerto 8765. Ver `lumine-presentaciones/README.md`. |
| `fase-3/` | **Presentación de la Fase 3** de Integrador II: Taller de Empresas (ICMA 1001, Grupo 1, profesor Roberto Brito): Capítulo III, Plan de Marketing, Operaciones y RR.HH. | Generador propio copiado del de Control de Gestión: `generador/deck.js` + `guion.js` + `render.sh` (también en Git Bash para Windows). El informe .docx no se sube. |


## Artefactos publicados (cuenta de Diego)

| Qué | Link | Se publica desde |
|---|---|---|
| **Página comercial (link oficial)** | https://diegoaam0109-ux.github.io/lumine/ventas/ | GitHub Pages: se publica sola al entrar a `main` (`.github/workflows/pages.yml`, `npm run build -- --base=./`). **Todo cambio de la página tiene que llegar a `main`**; el QR de la presentación apunta aquí. |
| Página comercial (copia en Claude) | https://claude.ai/artifact/XGpgpuDtxJvtiAjbRDwJ2o | `ventas/dist-artefacto/index.html` |
| Lumine Habilita (demo) | https://claude.ai/artifact/JpdUMVYztFtjQYkcAehELb | `dist/lumine-habilita-demo.html` |
| Lumine Habilita (real) | https://claude.ai/artifact/KrYbLr84sVrfJoRT2wvhP9 | `dist/lumine-habilita.html` (capacidades `db` con `DB_RULES`, `user` con `profile`, `downloads`) |
| Guion de la presentación | https://claude.ai/code/artifact/e0db2f29-05e7-42d1-b4a7-9cfcb5d1741b | documento editable |
| Guion y teleprompter del video vertical (para Lukas) | https://claude.ai/artifact/S3GGUnRgjajA8U7Ya2yLLJ | `videos/narracion/guion-lukas.html` |
| Plan de Higgsfield (prompts y referencias) | https://claude.ai/artifact/Nq6uqk9UnivYbTB97AaCAF | `material-ia/plan-higgsfield.html` |

Para republicar en el mismo link hay que publicar el mismo archivo desde una sesión con permiso de edición sobre el
artefacto. Si cambian las `DB_RULES` de Habilita, hay que volver a publicar la versión real.

## Decisiones ya tomadas

**Lumine Habilita** (detalle en `CAMBIOS.md`):
- 39 competencias, 35 tareas, 17 reglas, 8 indicadores, 4 tipos de usuario; 4 niveles (aprendiz a formador).
- D18: el nivel 3 firma su propio trabajo; el nivel 4 firma revisiones cruzadas; lo legal es solo del Responsable Técnico (D17).
- D13: rotación de duos voluntaria, cada 4 meses como mínimo, por solicitud escrita al Responsable Técnico.
- Dos técnicos de nivel 1 nunca forman duo (salvo el arranque, bajo el Responsable Técnico).
- Revalidación del core de seguridad cada 24 meses; período autónomo del nivel 3: 90 días; 392 h si se cursa todo.

**Página comercial**:
- Oscuro por defecto, con interruptor claro/oscuro visible; estilo cinematográfico (referencias Lamborghini, Ferrari, AWE y Apple)
  combinado con la marca.
- Verificador de compatibilidad **guiado y sin IA**. Calculadora con **20% de ahorro** y precios de combustible del día
  (RM: 93, 95, 97 y diésel; revisar en preciocombustible.cl antes de publicar).
- El recorrido 3D que se arma al bajar debe dejar el texto **legible en todo momento** (en PC y teléfono).
- Rediseño con fotos (propuesta de ChatGPT integrada al código): portada con el auto en rayos X, explorador del kit pieza por pieza
  (después del recorrido 3D, que se mantiene), fotos en Para quién, Ahorro, Proceso y Confianza, y ayuda comercial sin IA.
  Las fotos son conceptuales y la página lo dice (una sola nota, en el pie).
- **Terminación fina para teléfono** (05-12-2026, antes de la presentación final): contraste AA en ambos temas (`--dim`
  #7a8286 oscuro / #676b70 claro), nada bajo 12 px, toques de 44 px (botones, interruptor, deslizadores, acordeón, pie),
  espacio bajo la barra fija, lectura del ahorro fija arriba de la calculadora, barra de avance bajo el menú. Auditoría con
  axe-core: 0 fallas en claro y oscuro. El paso activo del recorrido 3D se marca con color y una barra, **nunca con
  opacidad** (el texto siempre legible). Portada con escaneo (el auto entra en gris y una línea celeste lo revela en rayos X),
  auto 3D con paleta propia en modo claro (ilustración técnica) y cambio de tema en círculo desde el interruptor; todo se
  apaga con movimiento reducido. **El cambio de tema no puede sentirse lento** (Diego, 05-12): círculo de 0,45 s, sin fundidos
  de color en `body` y la clase `.cambiando-tema` apaga toda transición mientras cambia (`aplicarTema` en `comunes.tsx`). Se quitaron códigos de catálogo inventados («LM—001»).
- **Fluidez en teléfono** (Diego, 05-12: «que sea fluida la experiencia es una de las máximas», sin quitar nada): animaciones en
  bucle solo con `transform`/`opacity` (nunca `top`, `left`, SMIL ni trazos animados) y en pausa fuera de pantalla
  (`src/lib/pausar-fuera.ts`, clase `.anim-fuera`); sin `mix-blend-mode` en capas grandes (el grano va sin fusión); desenfoque de
  fondo solo donde no hay nada moviéndose debajo (en teléfono, la portada y el visor van sin él); lectores de scroll limitados a un
  cálculo por cuadro y solo cerca de su sección; el pulso de la pieza elegida en 3D se redibuja a unos 20–30 cuadros por segundo.
  Medido en un teléfono simulado con la CPU 4× más lenta: de ~715 a ~130 recálculos de diseño al recorrer la página, y en reposo la
  página pasó de 120 recálculos por segundo a casi cero. En iPhone, `whileInView` no funciona en elementos internos de un SVG:
  se observa el `<svg>` completo (ver `components/plano.tsx`).
- **Menú del teléfono** (05-12-2026, fallaba en modo claro): el panel va **fuera del `<header>`**, porque un ancestro con
  `backdrop-filter`, `filter` o `transform` encierra a sus hijos `position: fixed`; con el menú abierto el header va opaco y el
  panel (z-45) tapa la barra fija inferior. Las secciones no llevan `scroll-mt-*`: el `scroll-padding-top` de `html` ya deja
  el título bajo la barra (antes se sumaban y cada enlace llegaba 80 px más abajo).

**Aprendizaje en Habilita (07-11-2026)**:
- Lecciones cortas con ejercicios, repaso espaciado, racha y meta diaria; progreso **solo personal, sin rankings** (decisión del equipo).
- Modo claro **«papel académico»** (elegido frente a «blanco técnico»); el oscuro sigue siendo el de la marca.
- Toda pieza de contenido cita su fuente con estado; la base es `reports/Fuentes para Lumine Habilita.md`.
- La certificación sigue presencial; la práctica en línea es para aprender (dos carriles, como recomiendan TEQSA y la QAA).
- Etapa 1 hecha en «Seguridad del kit · parte 1» (`src/data-lecciones.js`, `src/view-aprende.js`); faltan los otros 12 módulos.
- **Fluidez en teléfono** (05-12-2026, mismas reglas que la página comercial): las animaciones en bucle se pausan fuera de pantalla
  (`pausarFuera` en `motion.js`, clase `.anim-fuera`); los pulsos de los puntos del 3D y del paso actual de la ruta son anillos con
  `transform`/`opacity` (antes `box-shadow`, que se repinta en cada cuadro); el paralaje lee todas las posiciones antes de escribir;
  en teléfono las tarjetas de vidrio sobre el 3D van casi opacas y sin desenfoque; el pulso de la pieza elegida se redibuja a ~30
  cuadros por segundo y la maqueta del plan personal no rota si no se ve. En reposo, las pantallas interiores pasaron de 35–60 ms/s
  de CPU y 10–14 recálculos de diseño por segundo a cero. El auto 3D que gira en «taller» se mantiene (es la animación central).

**Presentación de Control de Gestión**:
- Máximo 15 minutos: 16 diapositivas + 9 de anexo para preguntas. Los tres hablan lo mismo (~500 palabras, ~4 min c/u):
  Diego 1–5, Benjamín 6–10, Lukas 11–16. Para cambiar textos, edita `generador/guion.js` y regenera.
- Fuente de los datos: informe *Análisis Estratégico* e instrumentos 02 (Industria), 03 (PEST), 05 (Competencias) y 06
  (Cadena de valor). Cifras clave: cinco fuerzas 3,49; PEST 2,82 hoy y 2,99 a futuro (20 amenazas, 13 oportunidades,
  18 neutros); 2 ventajas sostenibles de 15; cadena de valor 3,00 / 2,71 con brecha −1,29 / −1,43 frente al líder.
  Estrategia: diferenciación enfocada.

**Presentación de la Fase 3**:
- **Versión ejecutiva (18-10-2026)**: portada + 12 láminas + cierre (14) y anexo de 11 con índice enlazado; sin aperturas.
  01 Mercado y meta · 02 Validar · 03 Oportunidad (Ansoff + posicionamiento) · 04 Esencial y Plus · 05 Demanda · 06 Canal y
  presupuesto · 07 Personas · 08 Habilita · 09 Proceso y controles · 10 Escalar (Gantt + gatillo) · 11 Números · 12 Conclusiones.
  Diego portada–03, Benjamín 04–07, Lukas 08–cierre; ~9 minutos (1.172 palabras). La versión de 35 láminas quedó en el historial
  de git (commit 121dffb).
- Imágenes: portada y cierre con `lumine-01-rayos-x` (compuestos); acercamiento al kit en la lámina 04, unidad de control
  en la 03 y una foto por etapa en la 09 (rotuladas «imagen ilustrativa»). Se componen con `generador/componer.py`. La primera etapa de la investigación se llama «Profundidad» (entrevista en profundidad).
- Tipografía de la Fase 3: **opción C, titulares en Michroma** (el «%» va en Archivo) y el resto en la familia Archivo
  (acento Expanded Light itálica, texto Archivo, etiquetas SemiCondensed, cifras Condensed). El equipo la eligió frente a la
  B (todo Archivo) y a la de la marca (serif itálica + mono); `LUMINE_TIPO=A|B` las recupera. En objetivos se quitaron, a pedido, «Cotizaciones digitales: por confirmar» y
  la marca «Estimación · pronóstico».
- Rediseño de legibilidad (17-10-2026): escala fija en `TX` de `generador/deck.js` (titulares 34/40 pt, cuerpo 20–24, etiquetas
  de gráficos 16 o más, cifras 30–48, marcas de estado 14, institucional 11–12). Si algo no cabe, se divide la lámina; nunca se
  achica la letra. La versión ejecutiva fusiona temas en una lámina sin bajar
  de esos tamaños; la Carta Gantt completa está en el anexo (A11) y la exposición usa un cronograma ejecutivo. Marcas: ESTIMACIÓN (raya),
  SUPUESTO o REFERENCIA (puntos), POR CONFIRMAR o PENDIENTE (línea), REALIZADA (verde). Inconsistencias detectadas para
  revisar con el informe: `fase-3/REDISENO_LEGIBILIDAD.md`.
- Rediseño visual premium (17-10-2026, `fase-3/REDISENO_PREMIUM.md`): solo la paleta de Lumine (sin ámbar, verde ni rojo;
  marcas de estado en gris acero), fondos `fondo-rejilla` (estrategia) y `fondo-horizonte` (procesos), resplandor `brillo.png`
  solo tras el dato protagonista, portada y cierre con el auto en rayos X (`componer.py`), posicionamiento en escala lineal. Se mantuvo la tipografía C a pedido del equipo.
- Estándar: la guía del profesor Brito para las Fases 1 y 2 (fuente al pie de cada lámina, supuestos marcados, siglas
  explicadas, conclusiones con preguntas pendientes, PDF 16:9, archivo `Grupo_01_LumineMotors_Fase3`).
- Datos solo del informe de la Fase 3 (10-10-2026): pronóstico 299 → 2.851 instalaciones propias, red de 42 talleres y 7.773
  kits al año 5, Esencial $4.290.000 y Plus $4.990.000 con IVA (referencia), dotación 13 → 56. La meta de cotizaciones del
  primer año sigue «Por confirmar».
- No se nombra a las personas entrevistadas (el repositorio es público).
- Versión de 7 minutos (18-10-2026, `fase-3/VERSION_7_MINUTOS.md`): 16 láminas + anexo de 13 para la defensa. Objetivo de
  7 min porque la presentación final de 20 min da ~7 por fase. Regla de Diego: la lámina es apoyo visual, no el guion
  (un mensaje, un protagonista, máximo tres datos de apoyo). El tiempo por lámina sigue el peso de la rúbrica del informe
  (investigación 15% y mix 15% pesan más). La ventaja competitiva ya no va en pantalla (Fases 1 y 2) pero el guion la nombra.
  La lámina 11 lleva un código QR a la demo de Habilita (`generador/qr.py`).
- Observaciones del profesor Brito (8-10-2026) que valen para toda presentación: **nada de textos pequeños ni láminas
  cargadas**, pensando en alguien miope al fondo de la sala: una idea y un visual por lámina, texto de 16 pt o más,
  etiquetas de 12 pt o más, cifras grandes; el detalle lo dice el orador o va al anexo. Decir explícitamente
  cuál es la **ventaja competitiva sostenible** (la biblioteca de calibraciones, activo intangible), sin confundirla con la
  estrategia; el FODA no va en la presentación final.

**Videos de la Fase 3** (24-10-2026, `videos/`):
- Hechos con Claude Code + Remotion a partir de un video de referencia (motion graphics programados) y de dos encargos del
  equipo. Sin audio; el equipo narra encima. Fundido de 0,5 s entre escenas; tipografías y paleta de la página comercial.
- Comercial **versión 2** (25-10-2026): la versión 1 (fotos con texto) «gusta pero no tanto»; Habilita sí convenció. La v2
  recrea la página funcionando con el recorrido de la lámina 8 (Conoce → Calcula → Verifica → Agenda): escaneo que revela
  el kit, deslizadores de la calculadora en movimiento, verificador guiado y agenda con el auto ya ingresado. Lección:
  mostrar la herramienta en uso, no fotos con texto.
- Comercial: escenario de 180 km/día, 6 días, 10 km/L y bencina 93 a $1.459 → ahorro $136.457 al mes y $1.637.488 al año,
  siempre con «Escenario ilustrativo con 20% de ahorro supuesto». Fotos de la página en su versión de mayor resolución.
- Habilita: visor recreado desde `src/engine3d.js` (`videos/src/kit3d.ts`); tres piezas con C14, C15 y C22; la marca de
  brecha es una selección ilustrativa; la validación aparece como etapa aparte.
- Rótulos neutros mientras siga abierta la inconsistencia con el informe: «Banco de baterías» (sin LFP) y «asistencia
  eléctrica trasera» (sin número de motores).

**Video vertical «El kit, para el curioso»** (29-10-2026, `videos/src/tiktok/`):
- 1080 × 1920, ~63 s, estilo TikTok: narración con voz neuronal Piper `es_MX-claude-high` (sin conexión), subtítulos palabra
  por palabra con la palabra hablada en celeste, música y efectos sintetizados (sin derechos de terceros), barra de 4 partes.
- El guion vive en `narracion/guion.json` (con `|` para la pronunciación); `narrar.py` genera la voz y los tiempos de cada
  palabra, y las escenas se sincronizan solas con la voz. Cierre: «Lumine Motors · proyecto en desarrollo».
- Trampa: la red bloquea Hugging Face; las voces Piper y Whisper se bajan del espejo de sherpa-onnx en GitHub
  (`k2-fsa/sherpa-onnx/releases`, `tts-models` y `asr-models`).
- **La voz sintética no gustó** (Piper ni Kokoro). **Lukas grabará la narración** (o la hará o «tuneará» en ElevenLabs) con el
  guion revisado de `guion.json`; instrucciones en `narracion/INSTRUCCIONES_NARRACION.md` y en la página con teleprompter.
  Cuando llegue su audio: `alinear.py` (Parakeet, tiempos por palabra) → `musica.py` → `bash render.sh Tiktok`.
- **Pronunciación de la marca**: ni «Lu-mi-ne» ni «Lumin» del todo convencen; el equipo aceptó la del segundo audio que
  mandó (29-10-2026). En guiones para voz se escribe `Lumine|Lumin` hasta que se defina mejor. Pregunta antes de fijarla.
- **Video vertical terminado** (29-10-2026) con ese audio: 56,8 s, sincronizado con `alinear.py --sin-limpieza`.
- **Hacer más TikTok para la marca** es el plan (29-10-2026). El equipo manda el audio y **Claude hace toda la edición**.
  Se pueden pedir skills o herramientas siempre que sean **gratis**. Método: skill `tiktok-lumine`.

**Material visual con IA** (31-10-2026, `material-ia/`):
- El equipo tiene una prueba de **Higgsfield** con pocos créditos. En modo claro la página comercial se siente vacía: las fotos
  son todas de fondo negro y quedan como rectángulos oscuros, y «Para quién», «Preguntas» y «Agenda» no tienen imagen.
- Plan (corregido por el equipo): **las imágenes se hacen en ChatGPT** (gratis, con referencia: C1–C7 en blanco y N1 portada
  negra para el pitch, más los fotogramas F1–F3) y **los créditos de Higgsfield van a cuatro tomas héroe** que solo un modelo
  de video hace: H1 transformación (auto negro → rayos X, primer y último fotograma), H2 ensamblaje (las piezas vuelan y
  encajan), H3 viaje de la energía (cámara FPV de la rueda a la batería) y H4 Santiago de noche frenando y acelerando.
  Con ellas Claude edita un **film de marca de 30 s** (16:9 para pitch y presentaciones, vertical para TikTok) y la portada
  animada de la página. V1–V8 quedan como tomas de apoyo si sobran créditos. Todo en 16:9, máxima resolución, sin texto.
- **C1–C7 recibidas e integradas** (01-11-2026): originales en `material-ia/recibido/`; en la página, `FOTOS.*.claro` y
  `<Imagen>` muestran la versión clara solo en modo claro (CSS `.foto-clara`/`.foto-oscura`). Las secciones con foto clara ya no
  usan `escena-oscura`; la foto de flotas no tiene versión clara y sigue oscura. Motor, baterías y control se recortaron de C3.
- Pendientes de material: F1–F3, N1 y las tomas H1–H4 en Higgsfield. Revisar si la prueba permite uso comercial.
- **Imágenes del Drive** (carpeta de marca del 28-11, bajadas el 05-12-2026 con el conector de Google Drive, que sí funciona: guarda
  la imagen como archivo): 6 pares noche/día + 1 suelta, en WebP en `material-ia/recibido/drive/` (D01 rayos X de perfil, D02 rueda
  con motor, D03 kit en piezas, D04 colectivo, D05 flota, D06 conductor de aplicación, D07 instalación). En la página: D05 en
  Flotas (ya tiene versión clara), D06 en Agenda y D04 en Particulares. Desde el 05-12 («Son 2 motores») también D01
  (portada), D02 y D07 (taller oscuro y claro) y D03 (kit, y de ahí se recortan motor, baterías y control); la página, el plano
  y el auto 3D muestran un motor en cada rueda trasera. No usar las fotos de personas reales del Drive.
- **Film de marca de 30 s, versión con fotos** (05-12-2026, `videos/src/Film.tsx`, `Film` 16:9 y `FilmVertical` 9:16, mudo):
  noche en Santiago → escaneo a rayos X → kit → para quién (de día) → técnicos → cierre. Cada escena indica qué toma de
  Higgsfield (H1–H4) la reemplaza cuando llegue; detalle en `videos/NOTA_PRODUCCION.md`. Usa las imágenes de dos motores.
  Los videos anteriores (comercial, Habilita y «El kit, para el curioso») siguen con un motor central y LFP: rehacerlos si se usan.
**Defensa final de Integrador II (28-11-2026)**:
- Concepto **Ruta 213** (elegido frente a «Plano vivo»): el colectivo de referencia avanza por una ruta de 213 km; sistema
  tipográfico de la Fase 4 (Michroma + acento en itálica); blanco para evidencia y análisis, negro para resultado y decisión.
- 20 minutos: abre Diego, sigue Lukas y pasa a Torres; Torres Fases 1–2 e inicio de Fase 3; Diego núcleo de Fase 3; Lukas
  cierre de Fase 3 y Fase 4; concluyen Lukas, Torres y Diego; cierre «Lumine Motors · Tu mismo auto, ahora híbrido».
- Fuente única: el informe final (no se sube). El kit lleva **dos motores en las ruedas traseras** y batería de
  **litio-titanato de 2,14 kWh** (prevalece sobre la identidad anterior). Los cinco expertos van con foto, nombre y cargo,
  también en el repositorio (`defensa/expertos/`): autorizaron su identificación y las fotos son públicas (Diego, 28-11).
  Gómez Sotta (30-11) va con dos logos, UNAB y Santo Tomás, como única excepción: tiene ambos cargos vigentes (docente UNAB desde
  2022, coordinador nacional de innovación y emprendimiento en Santo Tomás desde 2025); el informe lo nombra como académico UNAB.
  En las fichas, la UNAB va con su emblema solo (`unab-emblema.png`), sin el texto que se cortaba en el círculo.
- Pulido visual (28-11): portada del concepto «Banco de pruebas» (auto en rayos X y curva de consumo que se dibuja), fondo con
  rejilla como la Fase 4 y una cifra o un gráfico que llena cada lámina. Imágenes del socio en `defensa/img/` (seis de trece).
- Fuentes al pie (Diego, 28-11): solo la cita, como en las tablas del informe (autores, instituciones, «elaboración propia»,
  «libro de cálculo del proyecto»), más la marca de supuesto o simulación si corresponde. **Nunca «informe final» como fuente** ni
  explicaciones de método en el pie. El FODA cierra con los tres temas del cruce (Tabla 2.6), no con «fijar el precio».
- Guía del profesor (Orientaciones académicas Fases 1, 2 y 3): fuentes con su formato, «Fuente: INE (2025). Título.»,
  «Fuente: Elaboración propia con base en…», «Fuente: Encuesta del equipo, n = 196, 2026», «Fuente: Entrevistas a expertos, 2026»;
  siglas explicadas la primera vez; beneficios y no características en la propuesta de valor; competidores con 3 a 5 atributos y una
  frase de diferenciación; el contexto cierra con una frase que interpreta los datos.
- La plataforma comercial y Lumine Habilita van en la defensa (aunque la guía no las pida, funcionaron en la Fase 3) como
  **resultado** de la estrategia comercial (lámina 25, la dice Diego) y de la estrategia de personas (lámina 29, la dice Lukas),
  con los videos de la Fase 3 (`fase3/video/pagina.mp4`, `habilita.mp4`) sobre la lámina y un QR a cada demo publicada.
- Sensibilidad en barras (cuánto mueve el VAN cada variable); la tabla de colores quedó en el anexo A16. Sin nombres de los
  expositores en la conclusión. Cierre centrado con el logo, «ahora híbrido.» con resplandor y los autos del segmento.
- Guion oral en `defensa/generador/guion.py` (fuente única de las notas), con la skill `guion-defensa-grupal` como referencia:
  apertura con gancho (dato del colectivo) antes del saludo, relevos sin «te paso la palabra», cifras habladas como magnitud
  (la exacta va en pantalla), marcas «/», [PAUSA 1.5s], [Clic: …] y subrayado para el énfasis (sin negritas), versión recortable y
  preguntas difíciles. El tiempo de cada lámina se calcula desde las palabras (130 por minuto, más 1 s por clic y 1,5 s por pausa).
  Orden de oradores (Diego, 29-11): Diego portada y lámina 2, Lukas la 3, Torres de la 4 a la 17, Diego de la 18 a la 28, Lukas
  de la 29 a la 41, conclusión de los tres y cierre: 20:02 calculado (Diego 7:00, Torres 6:38, Lukas 6:24); en el ensayo con Brito duró unos 17 minutos, así que el equipo decidió no recortar (01-12). Pasada con `revisar-tics-ia`.
  Apertura (Diego, 29-11; ajustada el 05-12): gancho de pregunta y respuesta, «¿Qué puede hacer quien depende de su auto cuando la
  bencina sube 370 pesos por litro de un día para otro? Hoy, solo pagar», y saludo «Buenos días, estimada comisión»; el 213 no va en la apertura.
  Arranque amplio (Brito, práctica del 05-12: «arrancamos de golpe con el uso laboral» y parecía decidido antes de la investigación):
  la portada y la lámina 3 hablan de quien usa su auto a diario («Quien usa su auto a diario paga cada alza sin alternativa»:
  20 meses de ingreso por el eléctrico más barato y parque de 9,4 a 11,9 años); el uso laboral (162.780) aparece recién en la
  lámina 4 como respuesta a «¿quién maneja tanto?», igual que en el informe («por kilometraje, el segmento de entrada es el uso
  laboral») y donde la guía (slide 4) pide el segmento. Torres pasa a 6:53 y Lukas a 6:26 (total 20:19).
  Gasto en bencina como rango (Diego, 29-11): la apertura no da un total mensual; la lámina 4
  («Cuanto más se maneja, más pesa cada alza») muestra el gasto según km diarios (Tabla A8.1) con la parte que sumó el alza, y el
  ahorro de la lámina 6 va como rango (120 a 213 km). La tabla completa está en el anexo A42.
  El guion (`guion.html` y su PDF) es para ensayar, no para lucir (Diego, 29-11): una columna en blanco y negro, letra grande, un
  bloque por lámina con quién habla, «▶ CLIC» y «(pausa)» a la vista, sin subrayados ni colores; al final, qué saltar si piden
  acortar, las preguntas difíciles y qué anexo abrir para cada pregunta tipo.
- Anexos de apoyo (29-11): 25 nuevos (A17 a A41) para el «Cuestionario de preguntas tipo» de Integrador II, en
  `defensa/generador/anexos_extra.py`, solo con tablas del informe; índice por área (Estrategia e investigación, Plan comercial,
  Operación y personas, Números) y `PREGUNTAS_TIPO` dice qué anexo responde cada pregunta.
- Figuras del informe (29-11, zip del equipo en Full HD): organigrama, operación año a año, kit en vista superior, mapa
  estratégico, puesta en marcha, flujo operacional (dividido en dos mitades), Ansoff, posicionamiento y Canvas, en
  `defensa/img/anexos/`, como anexos A43 a A51 a pantalla completa. El organigrama también va en la lámina 28 de recursos
  humanos, porque la guía del profesor lo pide en esa lámina.
- Control contra la guía (29-11): la lámina 13 dice las tres conclusiones de las Fases 1 y 2 («ya concluimos») antes de las
  preguntas abiertas; la Carta Gantt (30) muestra el presupuesto de operación y personas y cierra con el puente a la Fase 4; el
  guion de la meta nombra el segmento; la sensibilidad cruza las dos variables al hablar (con el kit 5% más caro, ninguna
  conversión salva el VAN); la conclusión sigue el modelo de Brito del 19-11 (entorno, factor crítico, financiamiento mixto,
  riesgo del kit y su mitigación).
- Lámina 4 (29-11): según la guía (slide 4, «Cliente/usuario»), lleva el segmento prioritario y los roles separados: usa el
  conductor, decide y paga el dueño aunque no maneje (11,4% de los conductores de aplicación arrienda; Fielbaum y Tirachini, 2021).
  Sin datos de la encuesta antes de presentarla: el «114 de 196» pasó a la lámina 19 como el hallazgo de la regresión (el uso
  laboral deja de ser significativo al controlar por kilometraje; razón de probabilidades 2,59; anexo A26).
- Revisión técnica (29-11, cotejada con el informe): cada VAN va con la TIR de su mismo flujo, **nunca mezclados**: proyecto (puro)
  $140,2 M y 16,13%; socio con financiamiento mixto $144,6 M y 18,41%.
  Orden de los números según Brito (19-11), **primero el puro y después el inversionista**: 31 inversión, 32 capital de trabajo,
  33 ingresos y costos, 34 flujo puro, 35 Ku, 36 resultado del puro (TIR 16,13%, VAN $140,2 M, equilibrio), 37 financiamiento como
  los comparables, 38 flujo del inversionista con su resultado (Ke 8,22%, TIR 18,41%, VAN $144,6 M); luego escenarios y sensibilidad. La mitigación del kit se nombra completa: precio fijo, forward y la regla de $3,31 M.
  «El VAN puro sería −$14,4 M»; «según nuestra estimación» antes de las 24 de 39 competencias; en la operación diaria el límite
  lo ponen las horas de los dúos y la llegada de los kits (no solo los kits); las ventas las limita la captación.
- Retroalimentación de Brito en la presentación de las Fases 1 y 2 (transcripción entregada por Diego el 30-11), aplicada solo al guion
  de Torres sin recortar a los demás: PESTEL (7) contado como «¿el entorno respalda la propuesta?» con tres hechos que la habilitan
  (vía de los proyectos experimentales, D.S. 67 de 2020, en vez de la Ley 21.793, que dejó de ser relevante; tecnología a escala;
  el conductor conserva su auto) y la amenaza «sin norma se puede probar, pero no vender»; Porter (8) con su frase («atractivo medio,
  lo determinan…»); competidores (9) reconociendo que el gas conserva el auto y cuesta menos; FODA (10) más corto, pero se queda porque
  la guía de la presentación final lo pide; modelo (12) contado como historia, con la estrategia (diferenciación enfocada) y las dos
  ventajas del informe. Versión final (Diego, 30-11): el Canvas (12) se cuenta como un sistema, sin recorrer bloque por bloque ni
  adelantar cuotas, plataforma o técnicos: «el modelo es un círculo… la pieza que une los nueve bloques es la biblioteca… es nuestra
  ventaja sostenible y la base de la diferenciación enfocada». Lámina 11 sin el techo de adopción (dato de la encuesta antes de
  presentarla; queda en A27) y la meta explicada por lo que el taller puede atender; lámina 9 sin «fijémonos». Siempre se cuida el
  relato: cada lámina retoma la anterior. No se recorta a los otros oradores para cuadrar el tiempo de uno.
- Lámina 2 (01-12, audio de Brito): el contexto va más allá del alza: «nos golpea doble» (el transporte depende del petróleo y
  aporta un cuarto de las emisiones; 24,7% en pantalla, Ministerio del Medio Ambiente, 2022) y «más allá del precio, crece la presión
  por contaminar menos», para no leer el proyecto solo desde quien sufre el alza. Sin la restricción vehicular (el kit no tiene
  asegurada la exención). Control de clics (01-12): cada [Clic] del guion coincide con lo que aparece; en la 25 estaban corridos uno.
- Navegación (29-11, pedido del equipo para ensayar de pie): clic izquierdo avanza y clic derecho retrocede (paso o lámina), en el
  motor común, así que vale también para la Fase 3, la Fase 4 e IA aplicada.
- Clics rápidos (29-11, falla vista en un ensayo: el doble clic ponía pantalla completa y pintaba la lámina de azul): el doble clic
  ya no hace nada, un segundo clic a menos de 300 ms no navega y nada se selecciona; `engine/tests/estres.cjs` lo prueba en las cuatro.
  Reloj de la exposición: T lo muestra u oculta y R lo reinicia a 00:00 (la vista del orador tiene su propio botón).
  Láminas de QR a pantalla completa (Diego, 30-11), después de los anexos y fuera del índice: «qr» abre Lumine Habilita y «qr2» la
  plataforma comercial (atajos de texto del motor, `D.atajos`; se escriben como los números, se ven en pantalla y se confirman con Enter); también aparecen con P y Esc vuelve a la lámina de origen. Los QR
  se verificaron con un lector (llevan a /lumine/habilita/ y /lumine/ventas/).
  En la defensa (`videoNavega`), el clic sobre los videos de las láminas 25 y 29 también avanza, en vez de pausarlos.
- Pulido (01-12, la frase de cierre de la lámina 2 quedó montada sobre el 2035): `engine/tests/solapes.cjs` revisa las 97 láminas con
  todos los pasos visibles y falla si dos textos se tapan; se corre antes de cada publicación. En la misma pasada: grilla de la
  encuesta (18) de 14 × 14 (las 5 descartadas solo en la leyenda, sin un cuadro suelto), etiquetas de una línea en 6, 24 y 27, rótulo
  del eje con aire en 23 y la cifra del año 0 separada de su rótulo en 34 y 38 (misma escala en ambos flujos).
- Auditoría externa (Codex, 06-12), verificada en el código antes de corregir: con carga lenta (>1,5 s) la pantalla quedaba vacía;
  al volver de un anexo se perdían los pasos mostrados; al recargar, la ventana del orador quedaba desconectada; un video fallido
  quedaba negro. Los cuatro se corrigieron en el motor (vale para las cuatro presentaciones) y `engine/tests/robustez.cjs` los
  prueba (con el motor anterior falla en los cuatro). Recomendación para el ensayo final: desde el paquete sin conexión, con el
  Wi-Fi apagado, el PDF abierto de respaldo y el notebook, proyector y clicker reales.
- Anexos como ayuda de memoria (Diego, 06-12, con el Word de preparación de la defensa, que no se sube): **los anexos no dan la
  respuesta redactada**; muestran completo lo que hay que recordar (cifras, fórmulas con los números, códigos, autores, supuestos y
  alternativas). Se sumaron A52 a A67: PESTEL, factores críticos, FODA con códigos y su cruce, Bass, fórmulas (tasas, flujo,
  mercado), variantes de tasas y del flujo, ruta crítica, recorridos de coherencia, estimador y métodos con sus alternativas. Los
  cálculos que no están en el informe van con «*» y se rehicieron con los flujos del informe (Hamada clásico, Ku de 10%, WACC,
  desecho económico, desfase). A34 muestra la tasa del calendario: i = (1 + Ku)^(1/12) − 1 = 0,65% mensual. Índice en 4 columnas
  de hasta 18 filas; anexos ordenados por número.
- Ansoff (lámina 23, 30-11): «relacionada» y «Red Lumine, año 3» en dos líneas dentro de su casilla; la flecha termina antes del rótulo.
- Portada (Diego, 29-11): título LUMINE MOTORS y «Tu mismo auto, ahora híbrido.» de subtítulo, sin la frase descriptiva. Se le
  advirtió que la guía (slide 1) pide una frase de 15 a 20 palabras con el tipo de solución y el problema; el equipo prefirió la
  portada limpia y la idea se dice en la apertura oral.
  Pulido (29-11): auto 10% más chico y más abajo, sin tocar el texto; barra superior solo con el logo y «Ruta 213 · 0 km»;
  «Defensa final · Taller Integrador II · Grupo 1» en la línea sobre el título e ICMA 1001 en el pie; leyenda en tipo oración;
  «Imagen ilustrativa» chica y discreta abajo a la derecha (se mantiene: es una decisión del equipo rotular las imágenes).
  Pie de la portada con «Diciembre de 2026» en mayúscula (Diego, 05-12, aunque la RAE pide minúscula; se le advirtió).
- Fotos de las láminas (Diego, 30-11; solo presentación, no anexos): marco con esquinas de 12 px, borde frío y sombra leve, color
  enfriado (menos saturación y veladura celeste) y «Imagen ilustrativa» como pie fuera de la foto (`foto()` y `.foto-l .marco`).
  Sin animaciones nuevas en láminas de datos: el protagonista es la cifra. Se descartó la etiqueta «Registro en terreno» (la foto es
  ilustrativa) y el pin «~250 km/día» (no está en el informe).
- Portada: las curvas de consumo se mueven sin parar mientras la portada está en pantalla y sin la nota «trazo ilustrativo»
  (pedido del equipo). Desde el 30-11 (pedido del equipo, que cambia la regla de «única animación en bucle»): la onda del auto
  original tiene picos de aceleración, el espacio entre las dos ondas va sombreado en celeste (el ahorro, sin cifras ni escala),
  resplandor celeste sutil tras el auto, un barrido de escaneo que ilumina el chasis una vez al entrar y pulsos de energía en
  bucle por los cables del kit (naranjo de la batería a la rueda, celeste de vuelta). En el PDF y con movimiento reducido no hay
  pulsos ni barrido. Se descartaron, por no estar en el informe o duplicar la lámina 6, las métricas tipo HUD
  («−35%», «48 h», «100% reversible») y la etiqueta «Modo híbrido activo».

## Pendientes y preguntas abiertas

- Datos comerciales reales (precio, % de ahorro, garantía, tiempo de instalación, contacto): en proceso; no inventarlos.
- ¿Agregar un tutor con IA dentro de los módulos de Habilita? Sin respuesta.
- ¿Exigir 12 meses en nivel 2 antes de validar el nivel 3 (DGUV)? No implementar sin confirmación.
- Licencia SEC del instalador: según el D.S. 92 sería clase C hasta 50 kW o B sobre eso; falta confirmarlo con la SEC.
- Guion: decidir si la frase "Dos observaciones críticas…" (diapositiva 14) se deja, se reformula o se quita.
- Tutor o corrector con IA en Habilita: el equipo preguntó si conviene (costo y aporte); sin decisión.
- Hallazgo del informe de fuentes (según un extracto del borrador; el PDF completo no se pudo leer): el borrador del MTT (2021)
  solo permitiría transformar vehículos **sin ABS, ESP ni airbag**,
  lo que dejaría fuera al auto típico del segmento; la Ley 21.793 habla de transformación «a sistema eléctrico» y ningún marco
  contempla la hibridación aditiva. Revisarlo con el equipo antes de afirmar nada sobre homologación.
- Motores y batería: resuelto el 05-12-2026 a favor del informe (dos motores en las ruedas traseras, litio-titanato) en la
  página, el plano, el 3D y el film, y en Lumine Habilita (3D del laboratorio, del taller y del recorrido: un motor por rueda
  trasera en `src/engine3d.js`; plano de las lecciones y textos de C14, la tarea 2.2 y el módulo N2-2). Siguen con la versión
  anterior la presentación de la Fase 3, sus videos y el TikTok.

## Trampas técnicas conocidas

- El visor de artefactos inyecta CSS sin capa en `body` (fondo claro y fuente del sistema). Los estilos base de la página
  van **fuera de `@layer`** y con `!important` (ver `ventas/src/index.css`); si no, la página sale en "blanco nativo".
- La red de las sesiones en la nube bloquea `ui.shadcn.com`, `preciocombustible.cl`, `latercera.com` y la descarga de Google
  Fonts. GitHub y npm sí funcionan (las tipografías se sacan de `@fontsource` en npm).
- Para convertir el PPT a PDF hay que instalar `libreoffice-impress` y las fuentes de `control-de-gestion/fuentes/`.
  `render.sh` exporta con configuración regional es-CL para que los decimales salgan con coma.
- Playwright usa el Chromium de `/opt/pw-browsers`; no ejecutes `playwright install`.
- El PPTX de la Fase 3 incrusta sus tipografías (EOT en `ppt/fonts/`, función `incrustarFuentes` de `deck.js`);
  sin eso, PowerPoint sin las fuentes instaladas muestra Calibri y «no se parece al estilo». LibreOffice 24.2 no lee fuentes
  incrustadas en PPTX, así que el render de prueba necesita las fuentes instaladas.
- En Windows, las fuentes instaladas para el usuario no llegan a LibreOffice hasta cerrar sesión: si `pdffonts` muestra
  Arial o DejaVu en vez de Archivo, Figtree, IBM Plex Mono e Instrument Serif, el PDF salió con fuentes de reemplazo.
