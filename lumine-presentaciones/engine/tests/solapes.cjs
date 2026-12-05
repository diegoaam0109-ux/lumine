/* Busca textos montados en las láminas de la defensa: con todos los pasos visibles (?todo), compara cada línea de
   texto con las demás y avisa si dos se tapan. Uso: node solapes.cjs [desde] [hasta]. Necesita el servidor en el 8765. */
const {chromium} = require('playwright');
const [desde = 1, hasta = 999] = process.argv.slice(2).map(Number);
(async () => {
  const b = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || undefined});
  const p = await b.newPage({viewport: {width: 1920, height: 1080}});
  const base = 'http://127.0.0.1:8765/lumine-presentaciones/defensa/';
  await p.goto(base + 'laminas.html?todo#lamina-1');
  const total = await p.evaluate(() => document.querySelectorAll('section.lam').length);
  const fallas = [];
  for (let n = desde; n <= Math.min(hasta, total); n++) {
    await p.goto(base + `laminas.html?todo#lamina-${n}`);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(250);
    const r = await p.evaluate(() => {
      const s = document.querySelector('.lam.vis'), k = 1920 / s.getBoundingClientRect().width;
      const visible = el => { for (let e = el; e && e !== s; e = e.parentElement) { const c = getComputedStyle(e); if (c.display === 'none' || c.visibility === 'hidden' || +c.opacity < .05) return false; } return true; };
      const lineas = [];
      const w = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
      for (let t; (t = w.nextNode());) {
        if (!t.textContent.trim() || !visible(t.parentElement)) continue;
        const rg = document.createRange(); rg.selectNodeContents(t);
        for (const q of rg.getClientRects()) if (q.width > 2 && q.height > 4) lineas.push({t, x1: q.left * k, y1: q.top * k, x2: q.right * k, y2: q.bottom * k, txt: t.textContent.trim().slice(0, 40)});
      }
      const out = [];
      for (let i = 0; i < lineas.length; i++) for (let j = i + 1; j < lineas.length; j++) {
        const a = lineas[i], c = lineas[j]; if (a.t === c.t) continue;
        const ix = Math.min(a.x2, c.x2) - Math.max(a.x1, c.x1), iy = Math.min(a.y2, c.y2) - Math.max(a.y1, c.y1);
        // Se tapan si comparten más de un tercio de la altura de la línea más baja y algo de ancho.
        const h = Math.min(a.y2 - a.y1, c.y2 - c.y1);
        if (ix > 6 && iy > h / 3) out.push(`«${a.txt}» con «${c.txt}»`);
      }
      return [...new Set(out)].slice(0, 4);
    });
    if (r.length) fallas.push(`${n}: ${r.join(' · ')}`);
  }
  await b.close();
  if (fallas.length) { console.log('FALLA solapes:\n' + fallas.join('\n')); process.exit(1); }
  console.log(`PASS solapes: láminas ${desde} a ${Math.min(hasta, total)} sin textos montados.`);
})();
