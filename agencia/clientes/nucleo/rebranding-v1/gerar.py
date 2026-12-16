# Gerador do rebranding Núcleo v1 (conta Leandro, 16/12/2026). Saída: manual.html (PDF 16:9) e pecas.html (posts/avatar).
# Referências copiadas: CDLP (cós e caixa monocromáticos, rótulo pequeno), Le Labo (rótulo tipográfico utilitário, N°),
# Charvet (serifa clássica espaçada + monograma de camisaria). Ver TEMPLATE.md.
A_IN='<polygon points="50,8 86.4,29 86.4,71 50,92 13.6,71 13.6,29" fill="none" stroke="C" stroke-width="3"/><polygon points="50,40 58.7,45 58.7,55 50,60 41.3,55 41.3,45" fill="C"/>'
B_IN='<polygon points="50,8 86.4,29 86.4,71 50,92 13.6,71 13.6,29" fill="none" stroke="C" stroke-width="3"/><path d="M36 68 V32 L64 68 V32" fill="none" stroke="C" stroke-width="5"/>'
def sym(c='#111110',w=60,o='A'): return f'<svg viewBox="0 0 100 100" width="{w}" height="{w}">{(A_IN if o=="A" else B_IN).replace("C",c)}</svg>'
def hor(c='#111110',w=360,o='A'): return f'<svg viewBox="0 0 520 100" width="{w}">{(A_IN if o=="A" else B_IN).replace("C",c)}<text x="122" y="66" font-family="Cormorant Garamond" font-weight="500" font-size="50" letter-spacing="15" fill="{c}">NÚCLEO</text></svg>'
P,O,S,L,G='#111110','#EDE8DF','#8C8478','#B08D57','#2A2826'
CSS=f'''@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');
*{{margin:0;padding:0;box-sizing:border-box}} body{{background:#555;font-family:Inter}}
.pg{{width:1920px;height:1080px;position:relative;overflow:hidden;background:{O};color:{P};page-break-after:always}}
.dk{{background:{P};color:{O}}} .mono{{font-family:'JetBrains Mono';font-size:20px;letter-spacing:.18em;text-transform:uppercase}}
.ser{{font-family:'Cormorant Garamond';font-weight:400;line-height:.95}}
.hd{{position:absolute;top:64px;left:96px;right:96px;display:flex;justify-content:space-between;opacity:.75}}
.ft{{position:absolute;bottom:56px;left:96px;right:96px;display:flex;justify-content:space-between;opacity:.55}}
.grain:after{{content:"";position:absolute;inset:0;pointer-events:none;opacity:.07;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='3'/%3E%3C/filter%3E%3Crect width='200' height='200' filter='url(%23n)'/%3E%3C/svg%3E")}}
p.t{{font-size:28px;line-height:1.5;font-weight:300}}
.f{{width:1080px;height:1350px;position:relative;overflow:hidden;margin:20px}}
'''
def page(n,tit,body,dk=False):
  return f'<section class="pg grain {"dk" if dk else ""}" id="m{n:02d}"><div class="hd mono"><span>NÚCLEO · Manual de marca</span><span>{n:02d} / {tit}</span></div>{body}<div class="ft mono"><span>São Luís · MA</span><span>Rebranding v1 · 12.2026</span></div></section>'
# mockups
def frasco(s=1):
  return f'''<div style="width:{260*s}px;position:relative;filter:drop-shadow(0 {40*s}px {50*s}px rgba(0,0,0,.35))">
<div style="width:{110*s}px;height:{90*s}px;margin:0 auto;background:linear-gradient(90deg,#0b0b0a,#3a3835 45%,#0b0b0a)"></div>
<div style="height:{330*s}px;border-radius:{6*s}px;background:linear-gradient(90deg,rgba(40,36,30,.9),rgba(120,105,80,.55) 30%,rgba(60,52,40,.75) 70%,rgba(25,22,18,.95));position:relative">
<div style="position:absolute;left:{40*s}px;right:{40*s}px;top:{60*s}px;bottom:{60*s}px;background:{O};color:{P};padding:{18*s}px;display:flex;flex-direction:column;justify-content:space-between">
<div style="font-family:'JetBrains Mono';font-size:{11*s}px;letter-spacing:.15em">N°02 — PRESENÇA</div>
<div style="text-align:center">{sym(P,46*s)}</div>
<div style="font-family:'Cormorant Garamond';font-size:{26*s}px;line-height:1">Couro &amp;<br>Pimenta-preta</div>
<div style="font-family:'JetBrains Mono';font-size:{9*s}px;letter-spacing:.12em;display:flex;justify-content:space-between"><span>EAU DE PARFUM</span><span>100 ML</span></div></div></div></div>'''
def etiqueta(s=1):
  return f'''<div style="width:{420*s}px;height:{150*s}px;background:{P};outline:{2*s}px dashed rgba(237,232,223,.35);outline-offset:-{12*s}px;display:flex;align-items:center;justify-content:center;box-shadow:0 {20*s}px {40*s}px rgba(0,0,0,.3);background-image:repeating-linear-gradient(0deg,rgba(255,255,255,.03) 0 1px,transparent 1px 3px)">{hor(O,300*s)}</div>'''
