# Landings da linha de entrada para vereadores (conta Zuleide, 07/12/2026).
# Fonte aqui (repo lindson); saida em CentralLindsonALmeida/produtos/landing/vereador/ (rota publica /produtos/landing/*).
# Identidade: ../identidade (grafite/creme, Anton/Archivo/Plex Mono, cor do partido como 1 detalhe, "por Lindson Almeida").
# Referencias: Eurasia Group Top Risks (lista numerada), Pentagram Coqual (numero heroi), The Economist 2018 (1 cor so).
# v2 (07/12/2026, conta Zuleide): camadas (forma viva + palavra Anton gigante atras + recorte do Lindson na frente + degrade + grao),
# cor viva por produto, fotos de estudio do lote 26/11. v1 salva em .../vereador/v1/. Ver TEMPLATE.md.
# Uso: python3 gerar_landing.py [pasta_saida]
import html, os, sys, urllib.parse
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'identidade'))
import gerar as ID  # sym() e P

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/centrallindsonalmeida/produtos/landing/vereador'
WA = '5598985621808'
BASE = '/produtos/landing/vereador/'
ACC = ID.PARTY
COR = {'hub': '#F5C518', 'radar': '#FF5A1F', 'mapa': '#4D82FF', 'alerta': '#FFC21A', 'prestacao': '#22D47E', 'plano': '#FF3D7F'}
# 07/12/2026 (Zuleide): 5º produto, Plano de Comunicação do Mandato · 90 dias (magenta, cor nova da linha).
ID.P.setdefault('plano', dict(nome='Plano de 90 dias', a='PLANO', b='DE 90 DIAS'))
ID.SYMW.setdefault('plano', 96)
FOTO = {'hub': 'hub', 'radar': 'radar', 'mapa': 'mapa', 'alerta': 'alerta', 'prestacao': 'prestacao', 'plano': 'plano'}
WORD = {'hub': 'CADEIRA', 'radar': 'RADAR', 'mapa': 'MAPA', 'alerta': 'ALERTA', 'prestacao': 'MANDATO', 'plano': '90'}
IMG = BASE + 'img/'


def e(s):
    import re
    return re.sub(r'(\d) (h|min)\b', r'\1&nbsp;\2', html.escape(s, quote=True)).replace('R$ ', 'R$&nbsp;')


def wa(msg): return f'https://wa.me/{WA}?text=' + urllib.parse.quote(msg)


def symsvg(k, h=40, fg='#F1F0ED', seal=False):
    if k == 'plano':  # 3 marcos do trimestre num traço (família ponto + traço 2 px)
        a = f'stroke="{fg}" stroke-width="2"'
        g = f'<line x1="8" y1="32" x2="88" y2="32" {a}/>' + ''.join(f'<circle cx="{x}" cy="32" r="{5 if i < 2 else 0}" fill="{fg}"/>' for i, x in enumerate((8, 48)))
        g += f'<circle cx="88" cy="32" r="6" fill="{ID.PARTY}"/>'
        return f'<svg class="sym" viewBox="0 0 96 64" height="{h}" aria-hidden="true">{g}</svg>'
    w = ID.SYMW[k] if hasattr(ID, 'SYMW') else 90
    return (f'<svg class="sym" viewBox="0 0 {w} 64" height="{h}" aria-hidden="true">{ID.sym(k, fg, 0, 0, 1, seal)}</svg>')


