// Importa os participantes do grupo de WhatsApp da Clínica Dra. Jaci para a fila do Robô Jaci (pedido do Lindson, 28/11/2026, conta Lindson).
// Uso: node importar-grupo.js                      → lista os grupos do número da clínica; escolha pelo número ou pelo nome
//      node importar-grupo.js <link de convite>    → acha o grupo pelo convite (chat.whatsapp.com/CODIGO) com getInviteInfo
//      ... --simular                               → só mostra, não sobe nada
// O link do convite NUNCA vai para arquivo público: passe como argumento ou ponha em config.local.json ({"convite_grupo":"..."}, no .gitignore).
// Regras: filtro de mulheres (dúvida → revisão), origem "grupo", SEM filtro de cidade (grupo da própria clínica = relação existente).
// O robô NUNCA manda mensagem dentro do grupo: cada pessoa recebe no privado, no mesmo ritmo (até 30/dia, intervalos) e com o PARAR.
// Feche o Robô Jaci antes de rodar (os dois usam a mesma sessão do WhatsApp).
import pkg from 'whatsapp-web.js';
import qrcode from 'qrcode-terminal';
import { readFileSync, writeFileSync, existsSync } from 'fs';
import { dirname, join } from 'path';
import { fileURLToPath } from 'url';
import { createInterface } from 'readline/promises';
import { classificarGrupo, codigoConvite } from './filtro.js';
const { Client, LocalAuth } = pkg;
const PASTA = dirname(fileURLToPath(import.meta.url)); process.chdir(PASTA);
const SIMULAR = process.argv.includes('--simular');
let LOCAL = {}; try { LOCAL = JSON.parse(readFileSync(join(PASTA, 'config.local.json'), 'utf8')); } catch (e) {}
const argLink = process.argv.slice(2).find(a => !a.startsWith('--')) || LOCAL.convite_grupo || '';
{
  const rl = createInterface({ input: process.stdin, output: process.stdout });
  const CHROME = [process.env.CHROME, 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe', 'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
    (process.env.LOCALAPPDATA || '') + '\\Google\\Chrome\\Application\\chrome.exe', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].find(c => c && existsSync(c));
  const wa = new Client({ authStrategy: new LocalAuth({ clientId: 'jaci', dataPath: join(PASTA, '.wwebjs_auth') }), puppeteer: { headless: false, executablePath: CHROME, args: ['--no-sandbox', '--disable-gpu'] } });
  wa.on('qr', qr => { console.log('\nEscaneie com o WhatsApp DA CLÍNICA (Aparelhos conectados → Conectar um aparelho):'); qrcode.generate(qr, { small: true }); });
  wa.on('ready', async () => {
    try {
      await new Promise(r => setTimeout(r, 8000)); // espera o WhatsApp Web carregar as conversas
      const cod = codigoConvite(argLink); let grupo = null;
      const listaGrupos = async () => { try { return (await wa.getChats()).filter(c => c.isGroup); } catch (e) { console.log('(não consegui listar os grupos: ' + e.message + ')'); return []; } };
      const chats = cod ? [] : await listaGrupos();
      if (cod) {
        const info = await wa.getInviteInfo(cod); const gid = info && (info.id && (info.id._serialized || info.id));
        console.log('Convite do grupo:', info && (info.subject || info.groupMetadata?.subject) || '(sem nome)');
        console.log('Id do grupo:', gid || '(sem id)');
        for (let i = 0; i < 3 && !grupo; i++) {
          try { const c = gid ? await wa.getChatById(gid) : null; if (c && c.isGroup) grupo = c; } catch (e) { console.log('(tentativa ' + (i + 1) + ': ' + e.message + ')'); }
          if (!grupo) await new Promise(r => setTimeout(r, 5000));
        }
        if (grupo && !(grupo.participants || []).length) { try { const m = await wa.pupPage.evaluate(async id => { const W = window.Store; const g = await W.GroupMetadata.find(W.WidFactory.createWid(id)); return (g && g.participants ? g.participants.getModelsArray() : []).map(p => ({ id: { _serialized: p.id._serialized, user: p.id.user } })); }, gid); if (m.length) grupo = { name: grupo.name, participants: m }; } catch (e) { console.log('(participantes: ' + e.message + ')'); } }
        if (!grupo) {
          console.log('\nNão consegui abrir o grupo por este número. Confira se o WhatsApp da clínica está no grupo e rode de novo. (Não vou entrar sozinho: essa função está quebrada nesta versão.)'); process.exit(1);
          if (!/^s$/i.test((await rl.question('Entrar no grupo com o número da clínica? Só entra se digitar s (s/n) ')).trim())) { console.log('Não entrei. Nada foi importado.'); process.exit(0); }
          const id = await wa.acceptInvite(cod); await new Promise(r => setTimeout(r, 5000)); grupo = await wa.getChatById(id || gid);
        }
      } else {
        if (!chats.length) { console.log('O número da clínica não está em nenhum grupo.'); process.exit(0); }
        chats.forEach((c, i) => console.log(`${i + 1}. ${c.name} (${c.participants.length} pessoas)`));
        const e = (await rl.question('\nNúmero ou nome do grupo: ')).trim().toLowerCase();
        grupo = chats[+e - 1] || chats.find(c => c.name.toLowerCase() === e) || chats.find(c => c.name.toLowerCase().includes(e));
        if (!grupo) { console.log('Grupo não encontrado.'); process.exit(1); }
      }
      const eu = wa.info.wid.user, pessoas = [];
      for (const p of grupo.participants) {
        let nome = ''; try { const ct = await wa.getContactById(p.id._serialized); nome = ct.name || ct.pushname || ''; } catch (e) {}
        pessoas.push({ nome, fone: p.id.user, eu: p.id.user === eu });
      }
      const r = classificarGrupo(pessoas);
      console.log(`\nGrupo: ${grupo.name}\nParticipantes: ${pessoas.length}\nVão para o envio (no privado): ${r.enviar.length}\nRevisão (a Jaci confere no painel): ${r.revisao.length}\nFora: ${r.fora.length}`);
      const rev = join(PASTA, `revisao-grupo-${new Date().toISOString().slice(0, 10)}.csv`);
      writeFileSync(rev, '\ufeffnome;whatsapp;motivo\n' + r.revisao.map(x => [x.nome, x.wa, x.motivo].map(v => String(v).replace(/;/g, ',')).join(';')).join('\n'));
      if (SIMULAR || !/^s/i.test(await rl.question('\nSubir para a fila do robô? (s/n) '))) process.exit(0);
      const TOKEN = process.env.SDR_JACI_TOKEN || readFileSync(join(PASTA, 'token.txt'), 'utf8').trim();
      const CENTRAL = process.env.SDR_CENTRAL || 'https://lindsonalmeida.pages.dev/api/sdr-jaci';
      const resp = await fetch(CENTRAL, { method: 'POST', headers: { Authorization: 'Bearer ' + TOKEN, 'Content-Type': 'application/json' }, body: JSON.stringify({ acao: 'adicionar', contatos: r.enviar.concat(r.revisao) }) });
      const j = await resp.json(); if (!resp.ok) { console.log('Erro da Central:', j.erro || resp.status); process.exit(1); }
      console.log(`Pronto: ${j.adicionados} novos na fila (${j.revisao} na revisão), ${j.fora.length} já estavam lá ou pediram para parar. Nada foi enviado no grupo.`);
    } catch (e) { console.log('Erro:', e && (e.stack || e.message || e)); console.log('\nTente de novo em 1 minuto; se repetir, mande um print.'); }
    process.exit(0);
  });
  wa.initialize();
}
