# Página de vendas da GESTÃO COMPLETA (Al Kántara Group) · v1 (07/12/2026, conta Zuleide)
# Estrutura: rascunho do Lindson (../README.md): CLIENTE no centro + 14 serviços. Copy dos benefícios: ../stories-v1/gerar.py.
# Visual: padrão APROVADO das landings vereador v2 (camadas: grafite + palavra Anton gigante atrás + círculo/anel + recorte
# colorido na frente + degradê + grão, parallax leve que respeita reduced-motion), na marca pessoal preto + amarelo #F5C518.
# Sem preço (gestão: PENDENTE em PRODUTOS-DOWNSELL-v2.md) -> "valor na conversa". Sem promessa de resultado.
# Uso: python3 gerar.py [pasta_saida]   (padrão: CentralLindsonALmeida/produtos/landing/gestao-completa)
import html, math, os, sys, urllib.parse
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/centrallindsonalmeida/produtos/landing/gestao-completa'
WA = '5598985621808'
Y = '#F5C518'
def e(s): return html.escape(s, quote=True)
def wa(m): return f'https://wa.me/{WA}?text=' + urllib.parse.quote(m)

# (nº do rascunho, nome, benefício) — benefícios iguais aos stories-v1
SV = {
 1: ('Instagram', 'Perfil com cara de marca grande e conteúdo toda semana, sem você travar na frente da tela.'),
 2: ('Robô Posta', 'Seus posts saem no dia e na hora certa, sozinhos. Ninguém mais esquece de postar.'),
 3: ('Robô SDR', 'Quem chama no WhatsApp recebe resposta na hora, de dia ou de madrugada.'),
 4: ('Assessoria de imprensa', 'Suas pautas levadas a sites, jornais e rádios da cidade, com história de verdade.'),
 5: ('TikTok', 'Vídeo curto no formato que a plataforma entrega, para gente nova conhecer você.'),
 6: ('Tráfego pago', 'Anúncio mostrado para quem está perto e procura o que você vende.'),
 7: ('Site bio', 'Um link só na bio com tudo: WhatsApp, serviços, endereço e o que os clientes dizem.'),
 8: ('Painel do cliente', 'Você acompanha tudo num lugar: o que foi feito, o que vai sair e o que falta aprovar.'),
 9: ('YouTube', 'Vídeos que respondem as dúvidas do seu cliente e ficam no ar trabalhando por anos.'),
 10: ('Live todos os dias', 'Ao vivo todos os dias: o cliente vê quem está por trás do negócio e passa a confiar.'),
 11: ('Site', 'Rápido e bonito, para quem pesquisa no Google sair com vontade de te chamar.'),
 12: ('Aplicativo', 'Seu cliente com você no celular: agenda, pedido e aviso num toque.'),
 13: ('Google', 'Seu negócio no mapa e na busca, com fotos, horário e avaliações em dia.'),
 14: ('Assessoria de vendas', 'Roteiro, mensagem e acompanhamento para cada contato ser bem atendido até o fechamento.'),
}
GR = [('01', 'Presença', 'Ser visto onde o seu cliente já está.', [1, 5, 9, 10, 13]),
      ('02', 'Máquina', 'O trabalho repetido roda sozinho.', [2, 3, 8, 12]),
      ('03', 'Conversão', 'Quem chega encontra o caminho até você.', [11, 7, 6, 14]),
      ('04', 'Reputação', 'O nome da sua marca dito por outros.', [4])]
# tons do amarelo por grupo (uma cor só, 4 intensidades)
TOM = {'Presença': Y, 'Máquina': '#FFE27A', 'Conversão': '#C9A20F', 'Reputação': '#F1F0ED'}

