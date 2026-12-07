// Renderiza html/NN.html em NN.png (1080x1920), um por vez. Uso: node render.js [NN ...]
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const b = await chromium.launch();
  const ids = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(path.join(__dirname, 'html')).map(f => f.replace('.html', ''));
  for (const id of ids) {
    const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
    await pg.goto('file://' + path.join(__dirname, 'html', id + '.html'));
    await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(400);
    await pg.screenshot({ path: path.join(__dirname, id + '.png') });
    await pg.close();
  }
  await b.close();
})();
