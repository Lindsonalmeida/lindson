# Gerador do rebranding S&S Advogados Associados v1 (conta Leandro, 30/12/2026).
# Saída: manual.html (PDF 16:9, 11 p.) e pecas.html (3 posts 1080x1350, 5 capas de destaque, avatar).
# Composições copiadas (ver TEMPLATE.md): Pinheiro Neto (letra/símbolo gigante cortado na borda como grafismo),
# A&O Shearman (serifa editorial grande + rótulo pequeno + 1 acento), Hengeler Mueller (símbolo translúcido
# gigante ao fundo, "arquitetura" da marca). Regras OAB (Prov. 205/2021): sem promessa, sem preço, sem mercantilização.
from logo import svg_sym,svg_hor,svg_ver,svg_assin,M,N,MF,PD,LT
def sym(o,c,w): return svg_sym(o,c,w)
def hor(o,c,w): return svg_hor(o,c,w)
CSS=f'''@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Inter:wght@300;400;500;600&display=swap');
*{{margin:0;padding:0;box-sizing:border-box}} body{{background:#444;font-family:Inter}}
.pg{{width:1920px;height:1080px;position:relative;overflow:hidden;background:{MF};color:{M};page-break-after:always}}
.dk{{background:{M};color:{MF}}} .lab{{font-family:Inter;font-weight:500;font-size:19px;letter-spacing:.24em;text-transform:uppercase}}
.ser{{font-family:'Cormorant Garamond';font-weight:500;line-height:.98}} .ser i{{color:{LT}}}
.hd{{position:absolute;top:60px;left:96px;right:96px;display:flex;justify-content:space-between;opacity:.7}}
.ft{{position:absolute;bottom:52px;left:96px;right:96px;display:flex;justify-content:space-between;opacity:.5}}
.grain:after{{content:"";position:absolute;inset:0;pointer-events:none;opacity:.06;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='3'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)'/%3E%3C/svg%3E")}}
p.t{{font-size:27px;line-height:1.55;font-weight:300}}
.f{{width:1080px;height:1350px;position:relative;overflow:hidden;margin:20px}}
.ghost{{position:absolute;opacity:.07}}
'''
def page(n,tit,body,dk=False):
  return f'<section class="pg grain {"dk" if dk else ""}" id="m{n:02d}"><div class="hd lab"><span>S&amp;S · Manual de marca</span><span>{n:02d} · {tit}</span></div>{body}<div class="ft lab"><span>São Luís · MA</span><span>Rebranding v1 · 12.2026</span></div></section>'