def orbit():
    order = [n for g in GR for n in g[3]]
    tom = {n: TOM[g[1]] for g in GR for n in g[3]}
    cx = cy = 500; R = 330; s = ''
    s += f'<circle cx="500" cy="500" r="{R}" fill="none" stroke="#2F3238" stroke-width="1.5"/>'
    s += '<circle cx="500" cy="500" r="430" fill="none" stroke="#24262B" stroke-width="1" stroke-dasharray="2 8"/>'
    s += f'<circle cx="500" cy="500" r="200" fill="none" stroke="{Y}" stroke-opacity=".35" stroke-width="1"/>'
    for i, n in enumerate(order):
        a = -math.pi / 2 + i * 2 * math.pi / 14
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        x0, y0 = cx + 200 * math.cos(a), cy + 200 * math.sin(a)
        s += f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="#3A3D44" stroke-width="1"/>'
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="26" fill="#111214" stroke="{tom[n]}" stroke-width="2"/>'
        s += f'<text x="{x:.1f}" y="{y + 7:.1f}" text-anchor="middle" class="on">{n:02d}</text>'
        lx, ly = cx + (R + 52) * math.cos(a), cy + (R + 52) * math.sin(a)
        anc = 'middle' if abs(math.cos(a)) < .25 else ('start' if math.cos(a) > 0 else 'end')
        s += f'<text x="{lx:.1f}" y="{ly + 7:.1f}" text-anchor="{anc}" class="ol">{e(SV[n][0])}</text>'
    s += f'<circle cx="500" cy="500" r="150" fill="{Y}"/>'
    s += '<text x="500" y="488" text-anchor="middle" class="oc">CLIENTE</text><text x="500" y="530" text-anchor="middle" class="os">O CENTRO DE TUDO</text>'
    return f'<svg class="orb" viewBox="-160 0 1320 1000" role="img" aria-label="O cliente no centro, com 14 serviços em volta">{s}</svg>'

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">')
GRAIN = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence "
         "type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")")
