/* Film de marca de 30 s (16:9 para pitch y presentaciones; 9:16 para TikTok y Reels).
   Versión con imágenes fijas y motion graphics mientras llegan las tomas de Higgsfield (H1–H4):
   cada escena marcada «H·» se reemplaza por su toma cuando exista, sin tocar el resto.
   Sin audio: se exporta mudo como los otros videos de la Fase 3. */
import type { CSSProperties, ReactNode } from 'react'
import { AbsoluteFill, Easing, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig } from 'remotion'
import { F } from './fuentes'
import { Emblema, Palabra } from './logo'
import { C, Escena, Esquinas, Etiqueta, Nota, Rejilla, Titular, Velo, avance, entrada, s } from './marca'

export const DURACION_FILM = s(30)

const img = (n: string) => staticFile('img/film/' + n)
const useVertical = () => { const { width, height } = useVideoConfig(); return height > width }

/** Foto a pantalla completa con acercamiento lento; `pos` elige el encuadre (en vertical se recorta mucho). */
function Toma({ src, dur, de = 1.03, a = 1.12, pos = '50% 50%', posV, filtro, style }: {
  src: string; dur: number; de?: number; a?: number; pos?: string; posV?: string; filtro?: string; style?: CSSProperties
}) {
  const f = useCurrentFrame()
  const v = useVertical()
  const p = interpolate(f, [0, dur], [0, 1], { extrapolateRight: 'clamp' })
  return (
    <AbsoluteFill style={{ transform: `scale(${de + (a - de) * p})`, ...style }}>
      <Img src={img(src)} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: v && posV ? posV : pos, filter: filtro }} />
    </AbsoluteFill>
  )
}

/** Bloque de texto anclado abajo a la izquierda (o arriba), con márgenes según el formato. */
function Texto({ children, arriba = false }: { children: ReactNode; arriba?: boolean }) {
  const v = useVertical()
  const m = v ? 72 : 120
  return <div style={{ position: 'absolute', left: m, right: m, ...(arriba ? { top: v ? 200 : 110 } : { bottom: v ? 260 : 120 }), display: 'flex', flexDirection: 'column', gap: v ? 30 : 34 }}>{children}</div>
}

const tam = (v: boolean) => (v ? 92 : 116)

/* 1 · Noche en Santiago: el auto que trabaja todo el día (H4 lo reemplaza). */
function Noche({ dur }: { dur: number }) {
  const f = useCurrentFrame(); const v = useVertical()
  return (
    <Escena fundido={false}>
      <Toma src="colectivo-noche.webp" dur={dur} de={1.02} a={1.14} pos="50% 55%" posV="42% 50%" />
      <Velo fondo="linear-gradient(180deg, rgba(2,3,4,.35) 0%, transparent 35%, rgba(2,3,4,.25) 55%, rgba(2,3,4,.92) 100%)" />
      <Texto>
        <div style={entrada(f, 18)}><Etiqueta n="01">Santiago · uso intensivo</Etiqueta></div>
        <div style={entrada(f, 30, 18, 36)}><Titular size={tam(v)} fuerte="Tu auto trabaja" acento="todo el día." /></div>
      </Texto>
    </Escena>
  )
}

/* 2 · Transformación: el auto en gris y una línea celeste lo revela en rayos X (H1 lo reemplaza). */
function Revelado({ dur }: { dur: number }) {
  const f = useCurrentFrame(); const v = useVertical()
  const r = avance(f, 22, 70, Easing.inOut(Easing.cubic))
  const corte = `inset(0 ${(1 - r) * 100}% 0 0)`
  const linea = r > 0 && r < 1 ? 1 : 0
  return (
    <Escena>
      <Toma src="rayos-x.webp" dur={dur} de={1.0} a={1.08} pos="62% 50%" posV="64% 50%" filtro="grayscale(1) brightness(1.35) contrast(.9)" />
      <AbsoluteFill style={{ clipPath: corte }}>
        <Toma src="rayos-x.webp" dur={dur} de={1.0} a={1.08} pos="62% 50%" posV="64% 50%" />
      </AbsoluteFill>
      <div style={{ position: 'absolute', top: 0, bottom: 0, left: `${r * 100}%`, width: 3, background: '#9be3ff', opacity: linea,
        boxShadow: '0 0 30px 8px rgba(34,184,240,.65), 0 0 120px 40px rgba(34,184,240,.2)' }} />
      <Velo fondo={v ? 'linear-gradient(180deg, rgba(2,3,4,.9) 0%, transparent 30%, transparent 70%, rgba(2,3,4,.8) 100%)' : 'linear-gradient(90deg, rgba(2,3,4,.88) 0%, rgba(2,3,4,.4) 38%, transparent 60%)'} />
      <Texto arriba>
        <div style={entrada(f, 96)}><Etiqueta n="02">Kit de hibridación</Etiqueta></div>
        <div style={entrada(f, 106, 18, 36)}><Titular size={tam(v)} fuerte="No cambies de auto." acento="Hazlo híbrido." /></div>
      </Texto>
    </Escena>
  )
}