P=[]
# 01 capa: símbolo gigante cortado na borda (Pinheiro Neto)
P.append(page(1,'Capa',f'''<div style="position:absolute;right:-260px;top:-120px;opacity:.10">{sym('A',MF,1320)}</div>
<div style="position:absolute;left:96px;top:300px">{svg_ver('A',MF,520)}</div>
<div style="position:absolute;left:760px;top:420px;width:820px"><div class="ser" style="font-size:118px">Dois pilares.<br><i>Um nexo.</i></div><div class="lab" style="margin-top:44px;opacity:.75">Manual de marca · Rebranding 2027</div></div>''',True))
# 02 persona e posicionamento
P.append(page(2,'Para quem e por quê',f'''<div style="position:absolute;left:96px;top:190px;width:860px"><div class="lab" style="color:{LT}">Posicionamento</div>
<div class="ser" style="font-size:96px;margin:28px 0 40px">Advocacia que começa <i>antes do problema.</i></div>
<p class="t">O S&amp;S atende pessoas e empresas em São Luís com um método: primeiro orientar e prevenir, e só quando preciso, litigar. A marca troca a coluna de clipart por um símbolo próprio: dois pilares (os sócios) unidos pela verga (o nexo, <i>Nexus Juris</i>).</p></div>
<div style="position:absolute;right:96px;top:190px;width:760px;background:{M};color:{MF};padding:56px 60px"><div class="lab" style="color:{LT}">Persona</div>
<div class="ser" style="font-size:52px;margin:22px 0 26px">Marcos, 44, dono de empresa em São Luís</div>
<ul style="font-size:23px;line-height:1.6;font-weight:300;list-style:none">
<li>— 30 a 55 anos: empresário, profissional liberal ou família com patrimônio.</li>
<li>— Rotina corrida; resolve tudo pelo WhatsApp e chega por indicação.</li>
<li>— Dor: contrato mal feito, sócio, trabalhista, herança. Medo de surpresa.</li>
<li>— Valoriza clareza sem juridiquês, retorno rápido e discrição.</li>
<li>— Confia em escritório organizado e sóbrio, não em advogado "vendedor".</li></ul></div>'''))
# 03 logo A x B
cmp=''.join(f'''<div style="flex:1;background:{bg};color:{fg};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:46px;position:relative"><div class="lab" style="position:absolute;top:36px;left:40px;font-size:16px">{t}</div>{sym(o,fg,230)}{hor(o,fg,520)}<p style="width:600px;text-align:center;font-size:22px;line-height:1.5;opacity:.8">{d}</p></div>''' for o,t,d,bg,fg in [('A','Caminho A · Pilares (recomendado)','Guarda a ideia da coluna, mas autoral: dois pilares, um para cada sócio, unidos pela verga, o nexo. Lê bem em 16 px e vira grafismo, moldura e padrão.',M,MF),('B','Caminho B · Monograma','S&amp;S em serifa clássica com o "e comercial" itálico, dentro de um anel fino. Elegante como selo, mas perde a história do pilar e do nexo.',MF,M)])
P.append(page(3,'Logo · 2 caminhos',f'<div style="position:absolute;inset:140px 96px 120px;display:flex">{cmp}</div>'))
# 04 construção e proteção
grid=''.join(f'<line x1="{i*10}" y1="0" x2="{i*10}" y2="100" stroke="{LT}" stroke-width=".25"/><line x1="0" y1="{i*10}" x2="100" y2="{i*10}" stroke="{LT}" stroke-width=".25"/>' for i in range(11))
cons=f'<svg viewBox="0 0 100 100" width="600" height="600"><rect width="100" height="100" fill="{M}"/>{grid}'+svg_sym('A',MF).split('100">',1)[1].replace('</svg>','')+f'<g font-family="Inter" font-size="2.6" fill="{LT}"><text x="15" y="12">verga = nexo</text><text x="23" y="96">base 4</text><text x="44" y="60">vão 16</text></g></svg>'
P.append(page(4,'Construção e área de proteção',f'''<div style="position:absolute;left:96px;top:190px">{cons}</div>
<div style="position:absolute;left:780px;top:190px;width:1040px"><div class="lab" style="color:{LT}">Grade de 10 × 10</div><p class="t" style="margin:18px 0 50px">Retas e proporções inteiras: verga 72 × 9, pilares 20 × 49 com canelura de 3, capitel de 26, base 72 × 4. Nada de curva decorativa: firmeza.</p>
<div style="background:#fff;height:420px;position:relative;display:flex;align-items:center;justify-content:center"><div style="outline:2px dashed {LT};outline-offset:56px">{hor('A',M,560)}</div>
<div class="lab" style="position:absolute;bottom:20px;left:24px;font-size:14px;color:{LT}">Área de proteção = altura do capitel × 2 (x) em todos os lados · mínimo: símbolo 16 px, logo 120 px</div></div></div>'''))
# 05 variações
V=f'''<div style="position:absolute;inset:150px 96px 120px;display:grid;grid-template-columns:1.3fr 1fr 1fr;grid-template-rows:1fr 1fr;gap:22px">
<div style="grid-row:span 2;background:{M};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px">{svg_ver('A',MF,420)}<div class="lab" style="color:{MF};opacity:.6;font-size:14px">Vertical · branca</div></div>
<div style="background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px">{hor('A',M,400)}<div class="lab" style="font-size:14px;opacity:.6">Horizontal · cor</div></div>
<div style="background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px">{hor('A','#0A0A0A',400)}<div class="lab" style="font-size:14px;opacity:.6">Preta · carimbo e fax</div></div>
<div style="background:#E6E1D8;display:flex;align-items:center;justify-content:center;gap:40px"><img src="logo/ss-opcaoA-avatar.svg" width="200"><img src="logo/ss-opcaoA-avatar.svg" width="110"><div class="lab" style="font-size:14px;opacity:.6;width:150px">Avatar · 200 e 110 px</div></div>
<div style="background:{N};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px">{svg_assin(LT,330)}<div class="lab" style="color:{MF};font-size:14px;opacity:.6">Assinatura-conceito · só em fechos</div></div></div>'''
P.append(page(5,'Variações',V))
# 06 cores
cores=[('Marinho S&S',M,60,MF,'Base · fundo e logo'),('Marfim','#F2EFE9',25,M,'Respiro e papel'),('Noite',N,10,MF,'Profundidade'),('Latão',LT,5,M,'Só detalhe')]
cb=''.join(f'<div style="flex:{w};background:{c};color:{tc};padding:34px;display:flex;flex-direction:column;justify-content:flex-end;border:1px solid rgba(0,0,0,.08)"><div class="ser" style="font-size:50px">{n}</div><div style="font-size:18px;margin-top:10px;letter-spacing:.08em">{c} · {w}%<br>{d}</div></div>' for n,c,w,tc,d in cores)
P.append(page(6,'Cores',f'<div class="ser" style="position:absolute;left:96px;top:170px;font-size:88px">O azul fica. <i>Fica mais profundo.</i></div><p class="t" style="position:absolute;left:96px;top:290px;width:1300px;opacity:.8">O marinho chapado (#00205B aprox.) virou um marinho com tinta de nanquim, mais sério e menos "padrão de prefeitura". Cinza-azulado {PD} só em texto de apoio.</p><div style="position:absolute;left:96px;right:96px;top:420px;bottom:120px;display:flex">{cb}</div>'))
# 07 tipografia
P.append(page(7,'Tipografia',f'''<div style="position:absolute;left:96px;top:180px;width:860px"><div class="lab" style="color:{LT}">Títulos · Cormorant Garamond 500</div><div class="ser" style="font-size:240px;margin:10px 0">Aa</div><div class="ser" style="font-size:58px">Direito explicado com calma.<br><i>Itálico em latão para a palavra que importa.</i></div></div>
<div style="position:absolute;left:1020px;top:180px;right:96px"><div class="lab" style="color:{LT}">Texto e rótulos · Inter 300 / 500</div><div style="font-size:160px;font-weight:300;margin:24px 0">Aa</div><p class="t">Texto corrido em Inter Light, frases curtas, sem juridiquês. Rótulos em Inter Medium, caixa alta e espaçamento largo.</p><div class="lab" style="margin-top:44px;font-size:24px">Consultivo · Preventivo · Contencioso</div>
<p style="margin-top:44px;font-size:20px;opacity:.6">Duas famílias, Google Fonts. Fim das três letras brigando do logo antigo.</p></div>'''))
# 08 papelaria
cart_f=f'<div style="width:510px;height:300px;background:{M};display:flex;align-items:center;justify-content:center;box-shadow:0 30px 60px rgba(0,0,0,.35);position:relative;overflow:hidden"><div style="position:absolute;right:-70px;bottom:-90px;opacity:.10">{sym("A",MF,220)}</div>{hor("A",MF,330)}</div>'
cart_v=f'<div style="width:510px;height:300px;background:{MF};padding:40px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 30px 60px rgba(0,0,0,.25);border-top:6px solid {LT}"><div><div class="ser" style="font-size:38px">Nome do Advogado</div><div style="font-size:15px;letter-spacing:.16em;margin-top:8px;color:{PD}">SÓCIO · OAB/MA 00.000</div></div><div style="font-size:15px;line-height:1.7">@ss.advogados_<br>São Luís · MA</div></div>'
timb=f'<div style="width:400px;height:566px;background:#fff;box-shadow:0 30px 60px rgba(0,0,0,.3);padding:40px;position:relative"><div style="display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid {LT};padding-bottom:18px">{hor("A",M,190)}<span style="font-size:9px;letter-spacing:.2em;color:{PD}">SÃO LUÍS · MA</span></div>'+''.join(f'<div style="height:6px;background:#e9e7e2;margin:16px 0 0;width:{w}%"></div>' for w in [60,100,95,100,88,100,70,0,100,92,100,64])+f'<div style="position:absolute;bottom:30px;left:40px;right:40px;display:flex;justify-content:space-between;font-size:9px;color:{PD}"><span>@ss.advogados_</span>{svg_assin(LT,80)}</div></div>'
mail=f'<div style="width:620px;background:#fff;box-shadow:0 30px 60px rgba(0,0,0,.25);padding:34px;font-size:17px"><div style="color:#888;font-size:14px;margin-bottom:22px">Atenciosamente,</div><div style="display:flex;gap:26px;align-items:center"><img src="logo/ss-opcaoA-avatar.svg" width="90"><div style="border-left:2px solid {LT};padding-left:24px"><div class="ser" style="font-size:30px;color:{M}">Nome do Advogado</div><div style="letter-spacing:.14em;font-size:12px;color:{PD};margin:6px 0 10px">SÓCIO · OAB/MA 00.000</div><div style="font-size:14px;color:{M}">S&amp;S Advogados Associados · @ss.advogados_</div></div></div></div>'
P.append(page(8,'Papelaria',f'''<div style="position:absolute;inset:140px 96px 150px;display:grid;grid-template-columns:1.25fr 1fr;grid-template-rows:100%;gap:22px">
<div style="background:#D9D4CA;position:relative"><div class="lab" style="position:absolute;top:26px;left:30px;font-size:14px">Cartão de visita · frente e verso</div><div style="position:absolute;left:60px;top:120px;transform:rotate(-5deg)">{cart_v}</div><div style="position:absolute;left:330px;top:370px;transform:rotate(4deg)">{cart_f}</div></div>
<div style="display:grid;grid-template-rows:1.4fr 1fr;gap:22px;min-height:0"><div style="background:{N};overflow:hidden;position:relative;display:flex;align-items:center;justify-content:center"><div class="lab" style="position:absolute;top:26px;left:30px;font-size:14px;color:{MF}">Papel timbrado A4</div><div style="transform:scale(.62);margin-top:30px">{timb}</div></div>
<div style="background:#E6E1D8;overflow:hidden;position:relative;display:flex;align-items:center;justify-content:center"><div class="lab" style="position:absolute;top:22px;left:30px;font-size:14px">Assinatura de e-mail</div><div style="transform:scale(.72);margin-top:30px">{mail}</div></div></div></div>
<div style="position:absolute;bottom:104px;left:96px;font-size:16px;opacity:.6">Nome e OAB ilustrativos</div>'''))
# 09 fachada + destaques
ICON={'Diligências':'<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>',
'Ação social':'<path d="M12 20s-7-4.3-7-9.5A3.8 3.8 0 0 1 12 8a3.8 3.8 0 0 1 7 2.5C19 15.7 12 20 12 20z"/>',
'Audiências':'<rect x="4" y="5" width="16" height="15" rx="1"/><path d="M4 10h16M9 3v4M15 3v4"/>',
'Atendimento':'<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/>',
'Equipe':'<circle cx="8.5" cy="8" r="3"/><circle cx="16" cy="8" r="3"/><path d="M3 20c0-3.3 2.5-5.5 5.5-5.5S14 16.7 14 20M13 15.2c.9-.5 1.9-.7 3-.7 3 0 5 2.2 5 5.5"/>'}
def capa(n,s=1,id_=''):
  return f'<div {id_} style="width:{240*s}px;text-align:center"><div style="width:{240*s}px;height:{240*s}px;border-radius:50%;background:{M};display:flex;align-items:center;justify-content:center;box-shadow:inset 0 0 0 {6*s}px {N},inset 0 0 0 {8*s}px {LT}"><svg viewBox="0 0 24 24" width="{96*s}" height="{96*s}" fill="none" stroke="{MF}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">{ICON[n]}</svg></div><div style="margin-top:{18*s}px;font-size:{22*s}px">{n}</div></div>'