CSS = """
:root{--g:#111214;--cr:#F1F0ED;--ink:#15161A;--gr:#9AA0A8;--ln:#2F3238;--acc:#F5C518;
--an:'Anton',Impact,'Arial Narrow',sans-serif;--ar:'Archivo',system-ui,sans-serif;--mo:'IBM Plex Mono',ui-monospace,monospace;--gut:clamp(16px,5vw,96px)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--g);color:var(--cr);font-family:var(--ar);font-size:17px;line-height:1.55;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit}h1,h2,h3,p,ol,ul{margin:0;padding:0}li{list-style:none}
.w{max-width:1280px;margin:0 auto;padding:0 var(--gut)}
.mo{font-family:var(--mo);font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--gr)}
header.w{display:flex;justify-content:space-between;align-items:center;padding-top:28px;padding-bottom:28px;gap:16px;position:relative;z-index:7}
.lk{text-decoration:none}.lk b{font-family:var(--an);font-weight:400;font-size:24px;letter-spacing:.02em;line-height:1}.lk b i{color:var(--acc);font-style:normal}
.lk span{display:block;font-family:var(--mo);font-size:10px;letter-spacing:.3em;color:var(--gr);margin-top:4px}
.top-wa{font-family:var(--mo);font-size:12px;letter-spacing:.16em;text-transform:uppercase;text-decoration:none;border-bottom:1px solid var(--acc);padding-bottom:3px;white-space:nowrap}
.stage{position:relative;overflow:hidden;isolation:isolate;background:radial-gradient(120% 80% at 78% 30%,rgba(245,197,24,.22),transparent 60%),linear-gradient(180deg,#16171A,#111214)}
.stage::after{content:"";position:absolute;inset:0;z-index:5;pointer-events:none;opacity:.09;mix-blend-mode:overlay;background-image:GRAIN}
.hero{position:relative;z-index:4;padding-top:clamp(24px,6vw,80px);padding-bottom:clamp(48px,8vw,100px);display:grid;gap:36px}
.hero h1{font-family:var(--ar);font-weight:600;font-size:clamp(40px,5.6vw,80px);line-height:1;letter-spacing:-.035em;max-width:14ch;margin-top:20px}
.hero h1 b{font-weight:600;color:var(--ink);background:var(--acc);padding:0 .12em;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.sub{font-size:clamp(18px,1.6vw,21px);color:#C9CCD1;max-width:44ch;margin-top:24px}
.cta{display:flex;flex-wrap:wrap;gap:22px;align-items:center;margin-top:34px}
.btn{display:inline-flex;justify-content:space-between;align-items:center;gap:40px;min-height:60px;padding:0 24px;background:var(--acc);color:var(--ink);text-decoration:none;font-weight:600;font-size:18px;transition:background .2s}
.btn:hover{background:#fff}.btn i{font-style:normal;font-size:22px;transition:transform .2s}.btn:hover i{transform:translateX(4px)}
.ln{font-family:var(--mo);font-size:12px;letter-spacing:.16em;text-transform:uppercase;text-decoration:none;border-bottom:1px solid var(--ln);padding-bottom:3px;color:var(--gr)}
.proof{margin-top:34px;font-family:var(--mo);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--gr);max-width:52ch;line-height:1.9}
.proof b{color:var(--cr);font-weight:500}
.fig{position:relative;height:min(118vw,560px);margin:0 calc(-1*var(--gut));overflow:hidden}
.fig .wd{position:absolute;left:50%;top:6%;transform:translateX(-50%);font-family:var(--an);font-size:clamp(96px,26vw,250px);line-height:.85;color:#C9A20F;white-space:nowrap;z-index:1;will-change:transform}
.fig .sh2{position:absolute;z-index:2;right:-12%;bottom:-18%;width:92%;aspect-ratio:1;border-radius:50%;background:var(--acc);will-change:transform}
.fig .sh3{position:absolute;z-index:2;left:6%;top:30%;width:38%;aspect-ratio:1;border-radius:50%;border:2px solid var(--acc);opacity:.7}
.fig img{position:absolute;z-index:3;bottom:0;left:50%;transform:translateX(-50%);height:94%;width:auto;max-width:none;filter:drop-shadow(0 30px 60px rgba(0,0,0,.45));will-change:transform}
.fig::after{content:"";position:absolute;left:0;right:0;bottom:0;height:30%;z-index:4;background:linear-gradient(180deg,transparent,#111214 92%)}
.fig .tag{position:absolute;z-index:5;left:var(--gut);bottom:22px;font-family:var(--mo);font-size:11px;letter-spacing:.2em;text-transform:uppercase}
.fig .tag i{display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--acc);margin-right:10px}
@media(min-width:960px){.stage{min-height:min(860px,100vh)}.hero{position:static;grid-template-columns:6fr 6fr;align-items:center;min-height:min(760px,90vh);padding-top:24px}
.hero>div:first-child{position:relative;z-index:6}.fig{position:absolute;right:0;top:0;bottom:0;width:54%;height:auto;margin:0}.fig img{height:90%;left:56%}
.fig .wd{top:15%;left:52%;font-size:clamp(150px,15vw,260px)}.fig .sh2{width:70%;right:-16%;bottom:-30%}}
section.w{padding-top:clamp(56px,8vw,112px);padding-bottom:clamp(56px,8vw,112px);background:linear-gradient(var(--ln),var(--ln)) no-repeat center bottom/calc(100% - 2*var(--gut)) 1px}
.sh{display:grid;gap:18px;margin-bottom:40px}
.sh h2{font-family:var(--ar);font-weight:600;font-size:clamp(28px,3.6vw,48px);line-height:1.05;letter-spacing:-.025em;max-width:20ch}
.sh h2 b{font-weight:600;color:var(--acc)}
@media(min-width:960px){.sh{grid-template-columns:4fr 8fr;align-items:start}}
.dor p{font-size:clamp(20px,2.2vw,28px);line-height:1.35;letter-spacing:-.01em;max-width:34ch;color:#DCDDE0}.dor p+p{margin-top:22px;color:var(--gr)}
.orbw{margin:0 calc(-1*var(--gut));padding:0 4px}
.orb{display:block;width:100%;max-width:1040px;margin:0 auto;height:auto}
.orb .on{font-family:var(--mo);font-size:20px;fill:#F1F0ED}.orb .ol{font-family:var(--ar);font-weight:500;font-size:26px;fill:#C9CCD1}
.orb .oc{font-family:var(--an);font-size:64px;fill:#15161A;letter-spacing:.02em}.orb .os{font-family:var(--mo);font-size:15px;fill:#15161A;letter-spacing:.2em}
@media(max-width:700px){.orb .ol{display:none}.orb .on{font-size:24px}}
.leg{display:flex;flex-wrap:wrap;gap:10px 28px;justify-content:center;margin-top:28px}
.leg span{font-family:var(--mo);font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--gr)}
.leg i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:10px;border:2px solid}
.grp{display:grid;gap:22px;padding:44px 0;border-top:1px solid var(--ln)}.grp:last-child{border-bottom:1px solid var(--ln)}
.grp .gh .n{font-family:var(--mo);font-size:13px;color:var(--acc)}
.grp .gh h3{font-family:var(--an);font-weight:400;font-size:clamp(48px,7vw,104px);line-height:.95;text-transform:uppercase;margin-top:8px}
.grp .gh p{color:var(--gr);margin-top:12px;max-width:30ch}
.grp ol li{display:grid;grid-template-columns:48px 1fr;gap:4px 12px;padding:18px 0;border-top:1px solid #23252A}.grp ol li:first-child{border-top:0;padding-top:0}
.grp ol li span{font-family:var(--mo);font-size:13px;color:var(--gr);padding-top:5px}
.grp ol li b{font-weight:600;font-size:clamp(19px,1.8vw,23px)}.grp ol li p{grid-column:2;color:#B9BCC2;max-width:52ch}
@media(min-width:960px){.grp{grid-template-columns:5fr 7fr;gap:40px}}
.steps{display:grid}.steps li{padding:26px 0;border-top:1px solid var(--ln)}
.steps li b{display:block;font-family:var(--an);font-weight:400;font-size:56px;line-height:1;color:var(--acc);margin-bottom:14px}.steps li p{color:#C9CCD1;max-width:30ch}
@media(min-width:960px){.steps{grid-template-columns:repeat(3,1fr);gap:40px}}
.rows li{display:grid;grid-template-columns:64px 1fr;gap:12px;padding:22px 0;border-top:1px solid var(--ln);font-size:clamp(18px,1.8vw,24px);line-height:1.3}
.rows li:last-child{border-bottom:1px solid var(--ln)}.rows li span{font-family:var(--mo);font-size:13px;color:var(--acc);padding-top:6px}
.rows.no li span{color:var(--gr)}
.cl li{border-top:1px solid var(--ln)}.cl li:last-child{border-bottom:1px solid var(--ln)}
.cl a{display:grid;grid-template-columns:1fr auto;gap:4px 16px;padding:24px 0;text-decoration:none;align-items:baseline}
.cl .t{font-family:var(--an);font-size:clamp(30px,4.4vw,60px);line-height:1;text-transform:uppercase;transition:color .2s}
.cl .d{font-family:var(--mo);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--gr);text-align:right}
.cl a:hover .t{color:var(--acc)}
@media(max-width:600px){.cl a{grid-template-columns:1fr}.cl .d{text-align:left}}
.note{margin-top:24px;color:var(--gr);font-size:15px;max-width:60ch}
.faq details{border-top:1px solid var(--ln)}.faq details:last-child{border-bottom:1px solid var(--ln)}
.faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:20px;padding:22px 0;font-weight:600;font-size:clamp(18px,1.8vw,22px)}
.faq summary::-webkit-details-marker{display:none}.faq summary::after{content:"+";font-family:var(--mo);color:var(--gr)}
.faq details[open] summary::after{content:"–"}.faq .a{padding:0 0 24px;color:#C9CCD1;max-width:60ch}
.fin{position:relative;overflow:hidden;background:none}
.fin h2{font-family:var(--an);font-weight:400;font-size:clamp(48px,9vw,140px);line-height:.95;text-transform:uppercase;position:relative;z-index:2}
.fin h2 span{color:var(--acc)}.fin .cta,.fin .mo{position:relative;z-index:2}
.fin img{display:none}
@media(min-width:960px){.fin img{display:block;position:absolute;right:var(--gut);bottom:0;height:88%;width:auto;z-index:1;opacity:.95;-webkit-mask-image:linear-gradient(180deg,#000 70%,transparent);mask-image:linear-gradient(180deg,#000 70%,transparent)}}
footer.w{padding-top:40px;padding-bottom:56px;display:grid;gap:14px;background:linear-gradient(var(--ln),var(--ln)) no-repeat center top/calc(100% - 2*var(--gut)) 1px}
footer p{font-family:var(--mo);font-size:12px;letter-spacing:.06em;color:var(--gr);max-width:80ch;line-height:1.7}
@media(prefers-reduced-motion:no-preference){.hero>div:first-child{animation:up .8s cubic-bezier(.2,.8,.2,1) both}@keyframes up{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}}
""".replace('GRAIN', GRAIN)

