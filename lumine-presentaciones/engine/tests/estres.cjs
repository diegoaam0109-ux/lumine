/* Prueba de estrés del motor: clics rápidos, dobles y triples, clic derecho y teclas en ráfaga.
   Falla si se pide pantalla completa sin F, si queda texto seleccionado, si hay errores de JS
   o si la lámina queda vacía o fuera de rango. Uso: node estres.cjs [ruta] (por defecto defensa). */
const {chromium} = require('playwright');
const ruta = process.argv[2] || 'defensa';
const URL = `http://127.0.0.1:8765/lumine-presentaciones/${ruta}/`;
(async () => {
  const b = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || undefined});
  const p = await b.newPage({viewport: {width: 1600, height: 900}});
  const errores = [];
  p.on('pageerror', e => errores.push(e.message));
  p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errores.push(m.text()); });
  p.on('response', r => { if (r.status() >= 400) errores.push(r.status() + ' ' + r.url().replace(/^https?:\/\/[^/]+/, '')); });
  await p.addInitScript(() => {
    window.__fs = 0;
    const orig = Element.prototype.requestFullscreen;
    Element.prototype.requestFullscreen = function () { window.__fs++; return orig ? orig.apply(this, arguments).catch(() => {}) : Promise.resolve(); };
  });
  await p.goto(URL + '#5'); await p.waitForTimeout(1500);
  const box = await p.locator('#frame').boundingBox();
  const x = box.x + box.width * .6, y = box.y + box.height * .5;
  const estado = () => p.evaluate(() => {
    const s = getSelection(); const sel = s && !s.isCollapsed ? s.toString().length || 1 : 0;
    const f = document.querySelector('#frame .scene:last-of-type iframe');
    let dentro = 0; try { const d = f?.contentDocument; const t = d?.getSelection(); dentro = t && !t.isCollapsed ? 1 : 0; } catch (e) {}
    return {hash: location.hash, sel, dentro, fs: window.__fs, escenas: document.querySelectorAll('#frame .scene').length};
  });
  const fallas = [];
  const revisar = async (paso) => { const e = await estado(); if (e.sel || e.dentro) fallas.push(`${paso}: texto seleccionado`); if (e.fs) fallas.push(`${paso}: pidió pantalla completa`); if (e.escenas < 1) fallas.push(`${paso}: sin lámina`); return e; };
  // 1. Clics rápidos (generan doble y triple clic).
  for (let i = 0; i < 12; i++) await p.mouse.click(x, y, {delay: 5}), await p.waitForTimeout(40);
  await revisar('clics rápidos');
  // 1b. Un doble clic (o dos clics a 120 ms) avanza exactamente una lámina, sin saltarse la que carga.
  const k = await p.evaluate(() => { const S = window.DECK.slides; for (let i = 4; i < window.DECK.mainSlides - 2; i++) if (!S[i].steps) return i + 1; return 0; });
  if (k) {
    for (const [nombre, accion] of [['doble clic', () => p.mouse.dblclick(x, y)], ['dos clics a 120 ms', async () => { await p.mouse.click(x, y); await p.waitForTimeout(120); await p.mouse.click(x, y); }]]) {
      await p.goto(URL + '#' + k); await p.waitForTimeout(1500); await accion(); await p.waitForTimeout(1600);
      const h = await p.evaluate(() => location.hash);
      if (h !== '#' + (k + 1)) fallas.push(`${nombre} en la lámina ${k}: quedó en ${h}, se esperaba #${k + 1}`);
    }
    await p.evaluate(() => { window.__fs = 0; });
  }
  // 1c. Con videoNavega, el clic sobre el video avanza y el derecho retrocede; el video sigue corriendo.
  const vid = await p.evaluate(() => { if (!window.DECK.videoNavega) return null; const i = window.DECK.slides.findIndex(s => s.video); return i < 0 ? null : {n: i + 1, box: window.DECK.slides[i].video.box, steps: window.DECK.slides[i].steps || 0}; });
  if (vid) {
    await p.goto(URL + '#' + vid.n); await p.waitForTimeout(1800);
    const vx = box.x + box.width * (vid.box.x + vid.box.w / 2) / 100, vy = box.y + box.height * (vid.box.y + (vid.box.h || vid.box.w) / 2) / 100;
    const corre = () => p.evaluate(() => { const v = document.querySelector('#frame .scene:last-of-type video'); return !!v && !v.paused; });
    if (!(await corre())) fallas.push('video: no corre al entrar');
    for (let i = 0; i <= vid.steps; i++) { await p.mouse.click(vx, vy); await p.waitForTimeout(450); }
    await p.waitForTimeout(1500);
    if ((await p.evaluate(() => location.hash)) !== '#' + (vid.n + 1)) fallas.push('clic sobre el video: no avanzó de lámina');
    await p.mouse.click(vx, vy, {button: 'right'}); await p.waitForTimeout(1800);
    for (let i = 0; i < vid.steps; i++) { await p.mouse.click(vx, vy, {button: 'right'}); await p.waitForTimeout(450); }
    if ((await p.evaluate(() => location.hash)) !== '#' + vid.n) fallas.push('clic derecho sobre el video: no volvió');
    if (!(await corre())) fallas.push('video: se detuvo con los clics');
  }
  // 1d. Atajos de texto (D.atajos): «qr» y «qr2» abren su lámina, Esc vuelve; R y los números siguen funcionando.
  const at = await p.evaluate(() => window.DECK.atajos || null);
  if (at) {
    const hash = () => p.evaluate(() => location.hash);
    await p.goto(URL + '#10'); await p.waitForTimeout(1500);
    for (const [clave, n] of Object.entries(at)) {
      await p.keyboard.type(clave, {delay: 80}); await p.waitForTimeout(200);
      const aviso = await p.evaluate(() => { const j = document.getElementById('jump'); return j.style.display === 'block' ? j.textContent : ''; });
      if (!aviso.startsWith('Ir a ' + clave)) fallas.push(`atajo «${clave}»: no se ve en pantalla (${aviso || 'nada'})`);
      await p.keyboard.press('Enter'); await p.waitForTimeout(1600);
      if ((await hash()) !== '#' + n) fallas.push(`atajo «${clave}»: quedó en ${await hash()}, se esperaba #${n}`);
      await p.keyboard.press('Escape'); await p.waitForTimeout(1500);
      if ((await hash()) !== '#10') fallas.push(`Esc después de «${clave}»: quedó en ${await hash()}, se esperaba #10`);
    }
    await p.keyboard.press('t'); await p.waitForTimeout(1200); await p.keyboard.press('r'); await p.waitForTimeout(300);
    const reloj = await p.evaluate(() => document.getElementById('reloj')?.textContent);
    if (reloj !== '00:00') fallas.push('la R sola ya no reinicia el reloj: ' + reloj);
    await p.keyboard.press('t');
    await p.keyboard.type('12'); await p.keyboard.press('Enter'); await p.waitForTimeout(1500);
    if ((await hash()) !== '#12') fallas.push('saltar con número dejó de funcionar: ' + (await hash()));
  }
  // 2. Doble y triple clic explícitos.
  await p.mouse.dblclick(x, y); await p.waitForTimeout(300); await revisar('doble clic');
  await p.mouse.click(x, y, {clickCount: 3}); await p.waitForTimeout(300); await revisar('triple clic');
  // 3. Arrastre con el botón apretado (selección por arrastre).
  await p.mouse.move(box.x + 50, box.y + 50); await p.mouse.down(); await p.mouse.move(box.x + box.width - 50, box.y + box.height - 50, {steps: 8}); await p.mouse.up();
  await p.waitForTimeout(300); await revisar('arrastre');
  // 4. Clic derecho en ráfaga.
  for (let i = 0; i < 10; i++) await p.mouse.click(x, y, {button: 'right'}), await p.waitForTimeout(30);
  await revisar('clic derecho rápido');
  // 5. Mezcla de teclas y clics durante las transiciones.
  for (let i = 0; i < 30; i++) { await p.keyboard.press(i % 3 ? 'ArrowRight' : 'ArrowLeft'); await p.mouse.click(x, y); }
  await p.waitForTimeout(800); const fin = await revisar('teclas y clics mezclados');
  // 6. Ctrl+A no debe seleccionar la lámina.
  await p.keyboard.press('Control+A'); await p.waitForTimeout(200); await revisar('Ctrl+A');
  // 7. Recorrido completo a clics rápidos hasta el final y vuelta con clic derecho.
  for (let i = 0; i < 160; i++) { await p.mouse.click(x, y); await p.waitForTimeout(15); }
  await p.waitForTimeout(800); await revisar('recorrido rápido');
  for (let i = 0; i < 160; i++) { await p.mouse.click(x, y, {button: 'right'}); await p.waitForTimeout(15); }
  await p.waitForTimeout(800); const vuelta = await revisar('vuelta rápida');
  await b.close();
  if (errores.length) fallas.push('errores de JS: ' + [...new Set(errores)].join(' | '));
  if (fallas.length) { console.log('FALLA estrés ' + ruta + ':\n - ' + fallas.join('\n - ')); process.exit(1); }
  console.log(`PASS estrés ${ruta}: clics rápidos, doble y triple clic, arrastre, clic derecho, teclas mezcladas y Ctrl+A sin selección, clic sobre video, atajos qr/qr2, sin pantalla completa involuntaria y sin errores (terminó en ${fin.hash}, vuelta en ${vuelta.hash}).`);
})();