/* 3 · El kit pieza por pieza (H2, el ensamblaje, lo reemplaza). Rótulos neutros mientras siga abierta la inconsistencia con el informe. */
const PIEZAS = [
  { src: 'motor.webp', l: 'Asistencia eléctrica trasera' },
  { src: 'baterias.webp', l: 'Banco de baterías' },
  { src: 'control.webp', l: 'Unidad de control' },
]
function Kit({ dur }: { dur: number }) {
  const f = useCurrentFrame(); const v = useVertical()
  const lado = v ? 520 : 470
  return (
    <Escena>
      <Rejilla foco={[0.5, 0.6]} fuerza={1.2} />
      <div style={{ position: 'absolute', left: v ? 72 : 120, top: v ? 170 : 96, ...entrada(f, 6) }}>
        <Etiqueta n="03">El kit</Etiqueta>
        <div style={{ height: 26 }} />
        <Titular size={v ? 84 : 96} fuerte="La tecnología" acento="se suma." una={!v} />
      </div>
      <div style={{ position: 'absolute', left: 0, right: 0, bottom: v ? 150 : 110, display: 'flex', flexDirection: v ? 'column' : 'row', alignItems: 'center', justifyContent: 'center', gap: v ? 34 : 56 }}>
        {PIEZAS.map((p, i) => {
          const e = avance(f, 20 + i * 12, 22)
          const z = interpolate(f, [0, dur], [1.02, 1.1])
          return (
            <div key={p.src} style={{ display: 'flex', flexDirection: v ? 'row' : 'column', alignItems: v ? 'center' : 'flex-start', gap: v ? 34 : 22, opacity: e, transform: `translateY(${(1 - e) * 50}px)` }}>
              <div style={{ position: 'relative', width: v ? lado * 0.78 : lado, height: v ? lado * 0.78 : lado, overflow: 'hidden', border: `1px solid ${C.line2}`, background: C.bg }}>
                <Img src={img(p.src)} style={{ width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z})` }} />
                <Esquinas />
              </div>
              <div style={{ fontFamily: F.mono, fontSize: v ? 30 : 26, letterSpacing: '0.12em', textTransform: 'uppercase', color: C.fg, maxWidth: v ? 360 : lado }}>
                <span style={{ color: C.accent, fontWeight: 700, marginRight: 16 }}>0{i + 1}</span>{p.l}
              </div>
            </div>
          )
        })}
      </div>
    </Escena>
  )
}

/* 4 · De día: para quién (tres tomas rápidas). */
const GENTE = [
  { src: 'colectivo-dia.webp', l: 'Colectiveros', pos: '45% 55%', posV: '40% 50%' },
  { src: 'conductor-dia.webp', l: 'Conductores de aplicación', pos: '55% 55%', posV: '60% 50%' },
  { src: 'flota-dia.webp', l: 'Flotas', pos: '50% 62%', posV: '50% 60%' },
]
function Dia({ dur }: { dur: number }) {
  const f = useCurrentFrame(); const v = useVertical()
  const tramo = Math.floor(dur / GENTE.length)
  return (
    <Escena>
      {GENTE.map((g, i) => (
        <Sequence key={g.src} from={i * tramo} durationInFrames={dur - i * tramo} layout="none">
          <Corte i={i}><Toma src={g.src} dur={tramo + 20} de={1.06} a={1.0} pos={g.pos} posV={g.posV} /></Corte>
        </Sequence>
      ))}
      <Velo fondo={v ? "linear-gradient(180deg, rgba(2,3,4,.9) 0%, rgba(2,3,4,.55) 22%, transparent 40%, transparent 65%, rgba(2,3,4,.85) 100%)" : "linear-gradient(180deg, rgba(2,3,4,.88) 0%, rgba(2,3,4,.5) 26%, transparent 46%, transparent 66%, rgba(2,3,4,.8) 100%)"} />
      <Texto arriba>
        <div style={entrada(f, 8)}><Etiqueta n="04">Para quién</Etiqueta></div>
        <div style={entrada(f, 16, 18, 30)}><Titular size={v ? 80 : 96} fuerte="Para quien" acento="más maneja." una={!v} /></div>
      </Texto>
      <div style={{ position: 'absolute', left: v ? 72 : 120, bottom: v ? 260 : 120, display: 'flex', gap: 16, alignItems: 'center' }}>
        {GENTE.map((g, i) => {
          const activo = f >= i * tramo && (i === GENTE.length - 1 || f < (i + 1) * tramo)
          return activo ? (
            <div key={g.l} style={{ ...entrada(f - i * tramo, 4, 12, 14), display: 'flex', alignItems: 'center', gap: 16, padding: '16px 24px', background: 'rgba(2,3,4,.72)', fontFamily: F.mono, fontSize: v ? 34 : 30, letterSpacing: '0.12em', textTransform: 'uppercase', color: C.fg }}>
              <i style={{ width: 12, height: 12, background: C.accent }} />{g.l}
            </div>
          ) : null
        })}
      </div>
    </Escena>
  )
}
function Corte({ i, children }: { i: number; children: ReactNode }) {
  const f = useCurrentFrame()
  const o = i === 0 ? 1 : avance(f, 0, 8, Easing.inOut(Easing.cubic))
  return <AbsoluteFill style={{ opacity: o }}>{children}</AbsoluteFill>
}

/* 5 · Instalación: taller y seguridad (H3, el viaje de la energía, puede ir antes). */
function Taller({ dur }: { dur: number }) {
  const f = useCurrentFrame(); const v = useVertical()
  const mitad = Math.floor(dur / 2)
  return (
    <Escena>
      <Toma src="taller.webp" dur={dur} de={1.04} a={1.12} pos="50% 50%" posV="45% 50%" />
      <Sequence from={mitad} layout="none"><Corte i={1}><Toma src="seguridad.webp" dur={dur - mitad} de={1.08} a={1.0} pos="50% 40%" posV="40% 45%" /></Corte></Sequence>
      <Velo fondo="linear-gradient(180deg, rgba(2,3,4,.2) 0%, transparent 40%, rgba(2,3,4,.9) 100%)" />
      <Texto>
        <div style={entrada(f, 10)}><Etiqueta n="05">Instalación</Etiqueta></div>
        <div style={entrada(f, 18, 18, 30)}><Titular size={v ? 84 : 104} fuerte="Técnicos" acento="certificados." una={!v} /></div>
      </Texto>
    </Escena>
  )
}

/* 6 · Cierre con la marca. */
function Cierre() {
  const f = useCurrentFrame(); const v = useVertical()
  const w = v ? 1000 : 980
  return (
    <Escena>
      <Rejilla foco={[0.5, 0.45]} fuerza={1.4} />
      <AbsoluteFill style={{ alignItems: 'center', justifyContent: 'center', flexDirection: 'column', gap: v ? 56 : 48 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: v ? 34 : 44, color: C.fg, ...entrada(f, 6, 20, 20) }}>
          <Emblema style={{ width: v ? 120 : 132, height: v ? 120 : 132 }} />
          <Palabra style={{ width: w * 0.62, height: 'auto' }} />
        </div>
        <div style={{ ...entrada(f, 22, 18, 20), textAlign: 'center' }}>
          <Titular size={v ? 64 : 72} fuerte="No cambies de auto." acento="Hazlo híbrido." una={!v} style={{ textAlign: 'center' }} />
        </div>
      </AbsoluteFill>
      <div style={{ position: 'absolute', left: 0, right: 0, bottom: v ? 150 : 72, textAlign: 'center', ...entrada(f, 36) }}>
        <Nota>Lumine Motors · proyecto en desarrollo · imágenes ilustrativas</Nota>
      </div>
    </Escena>
  )
}

/* Guion de tiempos (segundos). Las escenas se superponen 0,5 s para el fundido. */
const PLAN: [number, number, (p: { dur: number }) => ReactNode][] = [
  [0, 5, Noche],
  [4.5, 6.5, Revelado],
  [10.5, 6, Kit],
  [16, 6.5, Dia],
  [22, 4.5, Taller],
  [26, 4, () => <Cierre />],
]

export function Film() {
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      {PLAN.map(([desde, dura, E], i) => (
        <Sequence key={i} from={s(desde)} durationInFrames={s(dura)}>
          <E dur={s(dura)} />
        </Sequence>
      ))}
    </AbsoluteFill>
  )
}