JS = ('<script>(function(){if(matchMedia("(prefers-reduced-motion: reduce)").matches)return;var f=document.querySelector(".fig");if(!f)return;'
      'var w=f.querySelector(".wd"),s=f.querySelector(".sh2"),i=f.querySelector("img"),t=0;function u(){t=0;var y=Math.min(scrollY,900);'
      'w.style.transform="translate(-50%,"+(y*.35)+"px)";s.style.transform="translateY("+(y*.18)+"px)";i.style.transform="translate(-50%,"+(y*-.06)+"px)"}'
      'addEventListener("scroll",function(){if(!t){t=1;requestAnimationFrame(u)}},{passive:true})})();</script>')

MSG = 'Oi, Lindson! Quero conversar sobre a gestão completa para o meu negócio.'
# Prova: só projetos no ar listados em agencia/processos/mini-site-cliente.md (Clientes ativos). Sem número, sem depoimento.
CLI = [('Real Time', 'site + bio · no ar', 'https://realtimeslz.pages.dev'),
       ('Clínica Dra. Jaci Cunha', 'site + bio · no ar', 'https://drajacicunha.pages.dev'),
       ('Tribuna 98', 'bio · no ar', 'https://tribuna98.pages.dev'),
       ('Rafael Imports', 'bio · no ar', 'https://rafaelimports.pages.dev'),
       ('Desentupidora SF', 'bio · no ar', 'https://desentupidorasf.pages.dev')]
