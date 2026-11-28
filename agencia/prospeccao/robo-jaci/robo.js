// Robô WhatsApp da Clínica Dra. Jaci Cunha (conta Lindson, 28/11/2026). Baseado no robo-sdr, mas SEPARADO do time VIRTÙ:
// outro chip (o número da clínica), outra sessão (LocalAuth "jaci"), outra fila (/api/sdr-jaci), outro token, outros contadores.
// Uso: node robo.js   (o iniciar.cmd deixa ligado e religa sozinho)
// ATENÇÃO: automação no WhatsApp Web vai contra as regras do WhatsApp; por isso o teto é baixo (30 por dia) e o intervalo é longo.
import pkg from 'whatsapp-web.js';
import qrcode from 'qrcode-terminal';
import { readFileSync, writeFileSync, existsSync, renameSync } from 'fs';
import { dirname, join } from 'path';
import { fileURLToPath } from 'url';
const { Client, LocalAuth, MessageMedia } = pkg;
const PASTA = dirname(fileURLToPath(import.meta.url)); process.chdir(PASTA);
const CENTRAL = process.env.SDR_CENTRAL || 'https://lindsonalmeida.pages.dev/api/sdr-jaci';
const TOKEN = process.env.SDR_JACI_TOKEN || (existsSync(join(PASTA, 'token.txt')) ? readFileSync(join(PASTA, 'token.txt'), 'utf8').trim() : '');
if (!TOKEN) { console.log('Falta o arquivo token.txt nesta pasta (rode o instalar.cmd).'); process.exit(1); }

let TODO = {}; try { TODO = JSON.parse(readFileSync(join(PASTA, 'config.json'), 'utf8')); } catch (e) {}
const CFG = { nome: 'Robô Jaci', inicio: '', teto: 30, inicial: 30, aumento: 0, hora_ini: '08:00', hora_fim: '18:00', intervalo_min: 12, intervalo_max: 22, digitando: true, fim_de_semana: true, teto_followups: 30, ...(TODO.jaci || {}) };
const hoje = () => new Date().toLocaleDateString('sv-SE');
if (!/^\d{4}-\d{2}-\d{2}$/.test(CFG.inicio)) { CFG.inicio = hoje(); TODO.jaci = { ...(TODO.jaci || {}), inicio: CFG.inicio };
  try { writeFileSync(join(PASTA, 'config.json.tmp'), JSON.stringify(TODO, null, 2)); renameSync(join(PASTA, 'config.json.tmp'), join(PASTA, 'config.json')); } catch (e) {} }
// aquecimento: começa em "inicial" por dia e sobe "aumento" por semana até o "teto" (nunca passa de 30)
export const limiteDoDia = (cfg, dia = hoje()) => { const t = Date.parse(cfg.inicio || ''); const sem = isNaN(t) ? 0 : Math.max(0, Math.floor((Date.parse(dia) - t) / (7 * 864e5))); return Math.min(cfg.teto, 30, cfg.inicial + (cfg.aumento || 0) * sem) || 20; };
const minutos = s => { const [h, m] = String(s).split(':').map(Number); return h * 60 + (m || 0); };
const podeAgora = () => { const d = new Date(), w = d.getDay(), m = d.getHours() * 60 + d.getMinutes(); return (CFG.fim_de_semana || (w >= 1 && w <= 5)) && m >= minutos(CFG.hora_ini) && m < minutos(CFG.hora_fim); };
const contador = nome => { const f = join(PASTA, nome); return { ler: () => { try { const j = JSON.parse(readFileSync(f, 'utf8')); return j.dia === hoje() ? j.n : 0; } catch (e) { return 0; } },
  soma() { writeFileSync(f, JSON.stringify({ dia: hoje(), n: this.ler() + 1 })); } }; };
const NOVAS = contador('enviados-jaci.json'), FU = contador('followups-jaci.json');
const JA = join(PASTA, 'ja-enviados.json'), lerJa = () => { try { return new Set(JSON.parse(readFileSync(JA, 'utf8'))); } catch (e) { return new Set(); } };
const so8 = n => String(n).replace(/\D/g, '').slice(-8);
const somaJa = n => { const s = lerJa(); s.add(so8(n)); writeFileSync(JA, JSON.stringify([...s])); };

let fila = Promise.resolve();
const api = (q, corpo) => (fila = fila.catch(() => {}).then(() => fetch(CENTRAL + q, { method: corpo ? 'POST' : 'GET',
  headers: { Authorization: 'Bearer ' + TOKEN, 'Content-Type': 'application/json' }, body: corpo ? JSON.stringify(corpo) : undefined, signal: AbortSignal.timeout(60e3) })
  .then(async r => { const j = await r.json(); if (!r.ok) throw new Error(j.erro || r.status); return j; })));