placa=f'<div style="width:640px;height:300px;background:linear-gradient(115deg,#8a7348,#d3bd8c 35%,#9c8456 60%,#c9b27f);box-shadow:0 40px 70px rgba(0,0,0,.55),inset 0 0 0 2px rgba(255,255,255,.25);display:flex;align-items:center;justify-content:center;position:relative">{hor("A","#1d1a14",470)}'+''.join(f'<div style="position:absolute;width:12px;height:12px;border-radius:50%;background:#5c4b2c;{p}"></div>' for p in ['top:22px;left:22px','top:22px;right:22px','bottom:22px;left:22px','bottom:22px;right:22px'])+'</div>'
P.append(page(9,'Fachada e destaques do Instagram',f'''<div style="position:absolute;left:96px;top:140px;width:920px;bottom:110px;background:repeating-linear-gradient(90deg,#1b2333 0 118px,#151c2a 118px 120px);display:flex;align-items:center;justify-content:center;flex-direction:column;gap:30px;position:absolute;overflow:hidden"><div class="lab" style="position:absolute;top:26px;left:30px;font-size:14px;color:{MF}">Placa de fachada · latão escovado em parede ripada</div><div style="position:absolute;left:0;right:0;top:0;height:100%;background:radial-gradient(ellipse at 50% 30%,rgba(255,230,180,.22),transparent 60%)"></div>{placa}</div>
<div style="position:absolute;left:1060px;right:96px;top:140px;bottom:110px;background:#fff;padding:40px"><div class="lab" style="font-size:14px">Capas dos destaques · 5 nomes distintos</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:40px 20px;margin-top:60px;justify-items:center;color:{M}">{"".join(capa(n,.72) for n in ICON)}</div>
<p style="font-size:18px;line-height:1.5;margin-top:50px;color:{PD}">Mesma moldura (anel noite + fio latão), ícone de traço fino. Fim dos destaques todos iguais.</p></div>'''))
# 10 feed (miniaturas) + bio
P.append(page(10,'Novo feed e bio',f'''<div style="position:absolute;left:96px;top:150px;display:flex;gap:22px">{"".join(f'<img src="pecas/post0{i}.png" style="width:400px;height:500px;box-shadow:0 20px 40px rgba(0,0,0,.2)">' for i in (1,2,3))}</div>
<div style="position:absolute;left:1380px;right:96px;top:150px"><div class="lab" style="color:{LT}">Nova bio</div><div style="background:#fff;padding:30px;margin-top:20px;font-size:21px;line-height:1.6;box-shadow:0 20px 40px rgba(0,0,0,.12)"><b>S&amp;S Advogados Associados</b><br>Advocacia para pessoas e empresas.<br>Orientar e prevenir antes de litigar.<br>Consultivo · Preventivo · Contencioso<br>São Luís · online e presencial<br>↓ Fale com o escritório</div>
<p style="font-size:18px;margin-top:24px;opacity:.7;line-height:1.5">Sem preço, sem promessa de resultado (Prov. 205/2021 OAB). Posts 01 e 03: foto gerada no Gemini pelo prompt do PROMPTS-IMAGENS.md.</p></div>'''))
# 11 usos proibidos + fecho
ux=[(f'<div style="transform:scaleX(1.6)">{sym("A",M,110)}</div>','Distorcer'),(f'<div style="filter:drop-shadow(6px 6px 4px #c90)">{hor("A","#2e6bd8",300)}</div>','Cor fora da paleta ou sombra'),('<div style="font-size:64px">⚖️ 🔨</div>','Balança, martelo, coluna de clipart'),('<div style="font-size:24px;font-weight:700;text-align:center">GANHE SUA CAUSA!<br>R$ 99</div>','Promessa, preço ou grito (OAB)')]
P.append(page(11,'Usos proibidos',f'''<div class="ser" style="position:absolute;left:96px;top:170px;font-size:88px">O que o S&amp;S <i>não faz.</i></div>
<div style="position:absolute;left:96px;right:96px;top:360px;display:grid;grid-template-columns:repeat(4,1fr);gap:22px">'''+''.join(f'<div style="background:#fff;height:300px;display:flex;align-items:center;justify-content:center;position:relative">{x}<div style="position:absolute;bottom:-56px;left:0;font-size:22px">{t}</div><div style="position:absolute;top:14px;right:18px;color:#a33;font-size:28px">✕</div></div>' for x,t in ux)+f'''</div>
<div style="position:absolute;left:96px;right:96px;bottom:110px;height:200px;background:{M};color:{MF};display:flex;align-items:center;justify-content:space-between;padding:0 60px">{hor('A',MF,420)}<div class="ser" style="font-size:48px">Firmeza que <i>sustenta</i> decisões.</div></div>'''))
open('manual.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}@page{{size:1920px 1080px;margin:0}}</style></head><body>{"".join(P)}</body></html>')
# ---------- posts ----------
def foto(prompt,top='44%'):
  return f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 70% 25%,#3a4a66,#0d1830 55%,#060c18);"></div><div style="position:absolute;top:{top};left:0;right:0;text-align:center"><span style="border:1px dashed rgba(242,239,233,.45);padding:18px 26px;color:rgba(242,239,233,.7);font-size:18px;letter-spacing:.18em">FOTO IA · {prompt} (PROMPTS-IMAGENS.md)</span></div>'
