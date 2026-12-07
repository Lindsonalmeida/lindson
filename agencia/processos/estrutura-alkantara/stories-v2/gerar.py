# Stories "A estrutura" v2 (conta Zuleide, 07/12/2026). Substitui a v1 REPROVADA ("ficou péssimo": 15 moldes iguais).
# Segue a skill-instagram / robô ig-story: sequências por dia (abertura com rosto + gancho em "você", meio, PEDIDO no
# quadro 4 com figurinha, fechamento com gancho do dia seguinte ou palavra-chave no direct). Texto só entre y=250 e y=1600.
# Copy humanizada (ig-human/detect.py = 100, PASSOU) e ganchos testados (ig-reel/hookscore.py). Voz: ../../../../.claude/skills/skill-instagram/voz-lindson.md
# Referências copiadas (ver TEMPLATE.md): Instagram "Anyway" 2025 (retrato enorme + palavra que atravessa), Avara/Orbix
# (tipo em escala de display sangrando a cor), D&AD 2025 JKR/Studio DRAMA (sistema tipográfico em várias escalas).
# Identidade: preto #0A0A0A + amarelo #F5C518 (c2y), Anton + Manrope + IBM Plex Mono, fotos coloridas.
# Uso: python3 gerar.py ; node render.js  (renderiza um por vez)
import os
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__))
F = '/tmp/claude-0/-home-user/90050ae9-6cfe-5d35-9728-99eedbe6040e/scratchpad/fotos/'
Y, K = '#F5C518', '#0A0A0A'
os.makedirs(os.path.join(AQUI, 'html'), exist_ok=True)

def person(nome, h, left=None, right=None, top=None, extra='', flip=False, rim='l'):
    """Recorte colorido; confere ampliação <= 1,5x."""
    p = F + 'rec-' + nome + '.png'
    w0, h0 = Image.open(p).size
    esc = h / h0
    assert esc <= 1.5, (nome, esc)
    w = round(w0 * esc)
    pos = f'top:{top}px;' if top is not None else 'bottom:0;'
    pos += f'left:{left}px;' if left is not None else f'right:{right}px;'
    rx = '-7px' if rim == 'l' else '7px'
    tf = 'transform:scaleX(-1);' if flip else ''
    return (f'<img class="p" src="file://{p}" style="{pos}width:{w}px;height:{h}px;{tf}'
            f'filter:drop-shadow({rx} -4px 10px rgba(245,197,24,.28)) drop-shadow(0 30px 40px rgba(0,0,0,.55)) saturate(1.06) contrast(1.04);{extra}">')

CSS = """
@font-face{font-family:A;src:url(../fontes/Anton-Regular.ttf)}
@font-face{font-family:M;src:url(../fontes/manrope.woff2);font-weight:200 800}
@font-face{font-family:P;src:url(../fontes/IBMPlexMono-Regular.ttf)}
@font-face{font-family:P;src:url(../fontes/IBMPlexMono-Bold.ttf);font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0A0A0A;color:#fff;font-family:M}
.a{position:absolute}.p{position:absolute;z-index:5}
.big{font-family:A;line-height:.82;padding-top:.14em;letter-spacing:-.01em;white-space:nowrap}
.gold{background:linear-gradient(180deg,#FFE58A 0%,#F5C518 42%,#C48F06 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.ink{background:linear-gradient(180deg,#2a2a2a,#0A0A0A 70%);-webkit-background-clip:text;background-clip:text;color:transparent}
.mono{font-family:P;font-size:24px;letter-spacing:.22em;text-transform:uppercase}
.h{font-family:M;font-weight:800;letter-spacing:-.025em;line-height:1.02}
.t{font-family:M;font-weight:500;line-height:1.3}
.y{color:#F5C518}.k{color:#0A0A0A}
.grain{position:absolute;inset:0;z-index:20;pointer-events:none;opacity:.10;mix-blend-mode:overlay;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}
.vig{position:absolute;inset:0;z-index:19;pointer-events:none;background:radial-gradient(ellipse at 50% 45%,transparent 55%,rgba(0,0,0,.55) 100%)}
.lbl{position:absolute;top:262px;left:72px;right:72px;z-index:12;display:flex;justify-content:space-between}
.lbl.k{color:#0A0A0A;font-weight:700;opacity:1}
.stk{position:absolute;z-index:14;border:2px dashed rgba(255,255,255,.55);border-radius:34px;padding:30px 34px}
.stk.dk{border-color:rgba(10,10,10,.5)}
.opt{margin-top:18px;border-radius:18px;padding:18px 24px;font-weight:700;font-size:34px}
"""