const espera = ms => new Promise(r => setTimeout(r, ms));
const diz = (...t) => console.log(new Date().toLocaleTimeString('pt-BR'), `[${CFG.nome}]`, ...t);
// Lindson 28/11: as 30 do dia precisam sair até as 18h. O intervalo se ajusta ao tempo que falta (mín. 3 min, máx. intervalo_max), com variação.
const sorteio = () => {
  const d = new Date(), agora = d.getHours() * 60 + d.getMinutes(), resta = Math.max(1, minutos(CFG.hora_fim) - agora - 5);
  const faltam = Math.max(1, limiteDoDia(CFG) - NOVAS.ler());
  const base = Math.min(CFG.intervalo_max, Math.max(3, resta / faltam));
  return base * (0.75 + Math.random() * 0.4) * 60e3;
};
const pausaFU = () => (2 + Math.random() * 3) * 60e3;

const CHROME = [process.env.CHROME, 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', 'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
  (process.env.LOCALAPPDATA || '') + '\\Google\\Chrome\\Application\\chrome.exe', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find(c => c && existsSync(c));
const wa = new Client({ authStrategy: new LocalAuth({ clientId: 'jaci', dataPath: join(PASTA, '.wwebjs_auth') }), takeoverOnConflict: true, takeoverTimeoutMs: 15000,
  puppeteer: { headless: false, executablePath: CHROME, args: ['--no-sandbox', '--disable-gpu'] } });
process.title = 'Robo Jaci';
wa.on('qr', qr => { console.log('\n=== Escaneie com o WhatsApp DA CLÍNICA (Aparelhos conectados → Conectar um aparelho) ==='); qrcode.generate(qr, { small: true }); });
wa.on('authenticated', () => diz('Login feito. Abrindo as conversas…'));
wa.on('disconnected', r => { diz('WhatsApp desconectou:', r, r === 'LOGOUT' ? '→ escaneie o QR de novo' : '→ religando'); process.exit(r === 'LOGOUT' ? 1 : 2); });
wa.on('auth_failure', m => { diz('Falha no login:', m); process.exit(1); });
let pronto = false; setTimeout(() => { if (!pronto) { diz('WhatsApp não abriu em 4 min: reiniciando.'); process.exit(2); } }, 4 * 60e3);

const meus = new Set(), ultimoEnvio = {}, ocupado = new Set(), pendente = {};
async function digitaEEnvia(chatId, texto) {
  if (!/@(c\.us|lid)$/.test(String(chatId))) throw new Error('envio bloqueado: só conversa privada (nunca em grupo)');
  try { const chat = await wa.getChatById(chatId); await chat.sendSeen(); await espera(1500 + Math.random() * 2500); if (CFG.digitando) await chat.sendStateTyping(); } catch (e) {}
  await espera(Math.min(texto.length * 55, 12000) + Math.random() * 2500);
  meus.add(texto.trim()); await wa.sendMessage(chatId, texto); ultimoEnvio[chatId] = Date.now();
}
async function umEnvio() {
  if (!podeAgora()) return 'fora';
  if (NOVAS.ler() >= limiteDoDia(CFG)) return 'limite';
  const r = await api('?lote=1'); if (r.pausado) return 'pausado';
  const c = r.lote && r.lote[0]; if (!c) return 'vazio';
  if (lerJa().has(so8(c.wa))) { await api('', { acao: 'enviado', id: c.id }); return 'pulou'; }
  const id = await wa.getNumberId(c.wa);
  if (!id) { await api('', { acao: 'semwa', id: c.id }); diz(`${c.nome}: sem WhatsApp`); return 'pulou'; }
  // imagem de abertura (Lindson 28/11): vai antes do texto, se o arquivo existir e estiver no prazo (imagem_ate)
  const IMG = join(PASTA, CFG.imagem || 'imagem-abertura.jpg');
  const comImg = existsSync(IMG) && (!CFG.imagem_ate || hoje() <= CFG.imagem_ate);
  const partes = c.msg.split(/\n\s*\n/).map(x => x.trim()).filter(Boolean);
  for (let i = 0; i < partes.length; i++) { if (i) await espera(3000 + Math.random() * 4000); await digitaEEnvia(id._serialized, partes[i]);
    if (i === 0 && comImg) { // imagem depois da saudação (com a conversa já aberta, o WhatsApp aceita a mídia)
      await espera(2500 + Math.random() * 2500);
      try { const chat = await wa.getChatById(id._serialized); await chat.sendMessage(MessageMedia.fromFilePath(IMG), { sendSeen: false }); }
      catch (e) { try { await wa.sendMessage(id._serialized, MessageMedia.fromFilePath(IMG), { sendSeen: false }); } catch (e2) { diz('Imagem não foi:', e2.message); } }
    } }
  NOVAS.soma(); somaJa(c.wa); await api('', { acao: 'enviado', id: c.id });
  diz(`${c.nome}: enviado ✓ (${NOVAS.ler()}/${limiteDoDia(CFG)} hoje)`); return 'ok';
}
async function followUps() {
  if (!podeAgora()) return; const r = await api('?followup=1');
  for (const f of (r.lista || [])) {
    if (FU.ler() >= CFG.teto_followups) return;
    const id = await wa.getNumberId(f.wa); if (!id) continue;
    await digitaEEnvia(id._serialized, f.msg); FU.soma(); await api('', { acao: 'fu', id: f.id, tipo: f.tipo });
    diz(`Follow-up ${f.tipo} enviado.`); await espera(pausaFU());
  }
}
wa.on('ready', async () => {
  pronto = true; await espera(15000);
  diz(`Conectado. Envia ${CFG.fim_de_semana ? 'todos os dias' : 'de seg a sex'}, das ${CFG.hora_ini} às ${CFG.hora_fim}, até ${limiteDoDia(CFG)} novas por dia.`);
  let aviso = '', ultFU = 0;
  for (;;) {
    let pausado = false; try { pausado = !!(await api('', { acao: 'robo', estado: aviso || 'Trabalhando', enviados: NOVAS.ler(), limite: limiteDoDia(CFG) })).pausado; } catch (e) {}
    if (pausado) { if (aviso !== 'Pausado pelo painel.') diz(aviso = 'Pausado pelo painel.'); await espera(2 * 60e3); continue; }
    if (Date.now() - ultFU > 60 * 60e3) { ultFU = Date.now(); try { await followUps(); } catch (e) { diz('Erro no follow-up:', e.message); } }
    let r; try { r = await umEnvio(); } catch (e) {
      if (/detached Frame|Execution context|Target closed|Session closed|Protocol error/i.test(String(e && e.message))) { diz('Página recarregou: reiniciando.'); process.exit(2); }
      diz('Erro:', e.message); r = 'erro'; }
    const m = { fora: 'Fora do horário. Aguardando…', limite: 'Limite do dia atingido. Volto amanhã.', vazio: 'Fila vazia (importe contatos ou libere a revisão no painel).', pausado: 'Pausado pelo painel.' }[r];
    if (m && m !== aviso) diz(aviso = m); else if (!m) aviso = '';
    await espera(r === 'ok' || r === 'pulou' ? sorteio() : (r === 'vazio' ? 10 : r === 'erro' ? 5 : 10) * 60e3);
  }
});
// conversa: junta as mensagens seguidas da cliente, manda para a Central (IA com as regras do CFO) e responde digitando
wa.on('message', async m => {
  try {
    if (m.from.endsWith('@g.us') || m.from === 'status@broadcast' || m.isStatus) return;
    let texto = m.body || '';
    if (m.hasMedia && !m.body) texto = m.type === 'ptt' || m.type === 'audio' ? '[a cliente mandou um áudio]' : '[a cliente mandou um arquivo]';
    (pendente[m.from] = pendente[m.from] || []).push(texto);
    if (ocupado.has(m.from)) return; ocupado.add(m.from);
    await espera(20000);
    const tudo = pendente[m.from].join('\n'); delete pendente[m.from];
    let r; try { r = await api('', { acao: 'msg', wa: m.from.replace(/@.*/, ''), texto: tudo }); } catch (e) { ocupado.delete(m.from); return; } // não é contato da lista: ignora
    if (r.responder && r.responder.length) { await espera(Math.max(0, (r.atraso || 30) - 20) * 1000); for (const t of r.responder) await digitaEEnvia(m.from, t); }
    diz(`Resposta de ${m.from.replace(/@.*/, '').slice(-4)} → ${r.motivo || ''}${r.humano ? ' · PASSOU PARA A EQUIPE' : ''}${r.fim ? ' · ' + r.fim.toUpperCase() : ''}`);
  } catch (e) { diz('Erro na conversa:', String(e && e.message || e)); }
  ocupado.delete(m.from);
});
// alguém da clínica respondeu pelo celular: o robô sai daquela conversa
wa.on('message_create', async m => {
  try { if (!m.fromMe || meus.has((m.body || '').trim()) || m.to.endsWith('@g.us')) return;
    await api('', { acao: 'humano_celular', wa: m.to.replace(/@.*/, '') }); } catch (e) {}
});
diz('Iniciando o robô…'); wa.initialize();
