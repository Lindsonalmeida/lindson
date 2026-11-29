// Aba "Vereadores" do painel do ADMINISTRADOR (pedido do Lindson, 29/11/2026: "organize com dados da cidade que são vereadores,
// e coloque uma aba de pesquisa no painel, pra eu procurar quando eu quiser"). Dados só por /api/vereadores (admin logado).
// Busca instantânea (nome, @, cidade, UF, partido, status) + filtros UF/cidade/status, lista agrupada por "Cidade/UF".
// Injetado por painel-vereadores/injetar_vereadores.py (montar-site.py). Entra depois do admin-sistema.js.
(() => {
const V = window.__V, T = window.__T;
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const render = () => window.__render && window.__render(), toast = t => window.__toast && window.__toast(t);
const ST = { fila: ['Na fila', '#2a2a2a', '#F5F3EE'], enviado: ['Enviado', '#3a3320', '#F5C518'], respondeu: ['Respondeu', '#1f3a2a', '#9BE3B5'], quer_dossie: ['Quer dossiê', '#F5C518', '#0A0A0A'], dossie_pronto: ['Dossiê pronto', '#9BE3B5', '#0A0A0A'] };
const norm = s => String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
let L = null, CID = {}, erro = '', busca = '', fUF = '', fCid = '', fSt = '', fTipo = 'mais', abertas = {}, pend = false;
// (Lindson, 29/11/2026: "traga somente vereadores, depois suplentes, os 3 mais votados de cada cidade primeiro") votos e situação = TSE 2024.
const TR = { 'Em mandato': 0, 'Suplente': 1 }, tr = v => TR[v.tipo] ?? 2;
const SIT = { eleito_qp: 'Eleito por QP', eleito_media: 'Eleito por média', suplente: 'Suplente', nao_eleito: 'Não eleito' };
const TIPOS = [['eleitos', 'Só eleitos'], ['mais', 'Eleitos + suplentes'], ['todos', 'Todos']];
async function carrega() {
  if (pend) return; pend = true;
  try { const r = await fetch('/api/vereadores', { credentials: 'same-origin' }); if (!r.ok) throw r.status; const j = await r.json(); L = j.vereadores || []; CID = j.cidades || {}; L.forEach(v => v._q = norm([v.nome, v.ig, '@' + v.ig, v.cidade, v.uf, v.cidade + '/' + v.uf, v.partido, ST[v.status][0], v.tipo].join(' '))); }
  catch (e) { erro = e === 401 ? 'Entre como administrador para ver os vereadores.' : 'Não carregou. Confira a conexão.'; L = []; }
  pend = false; render();
}
const kpi = (r, v, nota) => `<div class="card kpi"><div class="rot">${r}</div><div class="val">${v}</div><div class="var up"><span>${nota || ''}</span></div></div>`;
const sel = (id, val, ops, todos) => `<select data-vr="${id}" style="background:var(--card,#141414);color:inherit;border:1px solid rgba(255,255,255,.12);border-radius:12px;padding:9px 12px;font:inherit;font-size:14px;flex:1 1 150px;min-width:0;max-width:100%">${todos ? `<option value="">${todos}</option>` : ''}${ops.map(o => `<option value="${esc(o[0])}"${o[0] === val ? ' selected' : ''}>${esc(o[1])}</option>`).join('')}</select>`;
const pill = s => { const [t, bg, fg] = ST[s]; return `<span style="font:700 11px system-ui;background:${bg};color:${fg};padding:4px 9px;border-radius:99px;white-space:nowrap">${t}</span>`; };
const cartao = v => {
  const wa = v.wa ? `<a class="btn" style="padding:6px 12px;font-size:13px" href="https://wa.me/${esc(v.wa)}" target="_blank" rel="noopener">WhatsApp</a>` : '';
  const ig = v.ig ? `<a href="https://instagram.com/${esc(v.ig)}" target="_blank" rel="noopener" style="color:var(--amarelo,#F5C518)">@${esc(v.ig)}</a>` : '<span style="color:var(--apagado)">sem @</span>';
  const ds = v.dossie ? `<a class="btn am" style="padding:6px 12px;font-size:13px" href="${esc(v.dossie)}" target="_blank" rel="noopener">Dossiê PDF</a>` : '';
  const pr = v.prompt ? `<button class="btn" style="padding:6px 12px;font-size:13px" data-vr-prompt="${esc(v.prompt)}">Copiar prompt</button>` : '';
  return `<div class="card" style="padding:16px 18px;display:flex;flex-direction:column;gap:8px">
    <div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-start"><b style="font-size:15px;line-height:1.25">${esc(v.nome)}</b><span style="display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end">${v.top3 ? '<span style="font:800 11px system-ui;background:#F5C518;color:#0A0A0A;padding:4px 9px;border-radius:99px;white-space:nowrap">Top 3</span>' : ''}${pill(v.status)}</span></div>
    <div style="font-size:13px;color:var(--apagado);display:flex;flex-wrap:wrap;gap:4px 12px"><span>${esc(v.partido || 'partido a levantar')}</span><span>${v.votos != null ? v.votos.toLocaleString('pt-BR') + ' votos (2024)' : 'votos a levantar'}</span><span>${esc(v.sit ? SIT[v.sit] : v.tipo)}</span>${v.pos ? `<span>${v.pos}º na cidade (TSE)</span>` : ''}${v.sdr ? `<span>${esc(v.sdr)}</span>` : ''}</div>
    <div style="font-size:14px">${ig}</div>
    ${wa || ds || pr ? `<div style="display:flex;flex-wrap:wrap;gap:8px">${wa}${ds}${pr}</div>` : ''}</div>`;
};
T.vereadores = 'Vereadores';
V.vereadores = () => {
  if (L === null) { carrega(); return '<div class="card" style="padding:24px">Carregando vereadores…</div>'; }
  if (erro) return `<div class="card" style="padding:24px">${esc(erro)}</div>`;
  const q = norm(busca).trim().split(/\s+/).filter(Boolean);
  const F = L.filter(v => (fTipo === 'todos' || tr(v) < (fTipo === 'eleitos' ? 1 : 2)) && (!fUF || v.uf === fUF) && (!fCid || v.cidade + '/' + v.uf === fCid) && (!fSt || v.status === fSt) && q.every(t => v._q.includes(t.replace(/^@/, ''))));
  const ufs = [...new Set(L.map(v => v.uf))].filter(Boolean).sort().map(u => [u, u]);
  const cids = [...new Set(L.filter(v => !fUF || v.uf === fUF).map(v => v.cidade + '/' + v.uf))].sort((a, b) => a.localeCompare(b, 'pt')).map(c => [c, c]);
  const g = {}; F.forEach(v => (g[v.cidade + '/' + v.uf] = g[v.cidade + '/' + v.uf] || []).push(v));
  const ne = c => g[c].filter(v => tr(v) === 0).length;
  const ordem = Object.keys(g).sort((a, b) => ne(b) - ne(a) || g[b].length - g[a].length || a.localeCompare(b, 'pt'));
  const aberto = c => abertas[c] ?? (q.length > 0 || fCid || ordem.length <= 3);
  const bloco = c => { const d = CID[c] || {}, its = g[c].sort((a, b) => tr(a) - tr(b) || (b.votos || 0) - (a.votos || 0));
    return `<div class="card" style="padding:0;overflow:hidden"><button data-vr-cid="${esc(c)}" style="all:unset;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:12px;width:100%;box-sizing:border-box;padding:16px 20px">
      <span><b style="font-size:17px">${esc(c)}</b><br><span style="font-size:12px;color:var(--apagado)">População (IBGE 2022): ${d.pop ? Number(d.pop).toLocaleString('pt-BR') : 'a levantar'} · Cadeiras na câmara: ${d.cadeiras || (its.find(v => v.vagas) || {}).vagas || 'a levantar'} · Eleitos na base: ${ne(c)}</span></span>
      <span style="display:flex;align-items:center;gap:10px"><span style="font:800 22px system-ui;color:var(--amarelo,#F5C518)">${its.length}</span><span style="font-size:18px;opacity:.6">${aberto(c) ? '−' : '+'}</span></span></button>
      ${aberto(c) ? `<div class="grade g3" style="padding:0 16px 16px;gap:12px">${its.map(cartao).join('')}</div>` : ''}</div>`; };
  const n = s => L.filter(v => v.status === s).length;
  return `<div class="grade g4">${kpi('Vereadores na base', L.length, new Set(L.map(v => v.cidade + v.uf)).size + ' cidades')}${kpi('Enviados', n('enviado') + n('respondeu') + n('quer_dossie') + n('dossie_pronto'), 'mensagem saiu')}${kpi('Responderam', n('respondeu') + n('quer_dossie'), n('quer_dossie') + ' querem dossiê')}${kpi('Dossiês prontos', n('dossie_pronto'), 'com PDF ou pedido pronto')}</div>
  <div class="card" style="padding:14px 16px;margin-top:14px;display:flex;flex-wrap:wrap;gap:10px;align-items:center">
    <input data-vr="busca" value="${esc(busca)}" placeholder="Buscar nome, @, cidade, UF, partido ou status" style="flex:1 1 260px;min-width:0;background:transparent;color:inherit;border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:10px 14px;font:inherit;font-size:15px">
    ${sel('uf', fUF, ufs, 'Todas as UFs')}${sel('cid', fCid, cids, 'Todas as cidades')}${sel('st', fSt, Object.keys(ST).map(k => [k, ST[k][0]]), 'Todos os status')}${sel('tipo', fTipo, TIPOS, '')}
    <span style="font-size:13px;color:var(--apagado)">${F.length} de ${L.length}</span></div>
  <div style="display:flex;flex-direction:column;gap:12px;margin-top:14px">${ordem.map(bloco).join('') || '<div class="card" style="padding:24px">Nada encontrado com essa busca.</div>'}</div>`;
};
const refoca = () => { const i = document.querySelector('[data-vr="busca"]'); if (i) { i.focus(); i.setSelectionRange(i.value.length, i.value.length); } };
document.addEventListener('input', e => { const t = e.target.closest && e.target.closest('[data-vr="busca"]'); if (!t) return; busca = t.value; render(); refoca(); });
document.addEventListener('change', e => { const t = e.target.closest && e.target.closest('select[data-vr]'); if (!t) return; const k = t.dataset.vr;
  if (k === 'uf') { fUF = t.value; fCid = ''; } else if (k === 'cid') fCid = t.value; else if (k === 'tipo') fTipo = t.value || 'mais'; else fSt = t.value; render(); });
document.addEventListener('click', async e => {
  const c = e.target.closest && e.target.closest('[data-vr-cid]'); if (c) { const k = c.dataset.vrCid; abertas[k] = !(abertas[k] ?? false) ; render(); return; }
  const p = e.target.closest && e.target.closest('[data-vr-prompt]'); if (!p) return;
  try { const r = await fetch('/api/vereadores?prompt=' + encodeURIComponent(p.dataset.vrPrompt)); const j = await r.json(); await navigator.clipboard.writeText(j.texto); toast('Prompt copiado'); } catch (err) { toast('Não copiou. Tente de novo.'); }
});
})();
