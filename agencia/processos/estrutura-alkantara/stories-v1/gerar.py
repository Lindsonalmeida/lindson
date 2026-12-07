# Stories "A estrutura" (15 telas 1080x1920): abertura + 14 serviços do rascunho do Lindson (07/12/2026, conta Zuleide).
# Identidade: marca pessoal do Lindson (preto #0A0A0A + amarelo #F5C518, Anton + Manrope + mono), assinatura Al Kántara pequena.
# Camadas: fundo com brilho/grão -> palavra Anton gigante -> forma (círculo/anel/arco) -> recorte colorido -> degradê -> texto.
# Composição copiada de: c2y (amarelo, palavra preta atrás, recorte na frente), landings vereador v2 (grafite + brilho + anel),
# Nike "You Can't Stop Us" stories (palavra gigante cortada pela pessoa), Spotify Wrapped (bloco de cor chapada alternado). Ver TEMPLATE.md.
# Uso: python3 gerar.py [pasta_recortes]   ->  html/NN.html ; depois: node render.js
import os, sys, html
AQUI = os.path.dirname(os.path.abspath(__file__))
REC = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/-home-user/90050ae9-6cfe-5d35-9728-99eedbe6040e/scratchpad/fotos'
Y, K = '#F5C518', '#0A0A0A'

# (num, palavra gigante, título com [destaque], benefício, foto, layout)
S = [
 ('00', 'ESTRUTURA', 'A [estrutura] em volta de você', 'São 14 frentes trabalhando juntas. No centro: o cliente. Toque e conheça cada uma.', 'mwxplx55aslk5b', dict(bg='dark', side='c', h=1500, t=430, word='top', shape='ring', glow='c')),
 ('01', 'INSTAGRAM', '[Instagram]', 'Perfil com cara de marca grande e conteúdo toda semana, sem você travar na frente da tela.', 'mwxplswbmn63e4', dict(bg='yellow', side='r', h=1450, t=470, word='mid', shape='circle')),
 ('02', 'POSTA', 'Robô [Posta]', 'Seus posts saem no dia e na hora certa, sozinhos. Ninguém mais esquece de postar.', 'mwxplqpjo1mmex', dict(bg='dark', side='l', h=1000, t=470, word='vert', shape='arc', glow='l')),
 ('03', 'SDR', 'Robô [SDR]', 'Quem chama no WhatsApp recebe resposta na hora, de dia ou de madrugada.', 'mwxplrm8r6usxl', dict(bg='dark', side='r', h=1550, t=400, word='giant', shape='ring', glow='r')),
 ('04', 'IMPRENSA', 'Assessoria de [imprensa]', 'Suas pautas levadas a sites, jornais e rádios da cidade, com história de verdade.', 'mwxplppopl5egt', dict(bg='yellow', side='l', h=1450, t=500, word='top', shape='arc')),
 ('05', 'TIKTOK', '[TikTok]', 'Vídeo curto no formato que a plataforma entrega, para gente nova conhecer você.', 'mwxpltya8vh7g2', dict(bg='dark', side='c', h=1300, t=560, word='mid', shape='circle', glow='c')),
 ('06', 'TRÁFEGO', 'Tráfego [pago]', 'Anúncio mostrado para quem está perto e procura o que você vende.', 'mwxpm0m2c0dgkr', dict(bg='dark', side='l', h=1150, t=420, word='vert', shape='ring', glow='l', close=True)),
 ('07', 'BIO', 'Site [bio]', 'Um link só na bio com tudo: WhatsApp, serviços, endereço e o que os clientes dizem.', 'c07', dict(bg='yellow', side='r', h=1450, t=470, word='giant', shape='circle')),
 ('08', 'PAINEL', 'Painel do [cliente]', 'Você acompanha tudo num lugar: o que foi feito, o que vai sair e o que falta aprovar.', 'c08', dict(bg='dark', side='l', h=1450, t=430, word='top', shape='arc', glow='l')),
 ('09', 'YOUTUBE', '[YouTube]', 'Vídeos que respondem as dúvidas do seu cliente e ficam no ar trabalhando por anos.', 'c09', dict(bg='dark', side='r', h=1450, t=500, word='vert', shape='circle', glow='r')),
 ('10', 'LIVE', 'Live [todo dia]', 'Ao vivo todos os dias: o cliente vê quem está por trás do negócio e passa a confiar.', 'c10', dict(bg='yellow', side='c', h=1350, t=560, word='giant', shape='ring')),
 ('11', 'SITE', '[Site]', 'Rápido e bonito, para quem pesquisa no Google sair com vontade de te chamar.', 'c11', dict(bg='dark', side='l', h=1550, t=420, word='mid', shape='ring', glow='l')),
 ('12', 'APP', '[Aplicativo]', 'Seu cliente com você no celular: agenda, pedido e aviso num toque.', 'c12', dict(bg='dark', side='r', h=1500, t=480, word='giant', shape='arc', glow='r')),
 ('13', 'GOOGLE', '[Google]', 'Seu negócio no mapa e na busca, com fotos, horário e avaliações em dia.', 'c13', dict(bg='yellow', side='l', h=1550, t=440, word='vert', shape='circle')),
 ('14', 'VENDAS', 'Assessoria de [vendas]', 'Roteiro, mensagem e acompanhamento para cada contato ser bem atendido até o fechamento.', 'c15', dict(bg='dark', side='c', h=1450, t=470, word='top', shape='ring', glow='c', cta=True)),
]