PROD = {
  'radar': dict(
    slug='radar-da-cadeira', ordem='01', etiqueta='Inteligência de chapa · dado oficial do TSE',
    h1='Quantos votos separam você do <b>suplente</b>?',
    sub='Tem suplente da sua chapa de olho na sua vaga. Em 72 h você recebe a conta pronta, com dado oficial do TSE, e sabe quem acompanhar até 2028.',
    dor=['Você sabe quantos votos teve. Quase ninguém sabe quantos votos separam a cadeira do 1º suplente da mesma chapa.',
         'O resultado do TSE é público, mas vem em tabela crua. Fazer a conta da chapa e comparar nome por nome toma dias.'],
    rec=['A conta da sua chapa em 2024, com dado oficial do TSE', 'Quantos votos faltam para cada suplente',
         'Os 3 nomes mais perto da sua vaga, só com informação pública', '3 leituras do que isso muda para o seu mandato'],
    passos=['Você confirma a cidade e o partido no WhatsApp.', 'A gente cruza o resultado oficial do TSE da sua chapa.',
            'Você recebe o PDF de 8 a 10 páginas no prazo escolhido.'],
    tiers=[('Normal', '72 h', 'a partir de', 'R$ 297', ''), ('Prioridade', '48 h', 'a partir de', 'R$ 347', ''), ('Urgente', '24 h', 'a partir de', 'R$ 397', '')],
    msg='Oi, Lindson! Quero o Radar da Cadeira ({p}).', credito=True,
    faq=[('De onde vêm os números?', 'Do resultado oficial do TSE da eleição municipal de 2024, com a fonte em cada página.'),
         ('Vocês falam de eleitor?', 'Não. Só dado público de candidato e notícia publicada. Nenhum dado de eleitor.'),
         ('Isso garante a minha reeleição?', 'Não. É uma leitura da sua chapa para você decidir melhor. Ninguém pode prometer voto.'),
         ('E se eu fechar a gestão depois?', 'O valor pago vira crédito na gestão completa se você fechar em até 30 dias.')]),
  'mapa': dict(
    slug='mapa-da-camara', ordem='02', etiqueta='A Câmara inteira numa página',
    h1='Onde você está na <b>fila</b> da Câmara?',
    sub='Ninguém te mostra a Câmara inteira de uma vez. Em 48 h você recebe quem está em cada cadeira, quem está mais frágil e o seu lugar na fila, para decidir com quem conversar.',
    dor=['Cada vereador olha só para a própria votação. A força de cada cadeira da Casa fica no escuro.',
         'Sem esse quadro, alianças e conversas são feitas no achismo.'],
    rec=['Todos os eleitos e suplentes da sua Câmara', 'Quem tem a cadeira mais frágil', 'Em que lugar você está nessa fila',
         'PDF de 4 a 6 páginas, com a fonte do TSE em cada quadro'],
    passos=['Você diz a cidade no WhatsApp.', 'A gente organiza o resultado oficial do TSE da Câmara inteira.',
            'Você recebe o Mapa no prazo escolhido.'],
    tiers=[('Normal', '48 h', 'a partir de', 'R$ 197', ''), ('Urgente', '24 h', 'a partir de', 'R$ 247', '')],
    msg='Oi, Lindson! Quero o Mapa da Câmara ({p}).', credito=True,
    faq=[('O Mapa mostra redes sociais dos vereadores?', 'Não. Ele mostra votos, partidos e suplência, com dado oficial do TSE.'),
         ('Posso levar junto com o Radar?', 'Pode. É só pedir os dois na mesma mensagem.'),
         ('Isso garante algum resultado?', 'Não. É um retrato da Casa para você decidir com mais informação.'),
         ('E se eu fechar a gestão depois?', 'O valor pago vira crédito na gestão completa se você fechar em até 30 dias.')]),
  'alerta': dict(
    slug='alerta-da-cidade', ordem='03', etiqueta='Toda segunda, no seu WhatsApp',
    h1='O que falaram de <b>você</b> esta semana?',
    sub='O que sai sobre você e os rivais se perde na semana. Toda segunda, no seu WhatsApp, chega o resumo com uma linha do que fazer, e você entra na sessão já informado.',
    dor=['Notícia sobre você, sobre a Câmara e sobre quem quer a sua vaga sai todo dia, em sites diferentes.',
         'Quando chega até você, muitas vezes já virou assunto na sessão.'],
    rec=['Toda segunda, o que saiu sobre você, os rivais e a Câmara', 'Uma linha dizendo o que fazer com isso',
         'Tudo guardado num painel só seu', 'Plano trimestral ou anual'],
    passos=['Você diz a cidade e os nomes que quer acompanhar.', 'A gente monta as buscas e lê o que saiu na semana.',
            'Toda segunda o resumo chega no seu WhatsApp.'],
    tiers=[('Trimestral', '3 meses', 'a partir de', 'R$ 297', '/trimestre'), ('Anual', '12 meses', 'a partir de', 'R$ 970', '/ano'),
           ('Alerta + Conversa', '30 min por mês com o Lindson', '', 'sob consulta', '')],
    msg='Oi, Lindson! Quero o Alerta da Cidade ({p}).', credito=False,
    faq=[('Quando chega a primeira edição?', 'Na segunda-feira seguinte à contratação.'),
         ('Posso repassar o resumo?', 'O resumo é para você. Se for repassar, fale antes com a gente: aí ele vira comunicação sua.'),
         ('Quais são os planos?', 'Trimestral (3 meses) ou anual (12 meses). Dá para pagar parcelado no Pix ou no boleto.'),
         ('O que é o Alerta + Conversa?', 'O Alerta com 30 minutos por mês de conversa com o Lindson sobre o que saiu. Valor na conversa.')]),
  'prestacao': dict(
    slug='prestacao-do-mandato', ordem='04', etiqueta='Em validação jurídica · lista de espera',
    h1='Seu mandato chegando a quem <b>pediu</b> para receber',
    sub='O que você faz no mandato não chega a quem quer acompanhar. Estamos validando com advogado eleitoral um canal de prestação de contas no WhatsApp, só para quem autorizou.',
    dor=['O trabalho do mandato some no meio de tanta mensagem.', 'Mandar para lista sem consentimento é risco. Por isso este produto ainda não está à venda.'],
    rec=['Envio mensal só para quem autorizou o gabinete', 'Cada resposta registrada', 'Relatório do mês: quem respondeu e o quê',
         'Opção de saída em toda mensagem'],
    passos=['Você entra na lista de espera.', 'A gente conclui a validação jurídica (LGPD e regras eleitorais).',
            'Você é avisado antes de todo mundo, com as condições.'],
    tiers=[], msg='Oi, Lindson! Quero entrar na lista de espera da Prestação do Mandato.', credito=False,
    faq=[('Por que ainda não vende?', 'Porque envio de mensagem do mandato tem regra de LGPD e da Justiça Eleitoral. Só abrimos depois do parecer do advogado.'),
         ('Vocês fornecem lista de contatos?', 'Nunca. Só a lista que o próprio gabinete já tem, com consentimento.'),
         ('Quanto vai custar?', 'O valor sai junto com a abertura. Quem está na lista fica sabendo primeiro.')]),
  'plano': dict(
    slug='plano-90-dias', ordem='05', etiqueta='Estratégia de comunicação · PDF de 19 páginas',
    h1='Seu mandato em <b>90 dias</b>, no papel.',
    sub='O mandato trabalha todo dia, mas a comunicação vai no improviso. Em 5 dias úteis você recebe o plano dos próximos 90 dias: o que dizer, como e quando, para a sua equipe executar.',
    dor=['A agenda do gabinete enche a semana. O que comunicar fica para a última hora, e o trabalho real não aparece.',
         'Sem um plano, cada post é uma decisão nova. A prestação de contas vira lembrança, não rotina.'],
    rec=['Posicionamento do mandato numa frase que a equipe repete', '4 linhas de conteúdo ligadas às pautas reais do seu mandato',
         'Calendário de 90 dias, semana a semana', 'Roteiro mensal de prestação de contas, só com ações conferidas',
         'Uma métrica por mês para saber se a comunicação está chegando', 'PDF de 19 páginas na cor do seu partido'],
    passos=['Você responde 6 perguntas no WhatsApp sobre o mandato.', 'A gente lê o seu trabalho público (Câmara, notícias, perfil) e monta o plano.',
            'Em 5 dias úteis você recebe o PDF e 30 minutos de conversa para tirar dúvidas.'],
    tiers=[('Plano 90 dias', '5 dias úteis', 'a partir de', 'R$ 497', '')],
    msg='Oi, Lindson! Quero o Plano de 90 dias do mandato.', credito=False,
    faq=[('Vocês postam por mim?', 'Não. O plano é para a sua equipe executar. Se quiser que a gente execute, isso é a gestão completa, e a conversa é outra.'),
         ('Isso garante votos ou seguidores?', 'Não. Ninguém pode prometer voto nem crescimento. O plano organiza a comunicação do mandato e a prestação de contas.'),
         ('Serve para pré-campanha?', 'O plano é de mandato e prestação de contas. Nada nele pede voto. Regras de pré-campanha, sempre com o seu advogado eleitoral.'),
         ('De onde vêm as ações da prestação de contas?', 'Só do que é público e conferido: site da Câmara, sistema de proposições e notícia publicada. Nada inventado.')]),
}

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">')