def page(nome, corpo, lbl, dia, bg=''):
    cor = 'k' if 'yellowbg' in bg else 'y'
    l = f'<div class="lbl mono {cor}"><span>{lbl}</span><span>{dia}</span></div>'
    html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="{bg.replace("yellowbg","")}">{corpo}{l}<div class="vig"></div><div class="grain"></div></body></html>'
    open(os.path.join(AQUI, 'html', nome + '.html'), 'w').write(html)

AMB = 'background:radial-gradient(circle at 78% 30%,rgba(245,170,40,.38),transparent 42%),radial-gradient(circle at 20% 80%,rgba(120,80,10,.25),transparent 50%),linear-gradient(180deg,#141210,#070707);'
YEL = 'yellowbg;background:radial-gradient(circle at 50% 22%,#FFE680 0%,#F5C518 45%,#D9A40A 100%);'
SCR = '<div class="a" style="left:0;right:0;top:1120px;bottom:0;z-index:8;background:linear-gradient(180deg,transparent,rgba(7,7,7,.93) 150px,#070707 260px)"></div>'
BASE = '<div class="a" style="left:0;right:0;bottom:0;height:520px;z-index:8;background:linear-gradient(180deg,transparent,rgba(7,7,7,.92) 55%,#070707)"></div>'

# ---------------- DIA 1 · A ESTRUTURA (terno) ----------------
page('d1-01', f'''
<div class="a big gold" style="font-size:760px;left:-30px;top:250px;z-index:2">22H</div>
{person('c08', 1460, left=230, top=470)}
{SCR}
<div class="a h" style="left:72px;right:72px;top:1300px;z-index:10;font-size:84px">Você ainda tá<br>respondendo cliente.<br><span class="y">Sozinho.</span></div>
''', 'Al Kántara · a estrutura', '01/05', AMB)

page('d1-02', f'''
<div class="a big ink" style="font-size:880px;left:-30px;top:300px;z-index:2;opacity:.95">14</div>
<div class="a h k" style="left:72px;top:1250px;z-index:10;font-size:90px;width:900px">Ninguém dá conta<br>de 14 frentes.</div>
<div class="a" style="left:72px;top:1475px;width:120px;height:4px;background:#0A0A0A;z-index:10"></div>
<div class="a t k" style="left:72px;top:1500px;z-index:10;font-size:38px;width:860px;font-weight:600">Uma estrutura dá. E trabalha em volta de você, todo dia, enquanto você atende.</div>
''', 'O problema', '02/05', YEL)

SERV = ['Instagram','TikTok','YouTube','Live','Google','Tráfego pago','Site','Site bio','Aplicativo','Robô Posta','Robô SDR','Painel','Vendas','Imprensa']
import math
cx, cy = 540, 860
rings = ''.join(f'<div class="a" style="left:{cx-r}px;top:{cy-r*0.92}px;width:{2*r}px;height:{2*r*0.92}px;border:1.5px solid rgba(245,197,24,{a});border-radius:50%;z-index:3"></div>' for r, a in [(220,.7),(330,.45),(430,.28)])
nomes = ''
for i, s in enumerate(SERV):
    r = 330 if i % 2 == 0 else 430
    ang = -math.pi/2 + i * 2*math.pi/14 + 0.11
    x = cx + r*math.cos(ang); yy = cy + r*0.92*math.sin(ang)
    if yy > 1040: r = 330; x = cx + r*math.cos(ang); yy = cy + r*0.92*math.sin(ang)
    nomes += f'<div class="a" style="left:{x-7}px;top:{yy-7}px;width:14px;height:14px;border-radius:50%;background:#F5C518;z-index:6"></div>'
    al = 'left' if x >= cx else 'right'
    off = f'left:{x+20}px' if al == 'left' else f'right:{1080-x+20}px'
    nomes += f'<div class="a mono" style="{off};top:{yy-16}px;z-index:6;font-size:23px;letter-spacing:.08em;color:#fff">{s.replace(' ','&nbsp;')}</div>'
