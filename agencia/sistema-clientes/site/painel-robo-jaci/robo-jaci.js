/* Aba "Robô WhatsApp" do painel da Dra. Jaci (conta Lindson, 28/11/2026). Lê /api/sdr-jaci (fila própria, separada do VIRTÙ):
   status do robô, números, fila, enviados, respostas, conversas com a equipe, opt-outs e a REVISÃO MANUAL (a Jaci libera ou exclui). */
(function () {
  const V = window.__V, T = window.__T; if (!V || !T || V.robo) return;
  const API = '/api/sdr-jaci';
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const ICO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 20l1.3-3.9A8 8 0 1 1 8 19z"/><path d="M9 10h.01M12 10h.01M15 10h.01"/></svg>';
  const menu = document.getElementById('menu');
  if (menu && !menu.querySelector('a[data-v="robo"]')) {
    const a = document.createElement('a'); a.href = '#robo'; a.dataset.v = 'robo'; a.innerHTML = ICO + 'Robô WhatsApp';
    const f = menu.querySelector('a[data-v="funil"]'); if (f) f.parentNode.insertBefore(a, f); else (menu.querySelector('.grupo') || menu).appendChild(a);
  }
  const st = document.createElement('style');
  st.textContent = `.rb-num{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:12px;margin:0 0 22px}
.rb-num div{border:1px solid var(--linha);border-radius:14px;padding:14px 16px;background:var(--painel)}.rb-num b{display:block;font:600 28px/1 var(--f-titulo);font-variant-numeric:tabular-nums}
.rb-num span{font:500 10px var(--f-dado);letter-spacing:.18em;text-transform:uppercase;color:var(--apagado)}
.rb-est{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;margin:0 0 18px;font-size:14px}.rb-est i{width:9px;height:9px;border-radius:50%;display:inline-block;margin-right:6px;background:var(--apagado)}
.rb-est i.on{background:var(--ok)}.rb-sec{margin:26px 0 10px;font:600 20px var(--f-titulo)}.rb-tab{width:100%;border-collapse:collapse;font-size:14px}
.rb-tab td,.rb-tab th{padding:9px 8px;border-bottom:1px solid var(--linha);text-align:left;vertical-align:top}.rb-tab th{font:500 10px var(--f-dado);letter-spacing:.16em;text-transform:uppercase;color:var(--apagado)}
.rb-b{border:1px solid var(--linha);background:transparent;color:inherit;border-radius:99px;padding:6px 12px;font:inherit;font-size:13px;cursor:pointer;margin:0 4px 4px 0}.rb-b:hover{border-color:currentColor}
.rb-filtros{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 10px}.rb-filtros .rb-b[aria-pressed="true"]{background:var(--texto);color:var(--fundo)}
.rb-wrap{overflow-x:auto}.rb-nota{font-size:13px;color:var(--apagado);max-width:70ch;line-height:1.55}`;
  document.head.appendChild(st);
  const ET = { fila: 'Na fila', reservado: 'Enviando', revisao: 'Revisão', enviado: 'Enviado', respondeu: 'Respondeu', agendar: 'Quer agendar', humano: 'Com a equipe', perdido: 'Sem resposta (D+9)', optout: 'Pediu para parar', menor: 'Menor (parado)', semwa: 'Sem WhatsApp', excluido: 'Excluído' };
  let D = null, erro = '', FILTRO = 'conversas', carregando = false;
  async function carrega() {
    if (carregando) return; carregando = true;
    try { const r = await fetch(API, { credentials: 'same-origin' }); const j = await r.json(); if (!r.ok) throw new Error(j.erro || r.status); D = j; erro = ''; }
    catch (e) { erro = 'Não consegui ler o robô agora (' + e.message + ').'; }
    carregando = false; if ((location.hash || '').slice(1) === 'robo' && window.__render) window.__render();
  }
  async function acao(corpo) {
    const r = await fetch(API, { method: 'POST', credentials: 'same-origin', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corpo) });
    const j = await r.json().catch(() => ({})); if (!r.ok) alert(j.erro || 'Não deu certo.'); await carrega();
  }
  const quando = s => s ? new Date(s).toLocaleString('pt-BR', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' }) : '';
  const GRUPOS = { conversas: ['respondeu', 'agendar', 'humano'], revisao: ['revisao'], fila: ['fila', 'reservado'], enviados: ['enviado', 'perdido'], parados: ['optout', 'menor', 'semwa', 'excluido'], parceiros: null, grupo: null };
  V.robo = () => {
    if (!D) { if (!carregando) carrega(); return `<p class="rb-nota">${erro ? esc(erro) : 'Carregando o robô…'}</p>`; }
    const c = D.contadores, R = D.robo || {}, vivo = R.visto && Date.now() - Date.parse(R.visto) < 15 * 60e3;
    const lista = D.leads.filter(x => FILTRO === 'parceiros' ? (x.segmento === 'parceiros' || x.tipo === 'negocio') : FILTRO === 'grupo' ? x.origem === 'grupo' : GRUPOS[FILTRO].includes(x.etapa)).slice().reverse().slice(0, 300);
    return `<div class="rb-est"><span><i class="${vivo && !R.pausado ? 'on' : ''}"></i>${R.pausado ? 'Pausado' : vivo ? esc(R.estado || 'Ligado') : 'Desligado (abra o Robô Jaci no PC)'}</span>
<span>Hoje: ${c.hoje}/${R.limite || 20}</span><span>Último sinal: ${quando(R.visto) || 'nunca'}</span>
<button class="rb-b" data-rb="${R.pausado ? 'retomar' : 'pausar'}">${R.pausado ? 'Retomar envios' : 'Pausar envios'}</button><button class="rb-b" data-rb="atualizar">Atualizar</button></div>
<div class="rb-num"><div><b>${c.fila}</b><span>Na fila</span></div><div><b>${c.enviados}</b><span>Enviados</span></div><div><b>${c.respostas}</b><span>Respostas</span></div>
<div><b>${c.agendar}</b><span>Querem agendar</span></div><div><b>${c.humano}</b><span>Com a equipe</span></div><div><b>${c.revisao}</b><span>Para revisar</span></div><div><b>${c.optout}</b><span>Pediram p/ parar</span></div></div>
<div class="rb-filtros">${Object.keys(GRUPOS).map(k => `<button class="rb-b" data-rbf="${k}" aria-pressed="${k === FILTRO}">${{ conversas: 'Conversas', revisao: 'Revisão manual', fila: 'Fila', enviados: 'Enviados', parados: 'Opt-out e parados', parceiros: 'Negócios (' + (c.parceiros || 0) + ')', grupo: 'Grupo da clínica (' + (c.grupo || 0) + ')' }[k]}</button>`).join('')}</div>
${FILTRO === 'parceiros' ? '<p class="rb-nota">Negócios de Zé Doca, Araguanã e Gov. Newton Bello (salões, lojas, academias, fotógrafos, farmácias, óticas) que recebem a apresentação da clínica com convite para avaliação. Número comercial publicado pelo próprio negócio, com a fonte guardada.</p>' : ''}
${FILTRO === 'revisao' ? '<p class="rb-nota">Contatos que o robô não pôde confirmar (nome que serve para os dois sexos, nome fora da lista ou cidade não informada). Libere só quem for mulher e da região; o robô nunca adivinha.</p>' : ''}
${FILTRO === 'conversas' ? '<p class="rb-nota">"Quer agendar" e "Com a equipe" esperam alguém da clínica responder no WhatsApp (o robô já parou nessas conversas). Preço, queixa de saúde e irritação sempre vêm para cá.</p>' : ''}
<div class="rb-wrap"><table class="rb-tab"><thead><tr><th>Nome</th><th>WhatsApp</th><th>Situação</th><th>Detalhe</th><th></th></tr></thead><tbody>
${lista.map(x => `<tr><td>${esc(x.nome)}</td><td><a href="https://wa.me/${esc(x.wa)}" target="_blank" rel="noopener">${esc(x.wa.slice(2))}</a></td><td>${ET[x.etapa] || esc(x.etapa)}</td>
<td>${esc(x.agendar ? 'Prefere ' + [x.agendar.dia, x.agendar.periodo].filter(Boolean).join(', ') : (x.segmento === 'parceiros' || x.tipo === 'negocio' ? 'Negócio · ' + (x.categoria || x.nicho || '') + ' · ' + (x.cidade || '') : x.origem === 'grupo' ? 'Grupo da clínica · ' : '') + (x.motivo || x.cidade || ''))}${x.enviadoEm ? '<br><small>enviado ' + quando(x.enviadoEm) + '</small>' : ''}</td>
<td>${x.etapa === 'revisao' ? `<button class="rb-b" data-rba="liberar" data-id="${esc(x.id)}">Liberar</button><button class="rb-b" data-rba="excluir" data-id="${esc(x.id)}">Excluir</button>` : ['humano', 'agendar'].includes(x.etapa) ? `<button class="rb-b" data-rba="devolver" data-id="${esc(x.id)}">Devolver ao robô</button>` : ''}</td></tr>`).join('') || '<tr><td colspan="5">Nada aqui por enquanto.</td></tr>'}
</tbody></table></div>`;
  };
  T.robo = 'Robô WhatsApp';
  const pos = window.__pos;
  window.__pos = view => {
    if (pos) pos(view); if (view !== 'robo') return;
    document.querySelectorAll('[data-rb]').forEach(b => b.onclick = () => b.dataset.rb === 'atualizar' ? carrega() : acao({ acao: b.dataset.rb }));
    document.querySelectorAll('[data-rbf]').forEach(b => b.onclick = () => { FILTRO = b.dataset.rbf; window.__render(); });
    document.querySelectorAll('[data-rba]').forEach(b => b.onclick = () => acao({ acao: b.dataset.rba, id: b.dataset.id }));
  };
  if ((location.hash || '').slice(1) === 'robo' && window.__render) window.__render();
})();