CSS = """
:root{--g:#111214;--g2:#1A1C1F;--cr:#F1F0ED;--ink:#15161A;--gr:#9AA0A8;--ln:#2F3238;--acc:%s;
--an:'Anton',Impact,'Arial Narrow',sans-serif;--ar:'Archivo',system-ui,sans-serif;--mo:'IBM Plex Mono',ui-monospace,monospace;--gut:clamp(16px,5vw,96px)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%%}
body{margin:0;background:var(--g);color:var(--cr);font-family:var(--ar);font-size:17px;line-height:1.55;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit}h1,h2,h3,p,ol,ul{margin:0;padding:0}li{list-style:none}
.w{max-width:1280px;margin:0 auto;padding:0 var(--gut)}
.mo{font-family:var(--mo);font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--gr)}
header.w{display:flex;justify-content:space-between;align-items:center;padding-top:28px;padding-bottom:28px;gap:16px}
.lk{display:flex;align-items:center;gap:14px;text-decoration:none}
.lk b{font-family:var(--an);font-weight:400;font-size:26px;letter-spacing:.02em;line-height:1}
.lk span{display:block;font-family:var(--mo);font-size:10px;letter-spacing:.3em;color:var(--gr);margin-top:4px}
.top-wa{font-family:var(--mo);font-size:12px;letter-spacing:.16em;text-transform:uppercase;text-decoration:none;border-bottom:1px solid var(--gr);padding-bottom:3px;white-space:nowrap}
.hero{padding-top:clamp(40px,9vw,120px);padding-bottom:clamp(56px,9vw,120px);display:grid;grid-template-columns:1fr;gap:40px;background:linear-gradient(var(--ln),var(--ln)) no-repeat center bottom/calc(100%% - 2*var(--gut)) 1px}
.hero h1{font-family:var(--ar);font-weight:600;font-size:clamp(40px,7.4vw,104px);line-height:1;letter-spacing:-.035em;max-width:14.5ch;margin-top:22px}
.hero h1 b{font-weight:600;color:var(--cr);box-shadow:inset 0 -.09em 0 var(--acc)}
.hero p.sub{font-size:clamp(18px,1.6vw,21px);color:#C9CCD1;max-width:44ch;margin-top:26px}
.cta{display:flex;flex-wrap:wrap;gap:22px;align-items:center;margin-top:38px}
.btn{display:inline-flex;justify-content:space-between;align-items:center;gap:40px;min-height:60px;padding:0 24px;background:var(--cr);color:var(--ink);text-decoration:none;font-weight:600;font-size:18px;transition:background .2s}
.btn:hover{background:#fff}.btn i{font-style:normal;font-size:22px;transition:transform .2s}.btn:hover i{transform:translateX(4px)}
.ln{font-family:var(--mo);font-size:12px;letter-spacing:.16em;text-transform:uppercase;text-decoration:none;border-bottom:1px solid var(--ln);padding-bottom:3px;color:var(--gr)}
.big{display:none}
@media(min-width:960px){.hero{grid-template-columns:7fr 5fr;align-items:end}.big{display:flex;justify-content:flex-end;width:100%%}.big svg{width:100%%;max-width:440px;height:auto}.big svg path,.big svg line{vector-effect:non-scaling-stroke;stroke-width:3}.big svg circle[fill=none]{vector-effect:non-scaling-stroke;stroke-width:3}}
section.w{padding-top:clamp(56px,8vw,112px);padding-bottom:clamp(56px,8vw,112px);background:linear-gradient(var(--ln),var(--ln)) no-repeat center bottom/calc(100%% - 2*var(--gut)) 1px}
.sh{display:grid;grid-template-columns:1fr;gap:18px;margin-bottom:40px}
.sh h2{font-family:var(--ar);font-weight:600;font-size:clamp(28px,3.6vw,48px);line-height:1.05;letter-spacing:-.025em;max-width:20ch}
@media(min-width:960px){.sh{grid-template-columns:4fr 8fr;align-items:start}}
.dor p{font-size:clamp(20px,2.2vw,28px);line-height:1.35;letter-spacing:-.01em;max-width:34ch;color:#DCDDE0}
.dor p+p{margin-top:22px;color:var(--gr)}
.rows li{display:grid;grid-template-columns:64px 1fr;gap:12px;padding:22px 0;border-top:1px solid var(--ln);font-size:clamp(18px,1.8vw,24px);line-height:1.3}
.rows li:last-child{border-bottom:1px solid var(--ln)}
.rows li span{font-family:var(--mo);font-size:13px;color:var(--gr);padding-top:6px}
.steps{display:grid;grid-template-columns:1fr;gap:0}
.steps li{padding:26px 0;border-top:1px solid var(--ln)}
.steps li b{display:block;font-family:var(--an);font-weight:400;font-size:56px;line-height:1;color:var(--cr);margin-bottom:14px}
.steps li p{color:#C9CCD1;max-width:30ch}
@media(min-width:960px){.steps{grid-template-columns:repeat(3,1fr);gap:40px}}
.tiers li{display:grid;grid-template-columns:1fr auto;gap:8px 20px;align-items:center;padding:24px 0;border-top:1px solid var(--ln);position:relative}
.tiers li:last-child{border-bottom:1px solid var(--ln)}
.tiers .nm{font-size:clamp(20px,2vw,26px);font-weight:600}.tiers .nm small{display:block;font-family:var(--mo);font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--gr);font-weight:400;margin-top:6px}
.tiers .pr{text-align:right;white-space:nowrap}.tiers .pr em{font-style:normal;color:var(--gr);font-size:15px;margin-right:8px}
.tiers .pr strong{font-family:var(--an);font-weight:400;font-size:clamp(34px,4vw,52px);letter-spacing:.01em;line-height:1}
.tiers .pr .per{font-size:16px;margin-left:2px}.tiers .pr .sc{font-size:20px;color:var(--gr)}
.tiers .go{grid-column:1/-1;justify-self:start;font-family:var(--mo);font-size:12px;letter-spacing:.16em;text-transform:uppercase;text-decoration:none;border-bottom:1px solid var(--cr);padding-bottom:3px}
.tiers li.first::before{content:"";position:absolute;left:-18px;top:36px;width:8px;height:8px;border-radius:50%%;background:var(--acc)}
@media(min-width:960px){.tiers li{grid-template-columns:5fr 4fr 3fr}.tiers .go{grid-column:auto;justify-self:end}}
.note{margin-top:28px;margin-left:0;color:var(--gr);font-size:15px;max-width:60ch}
.faq details{border-top:1px solid var(--ln)}.faq details:last-child{border-bottom:1px solid var(--ln)}
.faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:20px;padding:22px 0;font-weight:600;font-size:clamp(18px,1.8vw,22px)}
.faq summary::-webkit-details-marker{display:none}.faq summary::after{content:"+";font-family:var(--mo);color:var(--gr)}
.faq details[open] summary::after{content:"–"}.faq .a{padding:0 0 24px;color:#C9CCD1;max-width:60ch}
.fin{background:none;padding-bottom:clamp(72px,10vw,140px)}
.fin h2{font-family:var(--an);font-weight:400;font-size:clamp(48px,9vw,140px);line-height:.95;letter-spacing:.005em;text-transform:uppercase}
footer.w{padding-top:40px;padding-bottom:56px;background:linear-gradient(var(--ln),var(--ln)) no-repeat center top/calc(100%% - 2*var(--gut)) 1px;display:grid;gap:14px}
footer p{font-family:var(--mo);font-size:12px;letter-spacing:.06em;color:var(--gr);max-width:80ch;line-height:1.7}
.list li{border-top:1px solid var(--ln)}.list li:last-child{border-bottom:1px solid var(--ln)}
.list a{display:grid;grid-template-columns:44px 1fr;gap:6px 16px;padding:30px 0;text-decoration:none;align-items:center}
.list .n{font-family:var(--mo);font-size:13px;color:var(--gr)}
.list .t{font-family:var(--an);font-size:clamp(40px,7vw,96px);line-height:1;text-transform:uppercase;letter-spacing:.005em;transition:color .2s}
.list .d{grid-column:2;color:var(--gr);max-width:52ch}.list .p{grid-column:2;font-family:var(--mo);font-size:12px;letter-spacing:.14em;text-transform:uppercase}
.list a:hover .t{color:#fff}.list a:hover .n{color:var(--acc)}
@media(min-width:960px){.list a{grid-template-columns:80px 7fr 4fr 3fr}.list .d,.list .p{grid-column:auto}.list .p{text-align:right}}
@media(prefers-reduced-motion:no-preference){.hero>*{animation:up .8s cubic-bezier(.2,.8,.2,1) both}.hero>*:nth-child(2){animation-delay:.12s}@keyframes up{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}}

.hero h1 b{color:var(--ink);background:var(--acc);box-shadow:none;padding:0 .12em;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.btn{background:var(--acc);color:var(--ink)}.btn:hover{background:#fff}
.steps li b,.tiers .pr strong,.rows li span{color:var(--acc)}
.tiers li.first::before{background:var(--acc)}
.stage{position:relative;overflow:hidden;isolation:isolate;background:radial-gradient(120%% 80%% at 78%% 30%%,color-mix(in srgb,var(--acc) 26%%,transparent),transparent 60%%),linear-gradient(180deg,#16171A 0%%,#111214 100%%)}
.stage::after{content:"";position:absolute;inset:0;z-index:5;pointer-events:none;opacity:.09;mix-blend-mode:overlay;background-image:url("data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%%3E%%3Cfilter id='n'%%3E%%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%%3E%%3C/filter%%3E%%3Crect width='100%%25' height='100%%25' filter='url(%%23n)'/%%3E%%3C/svg%%3E")}
.stage .hero{position:relative;z-index:4;background:none}
.fig{position:relative;height:min(118vw,560px);margin:0 calc(-1*var(--gut));overflow:hidden}
.fig .wd{position:absolute;left:50%%;top:6%%;transform:translateX(-50%%);font-family:var(--an);font-size:clamp(120px,34vw,360px);line-height:.85;color:transparent;-webkit-text-stroke:0;color:color-mix(in srgb,var(--acc) 88%%,#000);white-space:nowrap;letter-spacing:-.01em;z-index:1;will-change:transform}
.fig .sh2{position:absolute;z-index:2;right:-12%%;bottom:-18%%;width:92%%;aspect-ratio:1;border-radius:50%%;background:var(--acc);opacity:.95;will-change:transform}
.fig .sh3{position:absolute;z-index:2;left:6%%;top:30%%;width:38%%;aspect-ratio:1;border-radius:50%%;border:2px solid var(--acc);opacity:.7}
.fig img{position:absolute;z-index:3;bottom:0;left:50%%;transform:translateX(-50%%);height:96%%;width:auto;max-width:none;filter:drop-shadow(0 30px 60px rgba(0,0,0,.45));will-change:transform}
.fig::after{content:"";position:absolute;left:0;right:0;bottom:0;height:34%%;z-index:4;background:linear-gradient(180deg,transparent,#111214 92%%)}
.fig .tag{position:absolute;z-index:5;left:var(--gut);bottom:22px;font-family:var(--mo);font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--cr)}
.fig .tag i{display:inline-block;width:8px;height:8px;border-radius:50%%;background:var(--acc);margin-right:10px;font-style:normal}
@media(min-width:960px){.stage .hero{position:static}.stage{min-height:min(860px,100vh)}.stage .hero{grid-template-columns:6fr 6fr;align-items:center;min-height:min(780px,92vh);padding-top:40px;padding-bottom:40px}
.fig{position:absolute;right:0;top:0;bottom:0;width:56%%;height:auto;margin:0}.fig img{height:94%%;left:56%%}.fig .wd{top:8%%;left:52%%;font-size:clamp(200px,22vw,380px)}.fig .sh2{width:78%%;right:-14%%;bottom:-24%%}
.stage .hero>div:first-child{position:relative;z-index:6}.fig .wd.lg{font-size:clamp(150px,14.5vw,250px)}}
.fig .wd.lg{font-size:clamp(96px,24vw,250px)}
.fig .wd.nv{font-size:clamp(260px,78vw,560px);left:calc(50%% - .25em);top:0}
@media(min-width:960px){.fig .wd.nv{font-size:clamp(400px,40vw,640px);left:calc(56%% - .25em);top:2%%}}
.list a:hover .t{color:var(--c)}.list .n{color:var(--c)}.list .t{color:var(--cr)}
.list .sw{display:inline-block;width:10px;height:10px;border-radius:50%%;background:var(--c);margin-right:12px;vertical-align:middle}
.fin h2 span{color:var(--acc)}
.list .ph{display:none}
@media(min-width:960px){.list a{grid-template-columns:80px 7fr 4fr 3fr}}
""" % ACC