FAQ = [('Preciso contratar os 14 serviços?', 'A gestão completa é a estrutura inteira. Na conversa a gente vê o que o seu negócio já tem e por onde começar.'),
       ('Quanto custa?', 'O valor sai na conversa, depois de entender o tamanho do seu negócio e o que já existe.'),
       ('Vocês garantem vendas ou seguidores?', 'Não. Ninguém sério pode prometer isso. O que a gente garante é a estrutura funcionando e tudo visível no seu painel.'),
       ('Eu preciso aparecer nos vídeos e na live?', 'Ajuda muito, porque o cliente confia em quem mostra o rosto. A gente prepara roteiro e pauta para ficar simples.'),
       ('Como eu acompanho o trabalho?', 'Pelo Painel do cliente: o que foi feito, o que vai sair e o que falta você aprovar, num lugar só.'),
       ('Vocês atendem fora de São Luís?', 'O trabalho é feito à distância. A assessoria de imprensa e a live dependem da sua cidade; isso a gente combina na conversa.')]


def build():
    hero = ('<div class="stage"><header class="w"><a class="lk" href="./"><b>AL KÁNTARA<i>.</i></b><span>GESTÃO COMPLETA · POR LINDSON ALMEIDA</span></a>'
            f'<a class="top-wa" href="{wa(MSG)}">WhatsApp</a></header>'
            '<div class="hero w"><div><p class="mo">Gestão completa · 14 frentes · 1 time</p>'
            '<h1>Seu negócio no <b>centro</b>. A estrutura inteira em volta.</h1>'
            '<p class="sub">Você não precisa ser social media, programador e vendedor ao mesmo tempo. Um time cuida do Instagram ao robô do WhatsApp, e você acompanha tudo num painel.</p>'
            f'<div class="cta"><a class="btn" href="{wa(MSG)}">Quero a estrutura<i>→</i></a><a class="ln" href="#estrutura">Ver as 14 frentes</a></div>'
            '<p class="proof">Sites no ar de <b>Real Time</b>, <b>Dra. Jaci Cunha</b>, <b>Tribuna 98</b> e outros</p></div>'
            '<div class="fig"><span class="wd" aria-hidden="true">GESTÃO</span><span class="sh2" aria-hidden="true"></span><span class="sh3" aria-hidden="true"></span>'
            '<img src="img/hero.webp" alt="Lindson Almeida, responsável pela gestão" width="699" height="1049" fetchpriority="high">'
            '<p class="tag"><i></i>por Lindson Almeida</p></div></div></div>')
    dor = ('<section class="w"><div class="sh"><p class="mo">O problema</p><div class="dor">'
           '<p>Um faz o post, outro o site, outro o anúncio. Ninguém conversa com ninguém, e quem amarra tudo é você.</p>'
           '<p>O cliente chama no WhatsApp de noite e ninguém responde. O perfil fica parado na semana corrida. E você nunca sabe o que foi feito.</p></div></div></section>')
    est = ('<section class="w" id="estrutura"><div class="sh"><p class="mo">A estrutura</p><h2>14 frentes. Um centro: <b>o seu cliente</b>.</h2></div>'
           f'<div class="orbw">{orbit()}</div><div class="leg">' +
           ''.join(f'<span><i style="border-color:{TOM[g[1]]}"></i>{g[1]}</span>' for g in GR) + '</div></section>')
    grs = ''
    for num, nm, fr, ns in GR:
        grs += (f'<div class="grp"><div class="gh"><span class="n">{num} / 04</span><h3>{nm}</h3><p>{e(fr)}</p></div><ol>' +
                ''.join(f'<li><span>{n:02d}</span><b>{e(SV[n][0])}</b><p>{e(SV[n][1])}</p></li>' for n in ns) + '</ol></div>')
    serv = f'<section class="w"><div class="sh"><p class="mo">O que entra</p><h2>Cada frente com um trabalho claro.</h2></div><div>{grs}</div></section>'
    steps = ('<section class="w"><div class="sh"><p class="mo">Como funciona</p><h2>Três passos. Você só aprova.</h2></div><ol class="steps">'
             '<li><b>01</b><p>Uma conversa no WhatsApp para entender o seu negócio e o que já existe.</p></li>'
             '<li><b>02</b><p>A gente monta a estrutura: perfil, site, robôs, painel e o plano de conteúdo.</p></li>'
             '<li><b>03</b><p>O time executa toda semana. Você aprova no painel e vê tudo o que foi feito.</p></li></ol></section>')
    pra = ('<section class="w"><div class="sh"><p class="mo">Para quem é</p><div><ol class="rows">'
           '<li><span>✓</span>Dono de negócio local que vive no balcão e no WhatsApp</li>'
           '<li><span>✓</span>Quem já pagou social media que só postava e quer uma estrutura inteira</li>'
           '<li><span>✓</span>Profissional que quer mostrar o rosto e ser lembrado na cidade</li></ol>'
           '<ol class="rows no" style="margin-top:36px"><li><span>×</span>Não é para quem procura promessa de venda rápida ou seguidor comprado</li></ol></div></div></section>')
    prova = ('<section class="w"><div class="sh"><p class="mo">Projetos no ar</p><h2>Trabalho que você pode abrir agora.</h2></div><ul class="cl">' +
             ''.join(f'<li><a href="{u}" target="_blank" rel="noopener"><span class="t">{e(n)}</span><span class="d">{e(d)} ↗</span></a></li>' for n, d, u in CLI) +
             '</ul><p class="note">Links públicos dos sites e bios feitos pela equipe. Sem números inventados e sem depoimento pedido.</p></section>')
    faq = ('<section class="w faq"><div class="sh"><p class="mo">Perguntas</p><div>' +
           ''.join(f'<details><summary>{e(q)}</summary><div class="a">{e(a)}</div></details>' for q, a in FAQ) + '</div></div></section>')
    fin = ('<section class="w fin"><p class="mo" style="margin-bottom:24px">Valor na conversa</p><h2>A estrutura<br>inteira.<br><span>Você no centro.</span></h2>'
           f'<div class="cta"><a class="btn" href="{wa(MSG)}">Chamar no WhatsApp<i>→</i></a></div>'
           '<img src="img/fim.webp" alt="" width="623" height="977" loading="lazy"></section>')
    foot = ('<footer class="w"><p>Nenhum serviço promete venda, seguidor ou resultado. Valores combinados na conversa.</p>'
            '<p>Al Kántara Group · por Lindson Almeida · São Luís - MA</p></footer>')
    t = 'Gestão completa · Al Kántara Group'
    d = 'O seu negócio no centro e 14 frentes em volta: Instagram, robôs, sites, tráfego, imprensa e vendas. Valor na conversa.'
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(t)}</title><meta name="description" content="{e(d)}"><meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(d)}">'
            f'<meta name="theme-color" content="#111214">{FONTS}<style>{CSS}</style></head><body>'
            + hero + dor + est + serv + steps + pra + prova + faq + fin + foot + JS + '</body></html>')

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w').write(build())
print('ok', OUT)
