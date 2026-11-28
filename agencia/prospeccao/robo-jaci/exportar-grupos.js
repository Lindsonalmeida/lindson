// Exporta os números dos participantes dos grupos do WhatsApp da clínica para CSV LOCAL (não sobe nada, não envia nada).
// Pedido do Lindson, 28/11/2026. Feche o Robô Jaci antes (mesma sessão).
import pkg from 'whatsapp-web.js';
import qrcode from 'qrcode-terminal';
import { writeFileSync, existsSync, mkdirSync } from 'fs';
import { dirname, join } from 'path';
import { fileURLToPath } from 'url';
import { createInterface } from 'readline/promises';
const { Client, LocalAuth } = pkg;
const PASTA = dirname(fileURLToPath(import.meta.url)); process.chdir(PASTA);
const CHROME = [process.env.CHROME, 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', 'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
  (process.env.LOCALAPPDATA || '') + '\\Google\\Chrome\\Application\\chrome.exe'].find(c => c && existsSync(c));
const wa = new Client({ authStrategy: new LocalAuth({ clientId: 'jaci', dataPath: join(PASTA, '.wwebjs_auth') }), puppeteer: { headless: false, executablePath: CHROME, args: ['--no-sandbox', '--disable-gpu'] } });
wa.on('qr', qr => { console.log('\nEscaneie com o WhatsApp DA CLÍNICA:'); qrcode.generate(qr, { small: true }); });
wa.on('ready', async () => {
  const rl = createInterface({ input: process.stdin, output: process.stdout });
  try {
    await new Promise(r => setTimeout(r, 10000));
    const grupos = await wa.pupPage.evaluate(async () => {
      const S = window.Store; const out = [];
      for (const c of S.Chat.getModelsArray()) {
        if (!c.id || c.id.server !== 'g.us') continue;
        let m = c.groupMetadata; try { if (!m || !m.participants || !m.participants.length) m = await S.GroupMetadata.find(c.id); } catch (e) {}
        const ps = (m && m.participants ? m.participants.getModelsArray() : []).map(p => {
          const ct = S.Contact.get(p.id); const pn = p.phoneNumber || (ct && ct.phoneNumber);
          const user = (pn && pn.user) || (p.id.server === 'c.us' ? p.id.user : '');
          return { fone: user, nome: (ct && (ct.name || ct.pushname || ct.verifiedName)) || '' };
        });
        out.push({ nome: c.formattedTitle || c.name || (m && m.subject) || c.id.user, ps });
      }
      return out;
    });
    if (!grupos.length) { console.log('Nenhum grupo encontrado.'); process.exit(0); }
    grupos.forEach((g, i) => console.log(`${i + 1}. ${g.nome} (${g.ps.length} pessoas)`));
    const e = (await rl.question('\nNúmeros dos grupos separados por vírgula (ou ENTER para todos): ')).trim();
    const esc = e ? e.split(',').map(x => grupos[+x.trim() - 1]).filter(Boolean) : grupos;
    const dir = join(PASTA, 'exportados'); if (!existsSync(dir)) mkdirSync(dir);
    const eu = wa.info.wid.user;
    for (const g of esc) {
      const linhas = g.ps.filter(p => p.fone && p.fone !== eu).map(p => [p.nome, p.fone].map(v => String(v).replace(/[;\n]/g, ' ')).join(';'));
      const sem = g.ps.filter(p => !p.fone).length;
      const arq = join(dir, g.nome.replace(/[^\p{L}\p{N} -]/gu, '').trim().slice(0, 50) + '.csv');
      writeFileSync(arq, '\ufeffnome;whatsapp\n' + linhas.join('\n'));
      console.log(`${g.nome}: ${linhas.length} números salvos${sem ? `, ${sem} com número oculto pelo WhatsApp` : ''} → ${arq}`);
    }
    console.log('\nPronto. Nada foi enviado e nada foi para a fila do robô.');
  } catch (e) { console.log('Erro:', e && (e.stack || e.message || e)); }
  process.exit(0);
});
wa.initialize();