page('d1-03', f'''
{rings}{nomes}
{person('c13', 1180, left=540-int(559*1180/1179/2), top=700, extra='z-index:4')}
<div class="a" style="left:0;right:0;bottom:0;height:760px;z-index:8;background:linear-gradient(180deg,transparent,rgba(7,7,7,.95) 45%,#070707)"></div>
<div class="a big gold" style="font-size:300px;left:0;right:0;text-align:center;top:1250px;z-index:10">VOCÊ</div>
<div class="a t" style="left:0;right:0;text-align:center;top:1565px;z-index:10;font-size:36px">No centro. 14 frentes em volta.</div>
''', 'O sistema', '03/05', 'background:radial-gradient(circle at 50% 46%,#2a2210 0%,#0A0A0A 55%);')

page('d1-04', f'''
<div class="a" style="left:0;right:0;top:0;height:1000px;{YEL.replace('yellowbg;','')}z-index:1"></div>
<div class="a big ink" style="font-size:500px;left:-10px;top:300px;z-index:2">FALTA</div>
{person('c10', 1500, left=340, top=330, extra='z-index:5', rim='r')}
<div class="a" style="left:0;right:0;top:1000px;bottom:0;background:#0A0A0A;z-index:6"></div>
<div class="a" style="left:0;right:0;top:960px;height:40px;background:linear-gradient(180deg,transparent,#0A0A0A);z-index:6"></div>
<div class="stk" style="left:110px;right:110px;top:1080px">
 <div class="mono y" style="font-size:22px">Figurinha · enquete</div>
 <div class="h" style="font-size:52px;margin-top:14px">Qual dessas frentes mais te falta hoje?</div>
 <div class="opt" style="background:#F5C518;color:#0A0A0A">Gente chegando</div>
 <div class="opt" style="border:2px solid #F5C518;color:#F5C518">Gente comprando</div>
</div>
''', 'Me responde', '04/05', 'yellowbg;background:#0A0A0A;')

page('d1-05', f'''
<div class="a big gold" style="font-size:290px;left:50px;top:330px;z-index:2">AMANHÃ</div>
{person('c11', 1500, right=-120, top=420, flip=True, rim='r')}
{SCR}
<div class="a h" style="left:72px;top:1280px;z-index:10;font-size:78px;width:900px">Amanhã eu te mostro<br>por onde o <span class="y">cliente chega.</span></div>
<div class="a mono y" style="left:72px;top:1575px;z-index:10">→ dia 2 · atração</div>
''', 'Fica por aqui', '05/05', 'background:radial-gradient(circle at 70% 35%,rgba(245,170,40,.32),transparent 45%),linear-gradient(160deg,#18140c,#060606);')

# ---------------- DIA 2 · ATRAÇÃO (camisa preta) ----------------
page('d2-01', f'''
<div class="a big gold" style="font-size:330px;left:40px;top:300px;z-index:2">PERDEU</div>
{person('mwxplqpjo1mmex', 1000, left=100, top=420)}
{SCR}
<div class="a h" style="left:72px;right:72px;top:1310px;z-index:10;font-size:86px">Você perdeu um cliente hoje.<br><span class="y">E nem ficou sabendo.</span></div>
''', 'Atração', '01/05', 'background:radial-gradient(circle at 50% 35%,#3a3322,#0A0A0A 65%);')

