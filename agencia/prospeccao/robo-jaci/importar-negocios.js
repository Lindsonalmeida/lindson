// Sobe a lista de NEGÓCIOS (apresentação da clínica + convite para avaliação agendada) para a fila do Robô Jaci. Conta Pedro, 28/11/2026.
// Uso: node importar-negocios.js negocios-jaci.csv   (colunas: nome,whatsapp,cidade,categoria,instagram,fonte — o CSV da extensão)
// Fila separada das pacientes: tipo 'negocio' (mensagem própria em functions/_sdr_jaci.js → APRESENTA).
import { readFileSync, existsSync } from 'fs'; import { join, dirname } from 'path'; import { fileURLToPath } from 'url';
const PASTA = dirname(fileURLToPath(import.meta.url)), arq = process.argv[2] || join(PASTA, 'negocios-jaci.csv');
if (!existsSync(arq)) { console.log('Não achei', arq); process.exit(1); }
const linhas = readFileSync(arq, 'utf8').split(/\r?\n/).filter(Boolean), cab = linhas.shift().split(',');
const col = n => cab.indexOf(n), contatos = [];
for (const l of linhas) { const v = l.split(','); const wa = (v[col('whatsapp')] || '').replace(/\D/g, '');
  if (wa) contatos.push({ nome: v[col('nome')], wa, cidade: v[col('cidade')], categoria: v[col('categoria')], ig: v[col('instagram')] || '', fonte: v[col('fonte')] || '', tipo: 'negocio', status: 'fila', motivo: 'negócio local (Google Maps): apresentação + convite para avaliação agendada' }); }
const TOKEN = process.env.SDR_JACI_TOKEN || readFileSync(join(PASTA, 'token.txt'), 'utf8').trim();
const r = await fetch(process.env.SDR_CENTRAL || 'https://lindsonalmeida.pages.dev/api/sdr-jaci', { method: 'POST', headers: { Authorization: 'Bearer ' + TOKEN, 'Content-Type': 'application/json' }, body: JSON.stringify({ acao: 'adicionar', contatos }) });
const j = await r.json(); console.log(r.ok ? `Pronto: ${j.adicionados} negócios na fila (${contatos.length} no arquivo). Fora: ${(j.fora || []).length}.` : 'Erro: ' + (j.erro || r.status));
