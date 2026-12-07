// Renderiza cada SVG desta pasta em PNG 2x (Playwright)
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const b = await chromium.launch();
  const files = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(__dirname).filter(f => f.endsWith('.svg') || f === 'board.html');
  for (const f of files) {
    const p = path.join(__dirname, f), s = fs.readFileSync(p, 'utf8');
    let w, h;
    if (f.endsWith('.svg')) { const m = s.match(/width="(\d+)" height="(\d+)"/); w = +m[1]; h = +m[2]; }
    else { const m = s.match(/data-size="(\d+)x(\d+)"/); w = +m[1]; h = +m[2]; }
    const pg = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
    await pg.goto('file://' + p); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(300);
    await pg.screenshot({ path: p.replace(/\.(svg|html)$/, '.png'), clip: { x: 0, y: 0, width: w, height: h } });
    await pg.close();
  }
  await b.close();
})();
