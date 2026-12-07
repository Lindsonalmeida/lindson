// node render.js arquivo.html saida.pdf [png-das-paginas ex: 1,5,9]  (Playwright; uma execução por vez)
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const path = require('path');
(async () => {
  const [html, pdf, pgs] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 900 } });
  await p.goto('file://' + path.resolve(html), { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.pdf({ path: pdf, width: '1600px', height: '900px', printBackground: true, preferCSSPageSize: true });
  if (pgs) { const n = await p.$$('section.pg');
    for (const i of pgs.split(',')) await n[+i - 1].screenshot({ path: pdf.replace(/\.pdf$/, `-p${i}.png`) }); }
  await b.close();
})();
