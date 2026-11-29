// Aba "Dossiês enviados" do admin (Lindson, 29/11/2026: "crie uma aba só de quem recebeu o dossiê").
// Fonte = lista oficial dele (painel-vereadores/dossies-enviados.json) casada com os leads; dados só por /api/vereadores?enviados=1 (admin logado).
// Injetado junto com admin-vereadores.js por painel-vereadores/injetar_vereadores.py.
(() => {
const V = window.__V, T = window.__T;
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const render = () => window.__render && window.__render();
const norm = s => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
const SIT = { eleito_qp: 'Eleito por QP', eleito_media: 'Eleito por média', suplente: 'Suplente', nao_eleito: 'Não eleito' };
let E = null, P = [], erro = '', busca = '', fPdf = '', pend = false;
async function carrega() {
  if (pend) return; pend = true;
  try { const r = await fetch('/api/vereadores?enviados=1', { credentials: 'same-origin' }); if (!r.ok) throw r.status; const j = await r.json();
    E = j.enviados || []; P = j.pendentes || []; [...E, ...P].forEach(v => v._q = norm([v.nome, v.leadNome, v.cidade, v.uf, v.cidade + '/' + v.uf, v.partido].join(' '))); }
  catch (e) { erro = e === 401 ? 'Entre como administrador para ver os dossiês.' : 'Não carregou. Confira a conexão.'; E = []; }
  pend = false; render();
}
const kpi = (r, v, nota) => `<div class="card kpi"><div class="rot">${r}</div><div class="val">${v}</div><div class="var up"><span>${nota || ''}</span></div></div>`;
const msg = v => `${v.leadNome || v.nome}, tudo bem? Aqui é o Lindson. Conseguiu ver o dossiê que preparei para o seu mandato? Quero saber o que achou.`;
const cartao = (v, pendente) => {
  const wa = v.wa ? `<a class="btn" style="padding:6px 12px;font-size:13px" href="https://wa.me/${esc(v.wa)}?text=${encodeURIComponent(msg(v))}" target="_blank" rel="noopener">WhatsApp follow-up</a>` : '';
  const pdf = v.pdf ? `<a class="btn am" style="padding:6px 12px;font-size:13px" href="${esc(v.pdf)}" target="_blank" rel="noopener">Dossiê PDF</a>` : '';
  const tag = pendente ? ['Pendente', '#3a3320', '#F5C518'] : v.pdf ? ['PDF no repo', '#9BE3B5', '#0A0A0A'] : ['Falta subir PDF', '#2a2a2a', '#F5F3EE'];
  const info = v.lead ? `<span>${esc(v.cidade)}/${esc(v.uf)}</span><span>${esc(v.partido || 'partido a levantar')}</span><span>${v.votos != null ? v.votos.toLocaleString('pt-BR') + ' votos (2024)' : 'votos a levantar'}</span><span>${esc(v.sit ? SIT[v.sit] : v.tipo)}</span>${v.data ? `<span>enviado ${esc(v.data.split('-').reverse().join('/'))}</span>` : ''}`
    : '<span style="color:#F5C518">sem lead na base</span>';
  return `<div class="card" style="padding:16px 18px;display:flex;flex-direction:column;gap:8px">
    <div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-start"><b style="font-size:15px;line-height:1.25">${esc(v.nome)}</b><span style="font:700 11px system-ui;background:${tag[1]};color:${tag[2]};padding:4px 9px;border-radius:99px;white-space:nowrap">${tag[0]}</span></div>
    <div style="font-size:13px;color:var(--apagado);display:flex;flex-wrap:wrap;gap:4px 12px">${info}</div>
    ${wa || pdf ? `<div style="display:flex;flex-wrap:wrap;gap:8px">${wa}${pdf}</div>` : ''}</div>`;
};
T.dossies = 'Dossiês enviados';
V.dossies = () => {
  if (E === null) { carrega(); return '<div class="card" style="padding:24px">Carregando dossiês…</div>'; }
  if (erro) return `<div class="card" style="padding:24px">${esc(erro)}</div>`;
  const q = norm(busca).trim().split(/\s+/).filter(Boolean), ok = v => q.every(t => v._q.includes(t));
  const F = E.filter(v => ok(v) && (!fPdf || (fPdf === 'com' ? v.pdf : fPdf === 'sem' ? !v.pdf : !v.lead))).sort((a, b) => a.nome.localeCompare(b.nome, 'pt'));
  const com = E.filter(v => v.pdf).length, PF = P.filter(ok);
  const sel = `<select data-de="pdf" style="background:var(--card,#141414);color:inherit;border:1px solid rgba(255,255,255,.12);border-radius:12px;padding:9px 12px;font:inherit;font-size:14px;flex:1 1 150px;min-width:0;max-width:100%">${[['', 'Todos'], ['com', 'Com PDF no repo'], ['sem', 'Sem PDF'], ['lead', 'Sem lead na base']].map(o => `<option value="${o[0]}"${o[0] === fPdf ? ' selected' : ''}>${o[1]}</option>`).join('')}</select>`;
  return `<div class="grade g4">${kpi('Dossiês enviados', E.length, E.filter(v => v.lead).length + ' com lead na base')}${kpi('Com PDF no repo', com, 'abre aqui, com login')}${kpi('Sem PDF', E.length - com, 'feitos fora, falta subir')}${kpi('Pendentes', P.length, 'ainda não enviados')}</div>
  <div class="card" style="padding:14px 16px;margin-top:14px;display:flex;flex-wrap:wrap;gap:10px;align-items:center">
    <input data-de="busca" value="${esc(busca)}" placeholder="Buscar nome ou cidade" style="flex:1 1 260px;min-width:0;background:transparent;color:inherit;border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:10px 14px;font:inherit;font-size:15px">
    ${sel}<span style="font-size:13px;color:var(--apagado)">${F.length} de ${E.length}</span></div>
  <div class="grade g3" style="margin-top:14px;gap:12px">${F.map(v => cartao(v)).join('') || '<div class="card" style="padding:24px">Nada encontrado com essa busca.</div>'}</div>
  <h3 style="margin:28px 0 12px;font-size:17px">Pendentes <span style="color:var(--apagado);font-weight:400;font-size:14px">· ${P.length} ainda sem dossiê enviado</span></h3>
  <div class="grade g3" style="gap:12px">${PF.map(v => cartao(v, true)).join('') || '<div class="card" style="padding:24px">Nenhum pendente nessa busca.</div>'}</div>`;
};
const refoca = () => { const i = document.querySelector('[data-de="busca"]'); if (i) { i.focus(); i.setSelectionRange(i.value.length, i.value.length); } };
document.addEventListener('input', e => { const t = e.target.closest && e.target.closest('[data-de="busca"]'); if (!t) return; busca = t.value; render(); refoca(); });
document.addEventListener('change', e => { const t = e.target.closest && e.target.closest('select[data-de]'); if (!t) return; fPdf = t.value; render(); });
})();