posts=f'''<section class="f grain" id="post01" style="color:{MF}">{foto('PROMPT F1')}
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,21,39,.85),transparent 28%,transparent 50%,rgba(9,21,39,.95) 80%)"></div>
<div style="position:absolute;top:70px;left:70px">{hor('A',MF,300)}</div>
<div style="position:absolute;left:70px;right:70px;bottom:100px"><div class="lab" style="color:{LT};font-size:24px">Preventivo</div><div class="ser" style="font-size:120px;margin-top:24px">Advocacia que<br>começa <i>antes</i><br>do problema.</div></div></section>
<section class="f grain" id="post02" style="background:{M};color:{MF}">
<div style="position:absolute;left:-180px;top:180px;opacity:.13">{sym('A',MF,1100)}</div>
<div style="position:absolute;top:70px;left:70px" class="lab">Nova marca · 2027</div>
<div style="position:absolute;right:70px;top:250px;text-align:right"><div class="ser" style="font-size:150px">Dois<br>pilares.<br><i>Um nexo.</i></div></div>
<div style="position:absolute;left:70px;right:70px;bottom:80px;border-top:1px solid rgba(181,155,106,.6);padding-top:34px;display:flex;justify-content:space-between;align-items:center"><div class="lab" style="font-size:24px">Consultivo · Preventivo · Contencioso</div>{sym('A',MF,70)}</div></section>
<section class="f grain" id="post03" style="color:{MF}">{foto('PROMPT F2','8%').replace('text-align:center','text-align:right;padding-right:70px')}
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(9,21,39,.96) 45%,rgba(9,21,39,.2))"></div>
<div style="position:absolute;left:70px;top:70px" class="lab">Direito empresarial · 01/05</div>
<div style="position:absolute;left:46px;top:150px;font-family:'Cormorant Garamond';font-size:520px;line-height:1;color:transparent;-webkit-text-stroke:2px {LT}">3</div>
<div style="position:absolute;left:70px;bottom:110px;width:640px"><div class="ser" style="font-size:96px">cláusulas que todo <i>sócio</i> deveria ler.</div><div style="font-size:26px;font-weight:300;margin-top:30px;opacity:.85">Arraste para o lado →</div></div>
<div style="position:absolute;right:70px;bottom:110px">{sym('A',MF,64)}</div></section>
<section class="f" id="destaques" style="width:1500px;height:420px;background:#fff;display:flex;gap:40px;align-items:center;justify-content:center;color:{M}">{"".join(capa(n,1) for n in ICON)}</section>
<section class="f" id="avatar" style="width:400px;height:400px;background:transparent"><img src="logo/ss-opcaoA-avatar.svg" width="400"></section>'''
open('pecas.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{background:transparent}}</style></head><body>{posts}</body></html>')
print('ok')