JS = ('<script>(function(){if(matchMedia("(prefers-reduced-motion: reduce)").matches)return;var f=document.querySelector(".fig");if(!f)return;'
      'var w=f.querySelector(".wd"),s=f.querySelector(".sh2"),i=f.querySelector("img"),t=0;function u(){t=0;var y=Math.min(scrollY,900);'
      'if(w)w.style.transform="translate(-50%,"+(y*.35)+"px)";if(s)s.style.transform="translateY("+(y*.18)+"px)";if(i)i.style.transform="translate(-50%,"+(y*-.06)+"px)"}'
      'addEventListener("scroll",function(){if(!t){t=1;requestAnimationFrame(u)}},{passive:true})})();</script>')


def fig(k, alt):
    return (f'<div class="fig" aria-hidden="false"><span class="wd{" lg" if len(WORD[k]) > 6 else ""}{" nv" if k == "plano" else ""}" aria-hidden="true">{WORD[k]}</span><span class="sh2" aria-hidden="true"></span>'
            f'<span class="sh3" aria-hidden="true"></span><img src="{IMG}{FOTO[k]}.webp" alt="{e(alt)}" width="1000" height="1300" fetchpriority="high">'
            f'<p class="tag"><i></i>por Lindson Almeida</p></div>')


FOOT = ('<footer class="w"><p>Dados eleitorais: resultado oficial público do TSE (eleições municipais 2024). Notícias: só o que foi publicado. '
        'Nenhum dado de eleitor. Nenhum produto promete voto, eleição ou reeleição. Garantia de 7 dias (Código de Defesa do Consumidor).</p>'
        '<p>por Lindson Almeida · São Luís - MA</p></footer>')


