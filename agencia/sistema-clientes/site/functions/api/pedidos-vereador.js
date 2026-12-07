// /api/pedidos-vereador: fila de pedidos da Linha Vereador (Radar da Cadeira, Mapa da Câmara, Alerta da Cidade). Conta Zuleide, 07/12/2026.
// Só admin logado. Dados no KV CONTAS (chave 'dados:admin:pedidos-vereador'), nunca em caminho público.
// Fonte no repo lindson: agencia/sistema-clientes/site/functions/api/pedidos-vereador.js (cópia idêntica aqui).
// GET → { pedidos, urgentesHoje, limiteUrgentes }
// POST { acao:'novo', produto, tier, cidade, uf, partido, vereador, whatsapp, prazo?, obs?, forcar? }  (3º urgente do dia → 409 com aviso, a menos que forcar)
// POST { acao:'status', id, status } · POST { acao:'apagar', id }
import { json, quemE, configurado, faltaConfig } from '../_lib.js';
const K = 'dados:admin:pedidos-vereador', LIM = 2;
const HORAS = { radar: { normal: 72, prioridade: 48, urgente: 24 }, mapa: { normal: 48, urgente: 24 }, alerta: { normal: 168 } };
const STATUS = ['novo', 'pago', 'produção', 'revisão', 'entregue', 'cancelado'];
const c = (s, n) => String(s ?? '').trim().slice(0, n);
const diaSL = d => new Date(new Date(d).getTime() - 3 * 3600e3).toISOString().slice(0, 10); // dia em São Luís (UTC−3)
const urgHoje = L => L.filter(p => p.tier === 'urgente' && p.status !== 'cancelado' && diaSL(p.criado) === diaSL(Date.now())).length;
async function admin(request, env) { const q = await quemE(request, env); return q && q.cli === 'admin' ? q : null; }
export async function onRequestGet({ request, env }) {
  if (!configurado(env)) return faltaConfig();
  if (!await admin(request, env)) return json({ erro: 'Entre como administrador.' }, 401);
  const r = (await env.CONTAS.get(K, 'json')) || {}; const L = r.pedidos || [];
  return json({ pedidos: L, urgentesHoje: urgHoje(L), limiteUrgentes: LIM, status: STATUS, horas: HORAS });
}
export async function onRequestPost({ request, env }) {
  if (!configurado(env)) return faltaConfig();
  const q = await admin(request, env); if (!q) return json({ erro: 'Entre como administrador.' }, 401);
  let b; try { b = await request.json(); } catch (e) { return json({ erro: 'Pedido inválido.' }, 400); }
  const r = (await env.CONTAS.get(K, 'json')) || {}; let L = r.pedidos || [];
  if (b.acao === 'novo') {
    const produto = c(b.produto, 10), tier = c(b.tier, 12);
    if (!HORAS[produto] || !HORAS[produto][tier]) return json({ erro: 'Produto ou prazo inválido.' }, 400);
    const vereador = c(b.vereador, 80), cidade = c(b.cidade, 60), uf = c(b.uf, 2).toUpperCase();
    if (!vereador || !cidade || !/^[A-Z]{2}$/.test(uf)) return json({ erro: 'Preencha vereador, cidade e UF.' }, 400);
    if (tier === 'urgente' && urgHoje(L) >= LIM && !b.forcar) return json({ erro: `Já há ${LIM} pedidos urgentes hoje. Ofereça 48 h (regra interna) ou confirme mesmo assim.`, aviso: 'limite' }, 409);
    if (L.length >= 2000) return json({ erro: 'Limite de pedidos.' }, 400);
    const agora = new Date(), prazo = b.prazo && !isNaN(Date.parse(b.prazo)) ? new Date(b.prazo) : new Date(agora.getTime() + HORAS[produto][tier] * 3600e3);
    const p = { id: agora.getTime().toString(36) + Math.random().toString(36).slice(2, 6), produto, tier, cidade, uf, partido: c(b.partido, 20), vereador,
      whatsapp: c(b.whatsapp, 20).replace(/\D/g, ''), obs: c(b.obs, 300), status: STATUS.includes(b.status) ? b.status : 'novo',
      criado: agora.toISOString(), prazo: prazo.toISOString(), por: q.email.split('@')[0], origem: c(b.origem, 20) || 'manual' };
    L.push(p);
  } else if (b.acao === 'status') {
    const p = L.find(x => x.id === b.id); if (!p || !STATUS.includes(b.status)) return json({ erro: 'Pedido ou status inválido.' }, 400);
    p.status = b.status; p.atualizado = new Date().toISOString(); if (b.status === 'entregue') p.entregue = p.atualizado;
  } else if (b.acao === 'apagar') L = L.filter(x => x.id !== b.id);
  else return json({ erro: 'Ação inválida.' }, 400);
  await env.CONTAS.put(K, JSON.stringify({ pedidos: L, versao: (r.versao || 0) + 1, em: new Date().toISOString() }));
  return json({ ok: true, pedidos: L, urgentesHoje: urgHoje(L), limiteUrgentes: LIM });
}
