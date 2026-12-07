// Gera exemplo-plano-90-dias.pdf e prévias PNG (p01, p10, p19 etc.) a partir de plano.html
const { chromium } = require('/opt/node-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + __dirname + '/plano.html', { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  const over = await p.evaluate(() => [...document.querySelectorAll('.pg')].map((s, i) => [i + 1, s.scrollHeight, s.scrollWidth]).filter(x => x[1] > 1350 || x[2] > 1080));
  console.log('estouro:', JSON.stringify(over));
  await p.pdf({ path: __dirname + '/exemplo-plano-90-dias.pdf', width: '1080px', height: '1350px', printBackground: true });
  const n = await p.evaluate(() => document.querySelectorAll('.pg').length);
  for (let i = 0; i < n; i++) { const el = (await p.$$('.pg'))[i]; await el.screenshot({ path: __dirname + `/previa/p${String(i + 1).padStart(2, '0')}.png` }); }
  await b.close();
})();