linhas = [('Instagram','01'),('TikTok','02'),('YouTube','03'),('Live','04')]
blocos = ''.join(f'<div style="display:flex;align-items:baseline;gap:22px;margin-bottom:8px"><span class="mono y" style="font-size:24px">{n}</span><span class="big" style="font-size:126px;color:#fff">{s.upper()}</span></div>' for s, n in linhas)
page('d2-02', f'''
<div class="a" style="left:0;top:0;bottom:0;width:430px;{YEL.replace('yellowbg;','')}z-index:1"></div>
{person('mwxplrm8r6usxl', 1640, left=-230, top=280, rim='r')}
<div class="a" style="left:470px;top:360px;z-index:10">{blocos}</div><style>.lbl span:last-child{{color:#F5C518}}</style>
<div class="a" style="left:470px;top:1240px;width:90px;height:4px;background:#F5C518;z-index:10"></div>
<div class="a t" style="left:470px;top:1270px;width:540px;z-index:10;font-size:40px">Live todo dia. É assim que gente nova te conhece <b class="y">antes</b> de precisar de você.</div>
''', 'Ser visto', '02/05', 'yellowbg;background:linear-gradient(90deg,#0A0A0A,#151310);')

page('d2-03', f'''
<div class="a big gold" style="font-size:330px;left:60px;top:330px;z-index:2">GOOGLE</div>
<div class="a big" style="font-size:250px;left:60px;top:650px;z-index:2;color:transparent;-webkit-text-stroke:0;background:linear-gradient(180deg,#fff,#9a9a9a);-webkit-background-clip:text;background-clip:text">+TRÁFEGO</div>
<div class="a" style="left:72px;top:1020px;right:72px;height:1.5px;background:rgba(245,197,24,.6);z-index:3"></div>
<div class="a mono" style="left:72px;top:1050px;z-index:3;color:#bbb">busca &nbsp;→&nbsp; anúncio &nbsp;→&nbsp; WhatsApp</div>
<div class="a h" style="left:72px;top:1250px;z-index:10;font-size:110px">Pra quem<br>precisa <span class="y">agora.</span></div>
''', 'Ser achado', '03/05', 'background:radial-gradient(circle at 15% 25%,rgba(245,197,24,.18),transparent 45%),#0A0A0A;')

page('d2-04', f'''
<div class="a big ink" style="font-size:1250px;right:-40px;top:330px;z-index:2">?</div>
{person('mwxpltya8vh7g2', 1180, right=-260, top=740, rim='r', flip=True)}
<div class="stk dk" style="left:72px;width:640px;top:420px;background:rgba(255,255,255,.16)">
 <div class="mono k" style="font-size:22px">Figurinha · quiz</div>
 <div class="h k" style="font-size:54px;margin-top:14px">Quem pesquisa no Google quer comprar quando?</div>
 <div class="opt" style="background:#0A0A0A;color:#fff">Daqui a um mês</div>
 <div class="opt" style="background:#0A0A0A;color:#F5C518">Hoje ✓</div>
</div>
<div class="a t k" style="left:72px;top:1060px;width:400px;z-index:10;font-size:36px;font-weight:600">Responde aí. Amanhã eu conto o que muda quando ele chega.</div>
''', 'Me responde', '04/05', YEL)

page('d2-05', f'''
<div class="a big gold" style="font-size:400px;left:40px;top:250px;z-index:2">DEPOIS</div>
{person('mwxplswbmn63e4', 1460, left=-60, top=560)}
{BASE}
<div class="a h" style="left:72px;top:1340px;z-index:10;font-size:84px">Amanhã: o que acontece<br><span class="y">depois que ele chega.</span></div>
<div class="a mono y" style="left:72px;top:1555px;z-index:10">→ dia 3 · conversão</div>
''', 'Fica por aqui', '05/05', 'background:radial-gradient(circle at 80% 30%,rgba(245,170,40,.30),transparent 45%),#0B0A08;')

# ---------------- DIA 3 · CONVERSÃO E MÁQUINA (terno) ----------------
page('d3-01', f'''
<div class="a big gold" style="font-size:760px;right:-40px;top:250px;z-index:2">23H</div>
{person('c12', 1520, left=20, top=420, rim='r')}
{SCR}
<div class="a h" style="left:72px;right:72px;top:1300px;z-index:10;font-size:80px">Ele chamou às 23h.<br>Ninguém respondeu.<br><span class="y">Fechou com outro.</span></div>
''', 'Conversão', '01/06', 'background:radial-gradient(circle at 25% 30%,rgba(245,170,40,.34),transparent 45%),linear-gradient(180deg,#121110,#060606);')