def cos(s=1,w=900):
  rep=''.join(f'<span style="margin:0 {28*s}px">NÚCLEO</span>{sym(O,22*s)}' for _ in range(8))
  return f'''<div style="width:{w*s}px;height:{110*s}px;background:{P};display:flex;align-items:center;white-space:nowrap;overflow:hidden;font-family:'Cormorant Garamond';font-size:{34*s}px;letter-spacing:.35em;color:{O};box-shadow:inset 0 {8*s}px 0 rgba(255,255,255,.06),inset 0 -{8*s}px 0 rgba(0,0,0,.4),0 {30*s}px {50*s}px rgba(0,0,0,.25);background-image:repeating-linear-gradient(90deg,rgba(255,255,255,.035) 0 2px,transparent 2px 5px)">{rep}</div>'''
def caixa(s=1):
  return f'''<div style="width:{360*s}px;height:{300*s}px;background:{P};position:relative;box-shadow:{30*s}px {40*s}px {60*s}px rgba(0,0,0,.35)">
<div style="position:absolute;left:0;right:0;top:{120*s}px;height:{60*s}px;background:{O};display:flex;align-items:center;justify-content:space-between;padding:0 {24*s}px;font-family:'JetBrains Mono';font-size:{12*s}px;letter-spacing:.15em"><span>N°03 — BASE</span><span>BOXER · M</span></div>
<div style="position:absolute;top:{36*s}px;left:{24*s}px">{sym(O,40*s)}</div><div style="position:absolute;bottom:{30*s}px;left:{24*s}px;color:{O};font-family:'Cormorant Garamond';font-size:{30*s}px;letter-spacing:.3em">NÚCLEO</div></div>'''
def sacola(s=1):
  return f'''<div style="position:relative;width:{340*s}px;padding-top:{110*s}px"><div style="position:absolute;top:0;left:{95*s}px;width:{150*s}px;height:{170*s}px;border:{6*s}px solid {P};border-bottom:none;border-radius:{75*s}px {75*s}px 0 0"></div>
<div style="height:{420*s}px;background:linear-gradient(90deg,#e4ded3,#f3efe8 40%,#ddd6ca);box-shadow:{30*s}px {40*s}px {60*s}px rgba(0,0,0,.25);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:{18*s}px;position:relative;z-index:1">{sym(P,90*s)}<div style="font-family:'Cormorant Garamond';font-size:{30*s}px;letter-spacing:.35em">NÚCLEO</div></div></div>'''
pages=[]
pages.append(page(1,'Capa',f'''<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:56px">{sym(O,260)}<div class="ser" style="font-size:150px;letter-spacing:.32em;margin-right:-.32em">NÚCLEO</div><div class="mono" style="opacity:.7">Camisas · Perfumes · Cuecas</div></div>''',True))
pages.append(page(2,'Conceito',f'''<div style="position:absolute;left:96px;top:220px;width:1050px"><div class="mono" style="color:{L}">O conceito</div><div class="ser" style="font-size:150px;margin:30px 0 50px">O centro<br><i>não se move.</i></div>
<p class="t" style="width:900px">Núcleo é o ponto que segura tudo ao redor. A marca veste o homem que é o centro da própria vida: no trabalho, em casa, na rua. Não grita, não segue tendência. Fica. Por isso o símbolo é um hexágono com um ponto firme no meio, e cada peça começa pelo que ninguém vê: o tecido, o cós, a nota de fundo.</p></div>
<div style="position:absolute;right:160px;top:260px">{sym(P,560)}</div>'''))
cmp=''.join(f'''<div style="flex:1;background:{bg};color:{fg};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:50px;position:relative"><div class="mono" style="position:absolute;top:40px;left:40px">{t}</div>{sym(fg,220,o)}{hor(fg,520,o)}<p style="width:560px;text-align:center;font-size:22px;line-height:1.5;opacity:.75">{d}</p></div>''' for o,t,d,bg,fg in [('A','Opção A · Evolução (recomendada)','Mantém o hexágono que já é da marca. As camadas viram um contorno só e nasce o núcleo no centro: o conceito vira desenho.',O,P),('B','Opção B · Monograma','O hexágono guarda um N feito só de retas. Funciona como selo de camisaria, mas o conceito de "centro" se perde.',P,O)])
pages.append(page(3,'Logo · 2 opções',f'<div style="position:absolute;inset:150px 96px 130px;display:flex;gap:0">{cmp}</div>'))
var=f'''<div style="position:absolute;inset:170px 96px 130px;display:grid;grid-template-columns:1.4fr 1fr 1fr;grid-template-rows:1fr 1fr;gap:24px">
<div style="grid-row:span 2;background:{P};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px">{sym(O,200)}<div class="ser" style="color:{O};font-size:64px;letter-spacing:.32em">NÚCLEO</div><div class="mono" style="color:{O};opacity:.6;font-size:15px">Vertical</div></div>
<div style="background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px">{hor(P,380)}<div class="mono" style="font-size:15px;opacity:.6">Horizontal</div></div>
<div style="background:{L};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px">{hor(P,380)}<div class="mono" style="font-size:15px;opacity:.6">Monocromática</div></div>
<div style="background:{G};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px"><div style="width:180px;height:180px;border-radius:50%;background:{P};display:flex;align-items:center;justify-content:center">{sym(O,110)}</div><div class="mono" style="color:{O};font-size:15px;opacity:.6">Avatar</div></div>
<div style="background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px"><div style="display:flex;gap:30px">{sym(P,70)}{sym(P,40)}{sym(P,24)}</div><div class="mono" style="font-size:15px;opacity:.6">Símbolo · mínimo 16 px</div></div></div>'''
pages.append(page(4,'Variações',var))
cores=[('Carvão',P,'60%',O),('Osso',O,'25%',P),('Pedra',S,'10%',O),('Latão',L,'5% · só detalhe',P)]
cbar=''.join(f'<div style="flex:{w.split("%")[0]};background:{c};color:{tc};padding:36px;display:flex;flex-direction:column;justify-content:flex-end;border:1px solid rgba(0,0,0,.08)"><div class="ser" style="font-size:54px">{n}</div><div class="mono" style="font-size:16px;margin-top:12px">{c} · {w}</div></div>' for n,c,w,tc in cores)
pages.append(page(5,'Cores',f'<div class="ser" style="position:absolute;left:96px;top:170px;font-size:90px">Pouca cor. <i>Muita presença.</i></div><div style="position:absolute;left:96px;right:96px;top:380px;bottom:130px;display:flex">{cbar}</div>'))
pages.append(page(6,'Tipografia',f'''<div style="position:absolute;left:96px;top:190px;width:820px"><div class="mono" style="color:{L}">Título · Cormorant Garamond</div><div class="ser" style="font-size:230px;margin:20px 0">Aa</div><div class="ser" style="font-size:56px">Feita para ficar.<br><i>Itálico para a palavra que importa.</i></div></div>
<div style="position:absolute;left:1010px;top:190px;right:96px"><div class="mono" style="color:{L}">Texto · Inter 300/500</div><div style="font-size:150px;font-weight:300;margin:30px 0">Aa</div><p class="t">Camisa de algodão egípcio, gola estruturada, botão de madrepérola. Texto corrido em Inter Light, com respiro.</p>
<div class="mono" style="color:{L};margin-top:60px">Rótulo · JetBrains Mono</div><div class="mono" style="margin-top:20px;font-size:26px">N°01 — ESTRUTURA · TAM. M</div></div>'''))
lin=''.join(f'''<div style="flex:1;border-top:2px solid {P};padding-top:30px"><div class="mono" style="color:{L}">{n}</div><div class="ser" style="font-size:96px;margin:16px 0">{t}</div><div style="font-size:24px;font-weight:500;margin-bottom:14px">{p}</div><p style="font-size:22px;line-height:1.5;font-weight:300">{d}</p></div>''' for n,t,p,d in [('N°01 · Camisas','Estrutura','Camisas e polos','O que dá forma ao homem. Gola que fica de pé, caimento que não marca.'),('N°02 · Perfumes','Presença','Eau de parfum','O que fica na sala depois que ele sai. Poucas fragrâncias, todas de assinatura.'),('N°03 · Cuecas','Base','Boxer e slip','O que ninguém vê e sustenta o dia. Cós com o nome da marca.')])
pages.append(page(7,'Arquitetura das linhas',f'<div class="ser" style="position:absolute;left:96px;top:170px;font-size:90px">Uma marca. <i>Três camadas do homem.</i></div><div style="position:absolute;left:96px;right:96px;top:440px;display:flex;gap:60px">{lin}</div>'))
pages.append(page(8,'Aplicações',f'''<div style="position:absolute;inset:150px 96px 120px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px">
<div style="background:#d9d3c8;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:60px;position:relative"><div class="mono" style="position:absolute;top:30px;left:30px;font-size:15px">Etiqueta · Estrutura</div>{etiqueta(.85)}<div style="transform:rotate(-4deg)">{cos(.55,700)}</div><div class="mono" style="position:absolute;bottom:30px;left:30px;font-size:15px">Cós · Base</div></div>
<div style="background:{G};display:flex;align-items:center;justify-content:center;position:relative"><div class="mono" style="position:absolute;top:30px;left:30px;font-size:15px;color:{O}">Frasco · Presença</div>{frasco(1.25)}</div>
<div style="background:#cfc8bb;display:flex;align-items:center;justify-content:center;gap:40px;position:relative"><div class="mono" style="position:absolute;top:30px;left:30px;font-size:15px">Sacola e caixa</div>{sacola(.8)}<div style="margin-top:300px;margin-left:-120px;z-index:2">{caixa(.6)}</div></div></div>'''))
pages.append(page(9,'Usos proibidos',f'''<div class="ser" style="position:absolute;left:96px;top:170px;font-size:90px">O que a Núcleo <i>não faz.</i></div>
<div style="position:absolute;left:96px;right:96px;top:380px;display:grid;grid-template-columns:repeat(4,1fr);gap:24px">'''+''.join(f'<div style="background:#fff;height:300px;display:flex;align-items:center;justify-content:center;position:relative">{x}<div style="position:absolute;bottom:-70px;left:0;font-size:22px">{t}</div><div style="position:absolute;top:16px;right:20px;color:#a33;font-size:30px">✕</div></div>' for x,t in [(f'<div style="transform:scaleX(1.6)">{sym(P,120)}</div>','Distorcer o símbolo'),(f'<div style="filter:drop-shadow(6px 6px 4px #c90)">{hor("#2e6bd8",320)}</div>','Cor fora da paleta ou sombra'),(f'<div style="background:{O};padding:20px">{hor(P,280)}</div>'.replace('#fff','#000'),'Logo em caixa sobre foto'),('<div style="font-size:30px;font-weight:700">🔥 PROMOÇÃO!!</div>','Emoji, preço e grito no post')])+'</div>'))
pages.append(page(10,'Fechamento',f'''<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px">{sym(O,120)}<div class="ser" style="font-size:110px;text-align:center">Estilo não se explica.<br><i>Se sustenta.</i></div><div class="mono" style="opacity:.6">@nucleo.slz</div></div>''',True))
open('manual.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}@page{{size:1920px 1080px;margin:0}}</style></head><body>{"".join(pages)}</body></html>')
# posts 1080x1350 + avatar. Post 01 = foto IA (prompt F1) pendente: área marcada.
posts=f'''<section class="f grain" id="post01" style="background:linear-gradient(160deg,#2b2925,#0d0d0c 70%);color:{O}">
<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><div class="mono" style="border:1px dashed rgba(237,232,223,.4);padding:24px 30px;opacity:.6;font-size:18px">FOTO IA · prompt F1 (PROMPTS-IMAGENS.md)</div></div>
<div style="position:absolute;top:70px;left:70px">{hor(O,300)}</div>
<div style="position:absolute;left:70px;bottom:110px"><div class="ser" style="font-size:130px">O centro<br><i>não se move.</i></div><div class="mono" style="margin-top:36px;opacity:.75;font-size:22px">Nova Núcleo · 2027</div></div></section>
<section class="f grain" id="post02" style="background:{G};color:{O}"><div style="position:absolute;top:70px;left:70px" class="mono">N°02 — Presença</div>
<div style="position:absolute;left:0;right:0;top:170px;display:flex;justify-content:center">{frasco(2)}</div>
<div style="position:absolute;left:70px;bottom:90px;right:70px;display:flex;justify-content:space-between;align-items:flex-end"><div class="ser" style="font-size:88px">O que fica<br><i>depois que você sai.</i></div>{sym(O,70)}</div></section>
<section class="f grain" id="post03" style="background:{O};color:{P}"><div style="position:absolute;top:70px;left:70px" class="mono">N°03 — Base</div>
<div class="ser" style="position:absolute;left:70px;top:190px;font-size:120px">Tudo começa<br><i>pelo que ninguém vê.</i></div>
<div style="position:absolute;left:-60px;top:760px;transform:rotate(-6deg)">{cos(1.3,1000)}</div>
<div style="position:absolute;right:70px;bottom:70px">{sym(P,70)}</div></section>
<section class="f" id="avatar" style="width:640px;height:640px;background:{P};border-radius:50%;display:flex;align-items:center;justify-content:center">{sym(O,330)}</section>'''
open('pecas.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{posts}</body></html>')
