// Importa os contatos da Dra. Jaci para a fila do Robô Jaci (/api/sdr-jaci). Conta Lindson, 28/11/2026.
// Uso: node importar.js contatos.csv            (ou .vcf)  → mostra o resumo e pergunta antes de subir
//      node importar.js contatos.vcf --regiao     → a Jaci confirma que TODA a lista é da região (Zé Doca e vizinhas)
//      node importar.js contatos.csv --simular    → só mostra, não sobe nada
// Gera revisao-AAAA-MM-DD.csv com os contatos que precisam de conferência (também aparecem no painel, aba Robô WhatsApp).
import { readFileSync, writeFileSync, existsSync } from 'fs';
import { dirname, join } from 'path';
import { fileURLToPath } from 'url';
import { createInterface } from 'readline/promises';
import { lerCSV, lerVCF, classificar } from './filtro.js';
const PASTA = dirname(fileURLToPath(import.meta.url));
const arq = process.argv.slice(2).find(a => !a.startsWith('--'));
if (!arq || !existsSync(arq)) { console.log('Use: node importar.js <arquivo .csv ou .vcf> [--regiao] [--simular]'); process.exit(1); }
const CFG = JSON.parse(readFileSync(join(PASTA, 'config.json'), 'utf8')).publico;
const txt = readFileSync(arq, 'utf8');
const contatos = /BEGIN:VCARD/i.test(txt) ? lerVCF(txt) : lerCSV(txt);
const r = classificar(contatos, { cidades: CFG.cidades, ddd: CFG.ddd, regiaoConfirmada: process.argv.includes('--regiao') });
const motivos = {}; for (const f of r.fora) { const k = f.motivo.replace(/:.*/, ''); motivos[k] = (motivos[k] || 0) + 1; }
console.log(`\nLidos: ${contatos.length}\nVão para o envio: ${r.enviar.length}\nRevisão manual (a Jaci confere no painel): ${r.revisao.length}\nFora: ${r.fora.length}`, motivos);
const rev = join(PASTA, `revisao-${new Date().toISOString().slice(0, 10)}.csv`);
writeFileSync(rev, '﻿nome;whatsapp;motivo\n' + r.revisao.map(x => [x.nome, x.wa, x.motivo].map(v => String(v).replace(/;/g, ',')).join(';')).join('\n'));
console.log('Lista de revisão salva em', rev);
if (process.argv.includes('--simular')) process.exit(0);
const rl = createInterface({ input: process.stdin, output: process.stdout });
if (!/^s/i.test(await rl.question('\nSubir para a fila do robô? (s/n) '))) process.exit(0); rl.close();
const TOKEN = process.env.SDR_JACI_TOKEN || readFileSync(join(PASTA, 'token.txt'), 'utf8').trim();
const CENTRAL = process.env.SDR_CENTRAL || 'https://lindsonalmeida.pages.dev/api/sdr-jaci';
const todos = r.enviar.concat(r.revisao); let soma = { adicionados: 0, revisao: 0, fora: 0 };
for (let i = 0; i < todos.length; i += 500) {
  const resp = await fetch(CENTRAL, { method: 'POST', headers: { Authorization: 'Bearer ' + TOKEN, 'Content-Type': 'application/json' }, body: JSON.stringify({ acao: 'adicionar', contatos: todos.slice(i, i + 500) }) });
  const j = await resp.json(); if (!resp.ok) { console.log('Erro da Central:', j.erro || resp.status); process.exit(1); }
  soma.adicionados += j.adicionados; soma.revisao += j.revisao; soma.fora += j.fora.length;
}
console.log(`Pronto: ${soma.adicionados} novos na Central (${soma.revisao} na revisão), ${soma.fora} já estavam lá ou pediram para parar.`);
