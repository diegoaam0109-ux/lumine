/* Robustez del motor durante la exposición (auditoría externa del 06-12):
   1. Carga lenta: si la lámina siguiente tarda 3 s, la anterior sigue a la vista (nunca pantalla vacía).
   2. Volver de un anexo con Esc recupera los pasos que ya estaban a la vista.
   3. Recargar la presentación no desconecta la ventana del orador: sigue la lámina actual.
   4. Un video que no carga se retira y deja ver la lámina que tiene debajo (sin rectángulo negro).
   Uso: node robustez.cjs [ruta] (por defecto defensa). Necesita el servidor en el 8765. */
const {chromium} = require('playwright');
const ruta = process.argv[2] || 'defensa';
const URL = `http://127.0.0.1:8765/lumine-presentaciones/${ruta}/`;
(async () => {
  const b = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || undefined});
  const ctx = await b.newContext({viewport: {width: 1600, height: 900}});
  const p = await ctx.newPage();
  const errores = [], fallas = [];
  p.on('pageerror', e => errores.push(e.message));
  const espera = ms => p.waitForTimeout(ms);
  const D = async () => { await p.goto(URL + '#1'); await espera(800); return p.evaluate(() => ({slides: window.DECK.slides.map(s => ({steps: s.steps || 0, video: !!s.video?.src, frame: !!s.frame})), main: window.DECK.mainSlides, annex: (window.DECK.annex || []).length})); };
  const deck = await D();
  // Lámina visible: la escena sin visibility:hidden, con su iframe cargado y con texto.
  const visible = () => p.evaluate(() => {
    const vis = [...document.querySelectorAll('#frame .scene')].filter(s => getComputedStyle(s).visibility !== 'hidden');
    const s = vis[vis.length - 1]; if (!s) return {n: 0};
    const f = s.querySelector('iframe'); let listo = !f, texto = 0;
    try { const d = f?.contentDocument; listo = listo || (d && d.readyState === 'complete' && d.URL !== 'about:blank'); texto = d ? (d.body?.innerText || '').trim().length : 0; } catch (e) { listo = true; texto = 1; }
    return {n: +s.dataset.slide, listo, texto};
  });
  const pasosVistos = () => p.evaluate(() => {
    const f = document.querySelector('#frame .scene:last-of-type iframe'); const d = f?.contentDocument;
    const lam = d?.querySelector('.lam.on, .lam.vis') || d; return lam ? lam.querySelectorAll('[data-f].ver').length : -1;
  });

  // 1. Carga lenta.
  const k = deck.slides.findIndex((s, i) => i >= 4 && s.frame && !s.steps && !deck.slides[i + 1]?.video) + 1;
  if (k > 0 && deck.slides[k - 1].frame) {
    await p.goto(URL + '#' + k); await espera(1500);
    let lento = true;
    await p.route(/laminas\.html/, async r => { if (lento) await new Promise(res => setTimeout(res, 3000)); r.continue(); });
    await p.keyboard.press('ArrowRight');
    let t0 = 0;
    for (const t of [500, 1600, 2500]) {
      await espera(t - t0); t0 = t;
      const v = await visible();
      if (!v.n || !v.listo || !v.texto) fallas.push(`carga lenta, a los ${t} ms: pantalla sin lámina lista (${JSON.stringify(v)})`);
    }
    await espera(2000);
    const v = await visible(); lento = false; await p.unroute(/laminas\.html/);
    if (v.n !== k + 1 || !v.listo) fallas.push(`carga lenta: al terminar no quedó la lámina ${k + 1} (${JSON.stringify(v)})`);
  }

  // 2. Anexo y vuelta con Esc: mismos pasos a la vista.
  const j = deck.slides.findIndex((s, i) => i >= 1 && s.steps >= 2) + 1;
  if (j > 0 && deck.annex) {
    await p.goto(URL + '#' + j); await espera(1500);
    await p.keyboard.press('ArrowRight'); await espera(300); await p.keyboard.press('ArrowRight'); await espera(600);
    const antes = await pasosVistos();
    await p.keyboard.press('p'); await espera(400); await p.keyboard.press('Enter'); await espera(1500);
    const enAnexo = await p.evaluate(() => location.hash);
    await p.keyboard.press('Escape'); await espera(1800);
    const despues = await pasosVistos(), h = await p.evaluate(() => location.hash);
    if (enAnexo === '#' + j) fallas.push('anexo: no se abrió');
    if (h !== '#' + j) fallas.push(`anexo: Esc volvió a ${h}, se esperaba #${j}`);
    if (antes < 2 || despues !== antes) fallas.push(`anexo: antes había ${antes} pasos a la vista y al volver ${despues}`);
  }

  // 3. Orador tras recargar.
  await p.goto(URL + '#6'); await espera(1200);
  const [orador] = await Promise.all([p.waitForEvent('popup'), p.keyboard.press('s')]);
  await orador.waitForLoadState(); await espera(1200);
  await p.reload(); await espera(2500);
  await p.keyboard.press('Escape'); // sin efecto; asegura el foco
  for (let i = 0; i < 4; i++) { await p.keyboard.press('ArrowRight'); await espera(500); }
  await espera(1500);
  const hashP = await p.evaluate(() => location.hash);
  const cnt = await orador.evaluate(() => document.getElementById('cnt').textContent);
  if (!cnt.startsWith(hashP.slice(1) + ' /')) fallas.push(`orador tras recargar: la presentación está en ${hashP} y el guion muestra «${cnt}»`);
  // Y los botones del orador mueven la presentación.
  await orador.click('#next'); await espera(1200);
  const cnt2 = await orador.evaluate(() => document.getElementById('cnt').textContent);
  if (cnt2 === cnt) fallas.push('orador tras recargar: el botón Siguiente no movió la presentación');
  await orador.close();

  // 4. Video que no carga.
  const v = deck.slides.findIndex(s => s.video) + 1;
  if (v > 0) {
    await p.route(/\.mp4(\?|$)/, r => r.fulfill({status: 404, body: ''}));
    await p.goto(URL + '#' + v); await espera(2500);
    const r = await p.evaluate(() => { const s = document.querySelector('#frame .scene:last-of-type'); return {videos: s.querySelectorAll('video').length, iframe: !!s.querySelector('iframe')}; });
    if (r.videos) fallas.push(`video fallido en la lámina ${v}: sigue el reproductor en negro`);
    await p.unroute(/\.mp4(\?|$)/);
  }

  await b.close();
  if (errores.length) fallas.push('errores de JavaScript: ' + [...new Set(errores)].slice(0, 3).join(' | '));
  if (fallas.length) { console.log('FALLA robustez ' + ruta + ':\n- ' + fallas.join('\n- ')); process.exit(1); }
  console.log(`PASS robustez ${ruta}: carga lenta sin pantalla vacía, vuelta de anexo con sus pasos, orador reconectado tras recargar y video fallido retirado.`);
})();