page('d3-02', f'''
<div class="a big ink" style="font-size:400px;left:60px;top:260px;z-index:2">SITE</div>
<div class="a big ink" style="font-size:250px;left:60px;top:670px;z-index:2;opacity:.85">SITE BIO</div>
<div class="a big ink" style="font-size:430px;left:60px;top:880px;z-index:2">APP</div>
<div class="a" style="left:72px;top:1330px;width:120px;height:4px;background:#0A0A0A;z-index:10"></div>
<div class="a h k" style="left:72px;top:1365px;z-index:10;font-size:62px;width:900px">Ele entende o que você faz em segundos.</div>
''', 'A vitrine', '02/06', YEL)

maq = [('01','Robô Posta','publica no horário'),('02','Robô SDR','responde na hora, até de madrugada'),('03','Painel','você vê tudo o que aconteceu')]
mq = ''.join(f'<div style="margin-bottom:56px"><div class="big" style="font-size:150px;color:transparent;-webkit-text-stroke:2px #F5C518">{n}</div><div class="h" style="font-size:62px;margin-top:-14px">{a}</div><div class="t" style="font-size:34px;color:#cfcfcf;margin-top:6px">{b}</div></div>' for n, a, b in maq)
page('d3-03', f'''
{person('c09', 1100, left=-90, top=820, rim='r')}
<div class="a" style="left:0;right:0;bottom:0;height:260px;z-index:8;background:linear-gradient(180deg,transparent,#070707)"></div>
<div class="a" style="left:500px;top:640px;z-index:10;width:540px">{mq}</div>
<div class="a big gold" style="font-size:250px;left:60px;top:320px;z-index:3">MÁQUINA</div>
''', 'A máquina', '03/06', 'background:radial-gradient(circle at 20% 70%,rgba(245,170,40,.25),transparent 45%),#0A0A0A;')

page('d3-04', f'''
<div class="a big ink" style="font-size:500px;left:20px;top:280px;z-index:2">TRAVA</div>
{person('c07', 1560, left=190, top=640)}
<div class="a" style="left:0;right:0;bottom:0;height:640px;z-index:8;background:linear-gradient(180deg,transparent,rgba(10,10,10,.9) 50%,#0A0A0A)"></div>
<div class="stk" style="left:110px;right:110px;top:1160px;background:rgba(10,10,10,.6)">
 <div class="mono y" style="font-size:22px">Figurinha · caixa de perguntas</div>
 <div class="h" style="font-size:52px;margin-top:14px">O que mais te trava pra vender hoje?</div>
 <div class="opt" style="background:rgba(255,255,255,.12);color:#999;font-weight:500">Escreve aqui…</div>
</div>
''', 'Me responde', '04/06', YEL)

page('d3-05', f'''
<div class="a" style="left:0;right:0;top:0;height:960px;{YEL.replace('yellowbg;','')}z-index:1"></div>
<div class="a big ink" style="font-size:330px;left:56px;top:300px;z-index:2">VENDAS</div>
<div class="a h k" style="left:72px;top:740px;z-index:3;font-size:70px">fecha.</div>
<div class="a big gold" style="font-size:250px;left:56px;top:1000px;z-index:2">IMPRENSA</div>
<div class="a h" style="left:72px;top:1350px;z-index:3;font-size:64px;width:900px">leva seu nome<br>pra cidade.</div>
''', 'As assessorias', '05/06', 'yellowbg;background:#0A0A0A;')

page('d3-06', f'''
<div class="a big ink" style="font-size:330px;left:40px;top:280px;z-index:2">ESTRU</div>
<div class="a big ink" style="font-size:330px;left:40px;top:580px;z-index:2">TURA</div>
{person('c15', 1440, right=-80, top=480, flip=True, rim='r')}
{SCR}
<div class="a h" style="left:72px;top:1330px;z-index:10;font-size:76px;width:900px">Quer isso no seu negócio?<br>Me manda <span class="y">ESTRUTURA</span><br>no direct.</div>
''', 'Me chama', '06/06', YEL)
print('ok')
