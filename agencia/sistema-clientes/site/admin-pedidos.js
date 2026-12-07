// Aba "Pedidos · Linha Vereador" do admin (Lindson, 07/12/2026: "resolva tudo"; conta Zuleide).
// Fila de pedidos de Radar da Cadeira, Mapa da Câmara e Alerta da Cidade com prazo; urgentes primeiro; aviso de no máximo 2 urgentes/dia.
// Dados só por /api/pedidos-vereador (admin logado, KV). Injetado por painel-pedidos/injetar_pedidos.py.
(() => {
const V = window.__V, T = window.__T;
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const render = () => window.__render && window.__render();
const PROD = { radar: 'Radar da Cadeira', mapa: 'Mapa da Câmara', alerta: 'Alerta da Cidade' };
const TIERS = { radar: [['normal', '72 h'], ['prioridade', '48 h'], ['urgente', '24 h']], mapa: [['normal', '48 h'], ['urgente', '24 h']], alerta: [['normal', '1ª edição em 7 dias']] };
let D = null, erro = '', msg = '', prod = 'radar', pend = false;
async function api(body) {
  const r = await fetch('/api/pedidos-vereador', { method: body ? 'POST' : 'GET', credentials: 'same-origin', headers: body ? { 'Content-Type': 'application/json' } : {}, body: body ? JSON.stringify(body) : undefined });
  const j = await r.json().catch(() => ({})); if (!r.ok) throw Object.assign(new Error(j.erro || r.status), { st: r.status, j }); return j;
}
async function carrega() { if (pend) return; pend = true; try { D = await api(); } catch (e) { erro = e.st === 401 ? 'Entre como administrador para ver os pedidos.' : 'Não carregou. Confira a conexão.'; D = { pedidos: [] }; } pend = false; render(); }
const kpi = (r, v, nota, cor) => `<div class="card kpi"><div class="rot">${r}</div><div class="val"${cor ? ` style="color:${cor}"` : ''}>${v}</div><div class="var up"><span>${nota || ''}</span></div></div>`;
const falta = p => { const h = (Date.parse(p.prazo) - Date.now()) / 3600e3; return h < 0 ? `<b style="color:var(--erro)">atrasado ${Math.ceil(-h)} h</b>` : h < 24 ? `<b style="color:var(--amarelo)">faltam ${Math.floor(h)} h</b>` : `faltam ${Math.floor(h / 24)} d ${Math.floor(h % 24)} h`; };
const fmt = d => new Date(d).toLocaleString('pt-BR', { timeZone: 'America/Fortaleza', day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' });
const ordem = p => (['entregue', 'cancelado'].includes(p.status) ? 2 : 0) + (p.tier === 'urgente' ? 0 : 1) * 0.5;
const inp = (n, ph, w) => `<input data-pv="${n}" placeholder="${ph}" style="flex:${w || '1 1 160px'};min-width:0;background:transparent;color:inherit;border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:10px 14px;font:inherit;font-size:15px">`;
const sel = (n, op, v) => `<select data-pv="${n}" style="background:var(--painel,#141414);color:inherit;border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:10px 12px;font:inherit;font-size:15px">${op.map(([k, t]) => `<option value="${k}"${k === v ? ' selected' : ''}>${esc(t)}</option>`).join('')}</select>`;
const cartao = p => {
  const wa = p.whatsapp ? `<a class="btn" style="padding:6px 12px;font-size:13px" target="_blank" rel="noopener" href="https://wa.me/${p.whatsapp.length <= 11 ? '55' + p.whatsapp : p.whatsapp}?text=${encodeURIComponent(`Olá! Aqui é o Lindson. Seu ${PROD[p.produto]} de ${p.cidade}/${p.uf} está em produção.`)}">WhatsApp</a>` : '';
  const urg = p.tier === 'urgente' ? '<span style="font:700 11px system-ui;background:var(--erro,#c33);color:#fff;padding:4px 9px;border-radius:99px">URGENTE</span>' : `<span style="font:700 11px system-ui;background:#2a2a2a;padding:4px 9px;border-radius:99px">${esc(p.tier)}</span>`;
  return `<div class="card" style="padding:16px 18px;display:flex;flex-direction:column;gap:8px">
  <div style="display:flex;justify-content:space-between;gap:10px"><b style="font-size:15px">${esc(PROD[p.produto] || p.produto)} · ${esc(p.vereador)}</b>${urg}</div>
  <div style="font-size:13px;color:var(--apagado);display:flex;flex-wrap:wrap;gap:4px 12px"><span>${esc(p.cidade)}/${esc(p.uf)}</span><span>${esc(p.partido || 'partido ?')}</span><span>pedido ${fmt(p.criado)}</span><span>prazo ${fmt(p.prazo)}</span></div>
  <div style="font-size:14px">${['entregue', 'cancelado'].includes(p.status) ? esc(p.status) : falta(p)}</div>${p.obs ? `<div style="font-size:13px;color:var(--apagado)">${esc(p.obs)}</div>` : ''}
  <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center">${sel('st:' + p.id, (D.status || []).map(s => [s, s]), p.status)}${wa}</div></div>`;
};
T.pedidosver = 'Pedidos · Linha Vereador';
V.pedidosver = () => {
  if (D === null) { carrega(); return '<div class="card" style="padding:24px">Carregando pedidos…</div>'; }
  if (erro) return `<div class="card" style="padding:24px">${esc(erro)}</div>`;
  const L = [...(D.pedidos || [])].sort((a, b) => ordem(a) - ordem(b) || Date.parse(a.prazo) - Date.parse(b.prazo));
  const abertos = L.filter(p => !['entregue', 'cancelado'].includes(p.status)), atras = abertos.filter(p => Date.parse(p.prazo) < Date.now());
  const u = D.urgentesHoje || 0, lim = D.limiteUrgentes || 2;
  return `<div class="grade g4">${kpi('Em aberto', abertos.length, 'urgentes primeiro')}${kpi('Urgentes hoje', u + ' / ' + lim, u >= lim ? 'limite do dia: ofereça 48 h' : 'regra interna', u >= lim ? 'var(--erro)' : '')}${kpi('Atrasados', atras.length, 'prazo vencido', atras.length ? 'var(--erro)' : '')}${kpi('Entregues', L.filter(p => p.status === 'entregue').length, 'total')}</div>
  <div class="card" style="padding:16px 18px;margin-top:14px"><b>Novo pedido</b><div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:10px">
   ${sel('produto', Object.entries(PROD), prod)}${sel('tier', TIERS[prod], TIERS[prod][0][0])}${inp('vereador', 'Vereador(a) ou suplente (nome de urna)', '2 1 240px')}${inp('cidade', 'Cidade')}${inp('uf', 'UF', '0 0 80px')}${inp('partido', 'Partido', '0 1 120px')}${inp('whatsapp', 'WhatsApp com DDD', '1 1 170px')}${inp('obs', 'Observação (rivais do Alerta, foto…)', '2 1 260px')}
   <button class="btn am" data-pv-acao="novo">Registrar pedido</button></div>${msg ? `<div style="margin-top:10px;color:var(--amarelo)">${esc(msg)}</div>` : ''}</div>
  <div class="grade g3" style="margin-top:14px;gap:12px">${L.map(cartao).join('') || '<div class="card" style="padding:24px">Nenhum pedido ainda. Quando a Hubla estiver ligada, os pedidos pagos entram aqui sozinhos.</div>'}</div>`;
};
const val = n => (document.querySelector(`[data-pv="${n}"]`) || {}).value || '';
document.addEventListener('change', async e => {
  const t = e.target.closest && e.target.closest('[data-pv]'); if (!t) return; const n = t.dataset.pv;
  if (n === 'produto') { prod = t.value; render(); return; }
  if (n.startsWith('st:')) { try { D = { ...D, ...(await api({ acao: 'status', id: n.slice(3), status: t.value })) }; } catch (x) { msg = x.message; } render(); }
});
document.addEventListener('click', async e => {
  if (!e.target.closest || !e.target.closest('[data-pv-acao="novo"]')) return;
  const b = { acao: 'novo', produto: val('produto'), tier: val('tier'), vereador: val('vereador'), cidade: val('cidade'), uf: val('uf'), partido: val('partido'), whatsapp: val('whatsapp'), obs: val('obs') };
  try { D = { ...D, ...(await api(b)) }; msg = 'Pedido registrado.'; }
  catch (x) { if (x.st === 409 && confirm(x.message + '\n\nRegistrar mesmo assim?')) { try { D = { ...D, ...(await api({ ...b, forcar: true })) }; msg = 'Pedido urgente registrado acima do limite.'; } catch (y) { msg = y.message; } } else msg = x.message; }
  render();
});
})();