def page(title, desc, body, path, acc='#F5C518'):
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta property="og:title" content="{e(title)}">'
            f'<meta property="og:description" content="{e(desc)}"><meta name="theme-color" content="#111214">{FONTS}<style>{CSS}</style></head>'
            f'<body style="--acc:{acc}">{body}{FOOT}{JS}</body></html>')


def header(k=None):
    if k:
        p = ID.P[k]
        lk = f'<a class="lk" href="{BASE}">{symsvg(k, 30)}<div><b>{e(p["a"])}</b><span>{e(p["b"])}</span></div></a>'
    else:
        lk = '<a class="lk" href="./"><div><b>INTELIGÊNCIA DO MANDATO</b><span>POR LINDSON ALMEIDA</span></div></a>'
    return f'<header class="w">{lk}<a class="top-wa" href="{wa("Oi, Lindson! Quero saber dos produtos para vereador.")}">WhatsApp</a></header>'


def prod_page(k):
    d = PROD[k]; p = ID.P[k]
    first = d['tiers'][0][1] if d['tiers'] else ''
    cta_msg = d['msg'].format(p=first)
    cta_txt = 'Entrar na lista de espera' if not d['tiers'] else {'radar': 'Quero meu Radar', 'mapa': 'Quero o Mapa', 'alerta': 'Receber às segundas', 'plano': 'Quero o meu plano'}[k]
    big = fig(k, 'Lindson Almeida, estrategista de comunicação de mandato')
    hero = (f'<div class="stage"><div class="hero w"><div><p class="mo">{d["ordem"]} · {e(p["nome"])} · {e(d["etiqueta"])}</p><h1>{d["h1"]}</h1>'
            f'<p class="sub">{e(d["sub"])}</p><div class="cta"><a class="btn" href="{wa(cta_msg)}">{cta_txt}<i>→</i></a>'
            f'<a class="ln" href="#valor">{"Ver prazos e valores" if d["tiers"] else "Por que lista de espera"}</a></div></div>{big}</div></div>')
    dor = (f'<section class="w"><div class="sh"><p class="mo">O problema</p><div class="dor">' + ''.join(f'<p>{e(x)}</p>' for x in d['dor']) + '</div></div></section>')
    rec = (f'<section class="w"><div class="sh"><p class="mo">Você recebe</p><ol class="rows">' +
           ''.join(f'<li><span>{i+1:02d}</span>{e(x)}</li>' for i, x in enumerate(d['rec'])) + '</ol></div></section>')
    steps = (f'<section class="w"><div class="sh"><p class="mo">Como funciona</p><h2>Três passos. Você só confirma.</h2></div><ol class="steps">' +
             ''.join(f'<li><b>{i+1:02d}</b><p>{e(x)}</p></li>' for i, x in enumerate(d['passos'])) + '</ol></section>')
    if d['tiers']:
        rows = ''
        for i, (nm, pz, pre, val, per) in enumerate(d['tiers']):
            label = f'{nm} ({pz})' if k != 'alerta' else nm
            m = d['msg'].format(p=pz if k != 'alerta' else nm)
            pr = (f'<em>{pre}</em>' if pre else '') + (f'<strong>{e(val)}</strong><span class="per">{per}</span>' if val.startswith('R$') else f'<span class="sc">{e(val)}</span>')
            rows += (f'<li class="{"first" if i == 0 else ""}"><div class="nm">{e(nm)}<small>{e(pz)}</small></div><div class="pr">{pr}</div>'
                     f'<a class="go" href="{wa(m)}">Pedir {e(label.lower() if k != "alerta" else nm)} →</a></li>')
        note = ('O prazo conta a partir da confirmação da cidade e do partido. ' if k in ('radar', 'mapa') else '')
        if d['credito']:
            note += 'Se você fechar a gestão completa do mandato em até 30 dias, o valor pago vira crédito.'
        if k == 'plano':
            note += 'O prazo conta a partir das respostas no WhatsApp. Inclui 30 minutos de conversa depois da entrega.'
        if k == 'alerta':
            note += 'Primeira edição na segunda-feira seguinte.'
        val = (f'<section class="w" id="valor"><div class="sh"><p class="mo">Prazo e valor</p><h2>{"Um plano, um prazo." if k == "plano" else "Você escolhe o prazo." if k != "alerta" else "Você escolhe o plano."}</h2></div>'
               f'<ul class="tiers">{rows}</ul><p class="note"><span class="parc">Parcelado no Pix ou no boleto.</span> {e(note)}' + (' <a href="exemplo-plano-90-dias.pdf" target="_blank" rel="noopener">Ver um exemplo do PDF (vereador fictício) →</a>' if k == 'plano' else '') + '</p></section>')
    else:
        val = (f'<section class="w" id="valor"><div class="sh"><p class="mo">Em validação jurídica</p><h2>Ainda não está à venda.</h2></div>'
               f'<div class="dor"><p>Envio de mensagem do mandato tem regra de LGPD e da Justiça Eleitoral. A gente só abre depois do parecer de advogado eleitoral.</p>'
               f'<p>Na lista de espera você não paga nada e fica sabendo primeiro.</p></div></section>')
    faq = ('<section class="w faq"><div class="sh"><p class="mo">Perguntas</p><div>' +
           ''.join(f'<details><summary>{e(q)}</summary><div class="a">{e(a)}</div></details>' for q, a in d['faq']) + '</div></div></section>')
    fin = (f'<section class="w fin"><p class="mo" style="margin-bottom:24px">{e(p["nome"])}</p><h2>{e(p["a"])}<br><span>{e(p["b"])}</span></h2>'
           f'<div class="cta"><a class="btn" href="{wa(cta_msg)}">{cta_txt}<i>→</i></a><a class="ln" href="{BASE}">Ver a linha inteira</a></div></section>')
    body = header(k) + hero + dor + rec + steps + val + faq + fin
    return page(f'{p["nome"]} · por Lindson Almeida', d['sub'], body, d['slug'], COR[k])