def titulo(t, dark):
    a, b = t.split('[')[0], t.split('[')[1]
    m, d = b.split(']')
    box = f'<span class="box">{html.escape(m)}</span>'
    return html.escape(a) + box + html.escape(d)


def peca(num, word, tit, ben, foto, L):
    dark = L['bg'] == 'dark'
    bg = K if dark else Y
    ink = '#FFFFFF' if dark else K
    wcol = 'rgba(245,197,24,.16)' if dark else 'rgba(10,10,10,.92)'
    gl = {'l': '22%', 'c': '50%', 'r': '78%'}.get(L.get('glow', 'c'))
    glow = f'radial-gradient(70% 45% at {gl} 42%, rgba(245,197,24,.30), transparent 70%)' if dark else 'radial-gradient(60% 40% at 50% 35%, rgba(255,255,255,.35), transparent 70%)'
    # palavra gigante
    n = len(word)
    if L['word'] == 'vert':
        fs = min(420, int(1180 / (n * 0.50)))
        wl = 'left:50px' if L['side'] == 'r' else 'right:50px'
        wcss = f'top:340px;{wl};writing-mode:vertical-rl;font-size:{fs}px;'
    elif L['word'] == 'giant':
        fs = min(900, int(1000 / (n * 0.47)))
        wcss = f'top:330px;left:0;right:0;text-align:center;font-size:{fs}px;'
    elif L['word'] == 'mid':
        fs = min(520, int(1040 / (n * 0.47)))
        wcss = f'top:560px;left:0;right:0;text-align:center;font-size:{fs}px;'
    else:
        fs = min(520, int(1040 / (n * 0.47)))
        wcss = f'top:330px;left:0;right:0;text-align:center;font-size:{fs}px;'
    # forma
    sc = {'l': 360, 'c': 540, 'r': 720}[L['side']]
    if L['shape'] == 'circle':
        col = Y if dark else '#FFE68A'
        shape = f'<div class="sh" style="left:{sc-380}px;top:{L.get('t',420)-40}px;width:760px;height:760px;border-radius:50%;background:{col};opacity:{.95 if not dark else .9}"></div>'
    elif L['shape'] == 'ring':
        col = Y if dark else K
        shape = f'<div class="sh" style="left:{sc-430}px;top:{L.get('t',420)-50}px;width:860px;height:860px;border-radius:50%;border:6px solid {col};opacity:.85"></div><div class="sh" style="left:{sc-470}px;top:{L.get('t',420)-90}px;width:940px;height:940px;border-radius:50%;border:1.5px solid {col};opacity:.35"></div>'
    else:
        col = Y if dark else K
        shape = f'<div class="sh" style="left:{sc-500}px;top:{L.get('t',420)+40}px;width:1000px;height:1000px;border-radius:50%;border:44px solid {col};clip-path:inset(0 0 50% 0);opacity:.95"></div>'
    # foto
    h = L['h']
    pos = {'l': 'left:-60px', 'c': 'left:50%;transform:translateX(-50%)', 'r': 'right:-60px'}[L['side']]
    t = L.get('t', 420)
    pcss = f'{pos};top:{t}px;height:{h}px;'
    ft = f'<img class="ph" src="{REC}/rec-{foto}.png" style="{pcss}">'
    fade = f'linear-gradient(to top, {K} 0, {K} 300px, rgba(10,10,10,.82) 560px, rgba(10,10,10,0) 960px)'
    tag = 'A ESTRUTURA' if num == '00' else f'SERVIÇO {num}/14'
    cta = ''
    if L.get('cta') or num == '00':
        txt = 'Quer a estrutura no seu negócio? Me chama no direct.' if L.get('cta') else 'Instagram · Robôs · Imprensa · Tráfego · Sites · App · Google · Vendas'
        cta = f'<div class="cta">{html.escape(txt)}</div>'
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url({AQUI}/fontes/Anton-Regular.ttf)}}
@font-face{{font-family:M;src:url({AQUI}/fontes/manrope.woff2);font-weight:200 800}}
@font-face{{font-family:P;src:url({AQUI}/fontes/IBMPlexMono-Bold.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;background:{bg};position:relative;font-family:M}}
.glow{{position:absolute;inset:0;background:{glow}}}
.word{{position:absolute;font-family:A;line-height:.86;color:{wcol};letter-spacing:-2px;white-space:nowrap}}
.sh{{position:absolute}}
.ph{{position:absolute;filter:drop-shadow(0 30px 50px rgba(0,0,0,.45))}}
.fade{{position:absolute;left:0;right:0;bottom:0;height:1000px;background:{fade}}}
.grain{{position:absolute;inset:0;opacity:.13;mix-blend-mode:overlay;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}}
.top{{position:absolute;top:262px;left:72px;right:72px;display:flex;justify-content:space-between;font-family:P;font-size:22px;letter-spacing:4px;color:{ink}}}
.top b{{font-family:M;font-weight:800;letter-spacing:0;font-size:30px}} .top b i{{color:{Y if dark else K};font-style:normal}}
.tx{{position:absolute;left:72px;right:72px;bottom:350px;color:#fff}}
.tag{{display:inline-block;font-family:P;font-size:24px;letter-spacing:5px;color:{K};background:{Y};padding:9px 16px 7px;margin-bottom:26px}}
h1{{font-family:A;font-weight:400;font-size:{132 if len(tit) < 22 else 108}px;line-height:1.0;text-transform:uppercase;letter-spacing:.5px}}
.box{{background:{Y};color:{K};padding:0 16px;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
p{{font-size:38px;line-height:1.32;font-weight:500;margin-top:26px;color:rgba(255,255,255,.88);max-width:900px}}
.cta{{margin-top:30px;font-family:P;font-size:24px;letter-spacing:2px;color:{Y};border-top:2px solid rgba(245,197,24,.6);padding-top:20px}}
.ak{{position:absolute;bottom:262px;left:72px;right:72px;display:flex;justify-content:space-between;font-family:P;font-size:20px;letter-spacing:4px;color:rgba(255,255,255,.55)}}
</style></head><body>
<div class="glow"></div><div class="word" style="{wcss}">{html.escape(word)}</div>{shape}{ft}<div class="fade"></div><div class="grain"></div>
<div class="top"><b>lindson almeida<i>•</i></b><span>{'01–14' if num=='00' else num+' / 14'}</span></div>
<div class="tx"><div class="tag">{tag}</div><h1>{titulo(tit, dark)}</h1><p>{html.escape(ben)}</p>{cta}</div>
<div class="ak"><span>@lindsonalmeida_</span><span>AL KÁNTARA GROUP</span></div>
</body></html>'''


os.makedirs(os.path.join(AQUI, 'html'), exist_ok=True)
for s in S:
    open(os.path.join(AQUI, 'html', s[0] + '.html'), 'w').write(peca(*s))
print('ok', len(S))
