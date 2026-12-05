/* Las animaciones en bucle (puntos que parpadean, barrido del visor, marquesina) se pausan mientras no están en
   pantalla y siguen al volver. Fuera de pantalla no se ven, pero el navegador igual las calcula en cada cuadro:
   en un teléfono eso es trabajo que le quita fluidez al scroll. */
const SELECTOR = '.parpadeo, .barrido, .pulso-cable, [class*="marquesina"]'

export function pausarFueraDePantalla() {
  if (!('IntersectionObserver' in window)) return
  const io = new IntersectionObserver(es => {
    for (const e of es) (e.target as HTMLElement).classList.toggle('anim-fuera', !e.isIntersecting)
  }, { rootMargin: '100px 0px' })
  const vistos = new WeakSet<Element>()
  const revisar = (raiz: ParentNode) => raiz.querySelectorAll(SELECTOR).forEach(el => { if (!vistos.has(el)) { vistos.add(el); io.observe(el) } })
  revisar(document)
  let pendiente = false
  new MutationObserver(() => {
    if (pendiente) return
    pendiente = true
    requestAnimationFrame(() => { pendiente = false; revisar(document) })
  }).observe(document.body, { childList: true, subtree: true })
}