def hub():
    rows = ''
    precos = {'radar': 'a partir de R$ 297 · 72 h', 'mapa': 'a partir de R$ 197 · 48 h', 'alerta': 'a partir de R$ 297/trimestre', 'prestacao': 'lista de espera', 'plano': 'a partir de R$ 497 · 5 dias úteis'}
    for k, d in PROD.items():
        p = ID.P[k]
        rows += (f'<li style="--c:{COR[k]}"><a href="{d["slug"]}/"><span class="n"><span class="sw"></span>{d["ordem"]}</span><span class="t">{e(p["nome"])}</span>'
                 f'<span class="d">{e(d["sub"].split(". ")[0])}.</span><span class="p">{e(precos[k])} →</span></a></li>')
    hero = ('<div class="stage"><div class="hero w"><div><p class="mo">Para vereadores e suplentes · dado oficial do TSE</p>'
            '<h1 style="max-width:15ch">Saiba quem quer a sua <b>cadeira</b> antes de 2028.</h1>'
            '<p class="sub">Quatro produtos de inteligência do mandato, feitos sobre o resultado oficial do TSE e o que sai na imprensa. Sem post, sem promessa de voto.</p>'
            f'<div class="cta"><a class="btn" href="radar-da-cadeira/">Começar pelo Radar<i>→</i></a><a class="ln" href="{wa("Oi, Lindson! Quero saber qual produto serve para o meu mandato.")}">Perguntar no WhatsApp</a></div></div>' + fig('hub', 'Lindson Almeida, estrategista de comunicação de mandato') + '</div></div>')
    lst = f'<section class="w"><div class="sh"><p class="mo">A linha</p><h2>Comece pelo Radar. Siga no seu ritmo.</h2></div><ol class="list">{rows}</ol></section>'
    cred = ('<section class="w"><div class="sh"><p class="mo">Crédito</p><div class="dor"><p>O que você pagar no Radar ou no Mapa vira crédito na gestão completa do mandato se você fechar em até 30 dias.</p>'
            '<p>Tudo pode ser pago parcelado no Pix ou no boleto.</p><p>O dossiê completo de 26 páginas continua sendo o nosso primeiro presente para vereador: ele não é vendido.</p></div></div></section>')
    return page('Inteligência do Mandato · por Lindson Almeida', 'Radar da Cadeira, Mapa da Câmara, Alerta da Cidade, Prestação do Mandato e Plano de 90 dias.', header() + hero + lst + cred, '')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'index.html'), 'w').write(hub())
    for k, d in PROD.items():
        os.makedirs(os.path.join(OUT, d['slug']), exist_ok=True)
        open(os.path.join(OUT, d['slug'], 'index.html'), 'w').write(prod_page(k))
    print('ok', OUT)
