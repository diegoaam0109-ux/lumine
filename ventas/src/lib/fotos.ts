/* Imágenes conceptuales de Lumine (hechas con IA y revisadas por el equipo).
   Son visualizaciones: la configuración real de cada instalación se define en el diagnóstico. */
import portada from '@/assets/fotos/portada-rayos-x.webp'
import kit from '@/assets/fotos/kit-completo.webp'
import motor from '@/assets/fotos/motor.webp'
import baterias from '@/assets/fotos/baterias.webp'
import control from '@/assets/fotos/control.webp'
import particulares from '@/assets/fotos/particulares.webp'
import flotas from '@/assets/fotos/flotas.webp'
import bencinera from '@/assets/fotos/bencinera.webp'
import taller from '@/assets/fotos/taller.webp'
import seguridad from '@/assets/fotos/seguridad.webp'
import agenda from '@/assets/fotos/agenda.webp'
// versiones para el modo claro (fondo blanco o de día), hechas con ChatGPT desde las mismas referencias
import portadaClaro from '@/assets/fotos/claro/portada-rayos-x.webp'
import kitClaro from '@/assets/fotos/claro/kit-completo.webp'
import motorClaro from '@/assets/fotos/claro/motor.webp'
import bateriasClaro from '@/assets/fotos/claro/baterias.webp'
import controlClaro from '@/assets/fotos/claro/control.webp'
import particularesClaro from '@/assets/fotos/claro/particulares.webp'
import bencineraClaro from '@/assets/fotos/claro/bencinera.webp'
import tallerClaro from '@/assets/fotos/claro/taller.webp'
import seguridadClaro from '@/assets/fotos/claro/seguridad.webp'
import flotasClaro from '@/assets/fotos/claro/flotas.webp'
import agendaClaro from '@/assets/fotos/claro/agenda.webp'

/** `claro`: la versión que se muestra en modo claro; sin ella, la foto oscura se ve en ambos temas. */
export type Foto = { src: string; alt: string; claro?: string }
export const FOTOS = {
  portada: { src: portada, claro: portadaClaro, alt: 'Sedán en vista de rayos X con el kit Lumine: unidad de control, banco de baterías y un motor eléctrico en cada rueda trasera' },
  kit: { src: kit, claro: kitClaro, alt: 'Componentes del kit Lumine: unidad de control, banco de baterías y dos motores eléctricos de rueda' },
  motor: { src: motor, claro: motorClaro, alt: 'Los dos motores eléctricos de rueda del kit' },
  baterias: { src: baterias, claro: bateriasClaro, alt: 'Banco plano de baterías de litio-titanato' },
  control: { src: control, claro: controlClaro, alt: 'Unidad de control en aluminio con disipador' },
  particulares: { src: particulares, claro: particularesClaro, alt: 'Colectivo con letrero en el techo circula por una avenida de Santiago, con la cordillera al fondo' },
  flotas: { src: flotas, claro: flotasClaro, alt: 'Cinco autos de una flota estacionados en fila' },
  bencinera: { src: bencinera, claro: bencineraClaro, alt: 'Sedán negro pasa frente a una estación de combustible sin detenerse' },
  taller: { src: taller, claro: tallerClaro, alt: 'Rueda trasera con su motor eléctrico, en un elevador de taller' },
  agenda: { src: agenda, claro: agendaClaro, alt: 'Auto de conductor de aplicación estacionado, con el teléfono en el parabrisas' },
  seguridad: { src: seguridad, claro: seguridadClaro, alt: 'Técnico con careta y guantes aislantes revisa el cableado de alta tensión' },
} satisfies Record<string, Foto>
