# Plano de Comunicação do Mandato · 90 dias · PDF-MODELO (amostra demonstrativa)
# Conta Zuleide, 07/12/2026. Base: agencia/processos/modelo-estrategia/ (19 p. 4:5, mesma ordem de raciocínio),
# adaptado para mandato na família visual da linha de vereador (grafite/creme, Anton + Archivo + IBM Plex Mono,
# cor do vereador como acento; ref. Eurasia Group Top Risks: lista numerada; The Economist: 1 cor só; Pentagram Coqual: número herói).
# Vereadora FICTÍCIA, cidade FICTÍCIA. Nenhum número real. Fotos: Wikimedia Commons (crédito em cada página).
# Uso: python3 gerar_pdf.py  ->  plano.html ; depois node render (ver README.md)
import html
ACC = '#12A38A'  # cor do partido do vereador (fictícia neste exemplo)
NOME = 'Vereadora Helena Duarte'
CID = 'Cidade Exemplo'

def e(s): return html.escape(s)

CSS = """
@page{size:1080px 1350px;margin:0}
:root{--g:#111214;--g2:#1B1D21;--cr:#F1F0ED;--gr:#A4AAB2;--ln:#30343A;--acc:%s;
--an:'Anton',Impact,sans-serif;--ar:'Archivo',sans-serif;--mo:'IBM Plex Mono',monospace}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--g);color:var(--cr);font-family:var(--ar);-webkit-font-smoothing:antialiased}
.pg{width:1080px;height:1350px;position:relative;overflow:hidden;page-break-after:always;padding:88px 84px 140px;background:var(--g)}
.pg:last-child{page-break-after:auto}
/* grão removido no PDF (rasterizava e pesava 70 MB) */ .nograin{background-image:url("data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%%3E%%3Cfilter id='n'%%3E%%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/%%3E%%3C/filter%%3E%%3Crect width='100%%25' height='100%%25' filter='url(%%23n)'/%%3E%%3C/svg%%3E")}
.hd{display:flex;justify-content:space-between;align-items:center;gap:30px;white-space:nowrap;font-family:var(--mo);font-size:26px;letter-spacing:.18em;text-transform:uppercase;color:var(--gr)}
.hd b{color:var(--acc);font-weight:500}
.ex{display:inline-block;width:max-content;flex:none;background:rgba(17,18,20,.75);border:2px solid var(--acc);color:var(--acc);font-family:var(--mo);font-size:26px;letter-spacing:.2em;padding:6px 14px;text-transform:uppercase}
h2{font-family:var(--an);font-weight:400;font-size:96px;line-height:.98;text-transform:uppercase;letter-spacing:.005em;margin-top:30px}
h2 span{color:var(--acc)}
.lead{font-size:36px;line-height:1.34;color:#D9DBDE;margin-top:22px;max-width:28ch}
p,li{font-size:34px;line-height:1.4}
.mut{color:var(--gr)}
.ft{position:absolute;left:84px;right:84px;bottom:50px;display:flex;justify-content:space-between;gap:30px;font-family:var(--mo);font-size:26px;letter-spacing:.06em;color:var(--gr);border-top:1px solid var(--ln);padding-top:18px}
.ft span:last-child{white-space:nowrap}.ft b{color:var(--cr);font-weight:500}
.rows{margin-top:30px}
.rows>div{display:grid;grid-template-columns:96px 1fr;gap:20px;padding:18px 0;border-top:1px solid var(--ln)}
.rows>div:last-child{border-bottom:1px solid var(--ln)}
.rows .n{font-family:var(--an);font-size:56px;line-height:1;color:var(--acc)}
.rows h3{font-family:var(--ar);font-weight:600;font-size:40px;line-height:1.15}
.rows p{font-size:34px;line-height:1.35;color:#C9CCD1;margin-top:6px}
.tbl{width:100%%;border-collapse:collapse;margin-top:28px}
.tbl th{font-family:var(--mo);font-weight:500;font-size:26px;letter-spacing:.14em;text-transform:uppercase;color:var(--acc);text-align:left;padding:12px 14px 12px 0;border-bottom:2px solid var(--acc)}
.tbl td{font-size:34px;line-height:1.28;padding:20px 14px 18px 0;border-bottom:1px solid var(--ln);vertical-align:top;color:#DCDDE0}
.tbl td:first-child{font-family:var(--an);font-size:40px;color:var(--cr);white-space:nowrap}
.big{font-family:var(--an);font-size:420px;line-height:.8;color:transparent;-webkit-text-stroke:3px var(--acc);position:absolute;right:84px;top:150px;font-size:300px;opacity:.9;z-index:0}
.z{position:relative;z-index:1}
.box{background:var(--acc);color:#0E0F11;padding:30px 40px;margin-top:30px}
.box p{font-size:38px;line-height:1.3;font-weight:600}
.box .mo{color:#0E0F11;opacity:.75}
.mo{font-family:var(--mo);font-size:26px;letter-spacing:.18em;text-transform:uppercase;color:var(--gr)}
.ph{position:absolute;inset:0;background-size:cover;background-position:center}
.ph+.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(17,18,20,.55) 0%%,rgba(17,18,20,.2) 30%%,rgba(17,18,20,.9) 58%%,#111214 80%%)}
.wk{display:grid;grid-template-columns:repeat(2,1fr);gap:0 36px;margin-top:30px}
.wk>div{padding:24px 0;border-top:1px solid var(--ln)}
.wk b{display:block;font-family:var(--mo);font-weight:500;font-size:26px;letter-spacing:.14em;color:var(--acc);text-transform:uppercase}
.wk p{font-size:34px;line-height:1.3;margin-top:6px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:40px}
.card{border:2px solid var(--ln);padding:32px}
.card.on{border-color:var(--acc)}
.card h3{font-family:var(--an);font-weight:400;font-size:52px;line-height:1;text-transform:uppercase}
.card p{font-size:34px;line-height:1.35;color:#C9CCD1;margin-top:16px}
.flow{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:40px}
.flow>div{flex:1;padding:26px 20px;border-left:4px solid var(--acc);background:var(--g2)}

.flow b{font-family:var(--an);font-size:56px;font-weight:400;display:block;color:var(--acc)}
.flow p{font-size:34px;line-height:1.3;margin-top:10px}
.blank{display:inline-block;min-width:180px;border-bottom:2px dashed var(--gr);color:var(--gr)}
"""

def foot(n, extra=''):
    return f'<div class="ft"><span><b>EXEMPLO</b> · fictício{(" · " + extra) if extra else ""}</span><span>{n:02d} / 19</span></div>'

def head(n, sec):
    return f'<div class="hd"><span><b>{n:02d}</b> · {e(sec)}</span><span>Plano · 90 dias</span></div>'

def pg(n, sec, body, extra='', style=''):
    return f'<section class="pg" style="{style}">{head(n, sec)}{body}{foot(n, extra)}</section>'

def rows(items):
    return '<div class="rows">' + ''.join(f'<div><span class="n">{i+1:02d}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></div>' for i, (a, b) in enumerate(items)) + '</div>'

def tbl(cab, linhas):
    return ('<table class="tbl"><tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr>' +
            ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in l) + '</tr>' for l in linhas) + '</table>')

CR_G = 'foto: Fronteira/Wikimedia, CC BY-SA 4.0'
CR_M = 'foto: HVL/Wikimedia, CC BY 4.0'
CR_G2 = 'foto: Fronteira/Wikimedia, CC BY-SA 4.0'
P = []

# 01 CAPA
P.append(f'''<section class="pg" style="padding:0">
<div class="ph" style="background-image:url(img/plenario-goiania-g.jpg);background-position:40% 50%"></div><div class="shade"></div>
<div style="position:absolute;top:80px;left:84px;right:84px;display:flex;justify-content:space-between;align-items:center"><span class="ex">Exemplo · amostra</span><span class="mo" style="color:var(--cr)">por Lindson Almeida</span></div>
<div style="position:absolute;left:84px;right:84px;bottom:200px">
<p class="mo" style="color:var(--acc)">Plano de Comunicação do Mandato</p>
<h1 style="font-family:var(--an);font-weight:400;font-size:200px;line-height:.88;text-transform:uppercase;margin-top:22px">90 dias<br><span style="color:var(--acc)">no papel.</span></h1>
<p class="lead" style="max-width:30ch">O que dizer, como e quando, para a equipe do gabinete executar até o fim do trimestre.</p>
<p class="mo" style="margin-top:40px;color:var(--cr)">{e(NOME)} · {e(CID)}</p></div>
{foot(1, CR_G)}</section>''')

# 02 COMO LER
P.append(pg(2, 'Antes de ler', '''<h2>Isto é um<br><span>exemplo.</span></h2>
<p class="lead">Esta amostra mostra como fica o plano entregue. A vereadora, a cidade e as pautas são inventadas para ilustrar.</p>''' + rows([
 ('Nenhum número real.', 'Onde o plano de verdade traz um dado, aqui aparece um campo em branco. No seu plano, cada dado vem com a fonte.'),
 ('Nenhuma promessa.', 'O plano não promete voto, eleição nem crescimento de seguidores. Ele organiza a comunicação do mandato.'),
 ('Feito para a sua equipe.', 'Cada página diz o que fazer, quem faz e quando. Dá para imprimir e colar na parede do gabinete.')])))

# 03 PONTO DE PARTIDA
P.append(pg(3, 'O ponto de partida', '''<h2>O mandato já<br>tem <span>o que contar.</span></h2>
<p class="lead">Começa pelo que é real e público. Em branco: o dado que o plano real confere na fonte.</p>''' + tbl(['O quê', 'No exemplo', 'Fonte no plano real'], [
 ('Pautas', 'saúde do bairro, iluminação, esporte para jovens', 'site da Câmara'),
 ('Projetos', '<span class="blank">— nº —</span> apresentados no ano', 'sistema de proposições'),
 ('Comissões', 'participa de <span class="blank">— —</span>', 'site da Câmara'),
 ('Na imprensa', '<span class="blank">— —</span> notícias no trimestre', 'notícia publicada'),
 ('Perfil', 'posta sem calendário fixo', 'perfil público')]) +
 ''))

# 04 DESAFIO
P.append(pg(4, 'O desafio', '''<span class="big">?</span><div class="z"><h2>Trabalha muito.<br><span>Pouca gente vê.</span></h2>
<p class="lead">O problema quase nunca é falta de trabalho. É falta de rotina para contar o trabalho.</p></div>''' + '<div class="z">' + rows([
 ('A agenda engole a comunicação.', 'O post sai na última hora, quando sobra tempo.'),
 ('Cada post é uma decisão nova.', 'Sem linhas fixas, a equipe recomeça do zero toda semana.'),
 ('A prestação de contas vira lembrança.', 'O que foi feito no mês não é reunido nem mostrado.')]) + '</div>'))

# 05 POSICIONAMENTO
P.append(pg(5, 'Posicionamento', '''<h2>Uma frase que<br>a equipe <span>repete.</span></h2>
<div class="box"><p class="mo">Posicionamento do mandato (exemplo)</p><p style="margin-top:14px;font-size:46px;line-height:1.2">“A vereadora que mostra, todo mês, o que fez pelo bairro.”</p></div>''' +
 '<div class="two"><div class="card on"><h3>É</h3><p>presença no bairro, explicação simples do que a Câmara votou, prestação de contas com prova.</p></div>'
 '<div class="card"><h3>Não é</h3><p>ataque a adversário, promessa, pedido de voto, foto de agenda sem contexto.</p></div></div>'
 '<p class="mut" style="margin-top:30px;font-size:34px">No plano real, a frase sai das suas pautas e da conversa de 6 perguntas.</p>'))

# 06 MENSAGEM
P.append(pg(6, 'A mensagem', '''<h2>Quem é o herói<br>da <span>história?</span></h2>
<p class="lead">O morador. O mandato é o guia que resolve e mostra como. (método StoryBrand)</p>''' + tbl(['Peça', 'No exemplo'], [
 ('Morador', 'quer a rua iluminada e o posto funcionando'),
 ('Problema', 'não sabe a quem cobrar nem o que já foi feito'),
 ('Guia', 'a vereadora, que ouve, cobra e presta contas'),
 ('Caminho', 'ouvir no bairro → cobrar na Câmara → mostrar o retorno'),
 ('Convite', 'acompanhar e mandar a demanda pelo canal oficial')])))

# 07 4 LINHAS
P.append(pg(7, '4 linhas de conteúdo', '''<h2>Quatro linhas.<br><span>Toda semana.</span></h2>''' + tbl(['Linha', 'O que mostra', 'Formatos'], [
 ('01 Na rua', 'a demanda do bairro, ouvida no lugar', 'vídeo curto, story'),
 ('02 Na Câmara', 'o que foi votado, explicado em 30 segundos', 'vídeo curto, carrossel'),
 ('03 Prestei contas', 'o que foi feito no mês, com prova', 'carrossel, vídeo'),
 ('04 Quem sou', 'valores, rotina e bastidor do gabinete', 'foto, story')]) +
 '<p class="mut" style="margin-top:34px;font-size:34px">Proporção sugerida no exemplo: as linhas 01 e 02 puxam a semana; a 03 fecha o mês; a 04 aparece nos stories.</p>'))

# 08 PAUTAS POR LINHA
P.append(pg(8, 'Pautas prontas', '''<h2>O que postar<br>em <span>cada linha.</span></h2>''' + '<div class="wk" style="grid-template-columns:1fr 1fr">' + ''.join(
 f'<div><b>{a}</b><p>{b}</p></div>' for a, b in [
 ('01 Na rua', '“Fui ver de perto a rua que os moradores mandaram.”'), ('01 Na rua', '“O que o bairro me pediu esta semana.”'),
 ('02 Na Câmara', '“O que muda para você com o projeto votado hoje.”'), ('02 Na Câmara', '“Por que votei assim, em 30 segundos.”'),
 ('03 Prestei contas', '“O mês do mandato em 5 telas.”'), ('03 Prestei contas', '“Pedido feito, resposta recebida: o documento.”'),
 ('04 Quem sou', '“Um dia no gabinete, sem roteiro.”'), ('04 Quem sou', '“Por que entrei na política.”')]) + '</div>'
 '<p class="mut" style="margin-top:30px;font-size:34px">Frases de exemplo. No plano real, são escritas com as suas pautas.</p>'))

# 09 ROTEIRO DE VIDEO
P.append(pg(9, 'Vídeo curto', '''<h2>Quatro passos.<br><span>Até 45 segundos.</span></h2>''' +
 '<div class="flow">' + ''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in [
 ('Gancho', 'a frase do morador ou a pergunta do bairro'), ('Contexto', 'onde é e por que importa'),
 ('O que fiz', 'o pedido, o projeto ou a cobrança, com o documento'), ('Onde ver', 'como acompanhar pelo canal oficial')]) + '</div>' +
 '<div class="box"><p>Gravado pela própria vereadora, com legenda na tela. Sem voz clonada, sem avatar, sem pedido de voto.</p></div>'))

# 10 SEMANA
P.append(pg(10, 'A semana do gabinete', '''<h2>A semana<br><span>tipo.</span></h2>''' + '<div class="wk">' + ''.join(
 f'<div><b>{a}</b><p>{b}</p></div>' for a, b in [
 ('Segunda', 'reunião de 20 min: pautas da semana'), ('Terça', 'post da linha 01 · Na rua'),
 ('Quarta', 'stories do bastidor · linha 04'), ('Quinta', 'post da linha 02 · Na Câmara'),
 ('Sexta', 'stories com a demanda da semana'), ('Sábado', 'agenda no bairro · captação'),
 ('Domingo', 'sem post · equipe descansa'), ('Todo dia', 'responder mensagens e registrar demandas')]) + '</div>'
 '<p class="mut" style="margin-top:30px;font-size:34px">Os dias de sessão da sua Câmara mudam a semana. No plano real, ela é ajustada à pauta da Casa.</p>'))

# 11-13 CALENDARIO
meses = [
 ('Mês 1', 'Arrumar a casa', [('Semana 1', 'bio, destaques e fixados do perfil; frase de posicionamento'), ('Semana 2', 'primeiro vídeo da linha 01; banco de fotos do gabinete'),
   ('Semana 3', 'primeira explicação de votação (linha 02)'), ('Semana 4', '1ª prestação de contas do mês (linha 03)')]),
 ('Mês 2', 'Criar rotina', [('Semana 5', 'série “o que o bairro pediu” (linha 01)'), ('Semana 6', 'carrossel de um projeto do mandato'),
   ('Semana 7', 'bastidor do gabinete (linha 04)'), ('Semana 8', '2ª prestação de contas + leitura da métrica')]),
 ('Mês 3', 'Fechar o trimestre', [('Semana 9', 'retorno das demandas do mês 1: o que andou'), ('Semana 10', 'explicação de votação importante do período'),
   ('Semana 11', 'perguntas dos moradores respondidas em vídeo'), ('Semana 12', 'balanço do trimestre + plano dos próximos 90 dias')]),
]
QUEM = [['equipe', 'vereadora', 'vereadora', 'equipe'], ['vereadora', 'equipe', 'equipe', 'equipe'], ['equipe', 'vereadora', 'vereadora', 'todos']]
for i, (m, t, ws) in enumerate(meses):
    P.append(pg(11 + i, f'Calendário · {m}', f'''<span class="big">{i+1}</span><div class="z"><p class="mo" style="margin-top:44px;color:var(--acc)">{m} de 3</p>
<h2 style="margin-top:12px">{t.split(" ",1)[0]}<br><span>{t.split(" ",1)[1]}.</span></h2></div>''' + '<div class="z">' + tbl(['Semana', 'Entrega', 'Quem'], [(a, b, q) for (a, b), q in zip(ws, QUEM[i])]) + '</div>'))

# 14 PRESTACAO DE CONTAS
P.append(pg(14, 'Prestação de contas', '''<h2>Todo mês,<br><span>o mesmo roteiro.</span></h2>''' + rows([
 ('Reunir.', 'Na última semana, a equipe lista o que o mandato fez no mês.'),
 ('Conferir.', 'Cada item com prova: link da Câmara, protocolo ou notícia. Sem prova, não entra.'),
 ('Escolher 5.', 'Os cinco itens que mais mexem com a vida do morador.'),
 ('Mostrar.', 'Carrossel de 5 telas e um vídeo curto da vereadora.'),
 ('Responder.', 'As perguntas viram pauta do mês seguinte.')])))

# 15 FONTES + FOTO
P.append(f'''<section class="pg" style="padding:0">
<div class="ph" style="background-image:url(img/plenario-mariana-g.jpg);background-position:50% 40%"></div><div class="shade"></div>
<div style="position:absolute;top:88px;left:84px;right:84px">{head(15, 'De onde vem a prova')}</div>
<div style="position:absolute;left:84px;right:84px;bottom:180px"><h2>Nada inventado.<br><span>Tudo com fonte.</span></h2>
<div class="wk" style="margin-top:36px">''' + ''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in [
 ('Câmara', 'site oficial, pauta e atas'), ('Proposições', 'sistema de projetos da Casa'),
 ('Diário oficial', 'atos e respostas publicadas'), ('Imprensa', 'só notícia publicada, com link')]) +
 f'</div></div>{foot(15, CR_M)}</section>')

# 16 CUIDADOS
P.append(pg(16, 'Cuidados do mandato', '''<h2>O que o plano<br><span>não faz.</span></h2>''' + rows([
 ('Não pede voto.', 'É mandato e prestação de contas. Pré-campanha, só com o seu advogado eleitoral.'),
 ('Não impulsiona fora da regra.', 'Anúncio só dentro das regras da Justiça Eleitoral.'),
 ('Não usa voz clonada nem avatar.', 'Quem aparece e fala é sempre a pessoa real.'),
 ('Não ataca ninguém.', 'O foco é o trabalho do mandato, não o adversário.'),
 ('Não usa dado de eleitor.', 'Só informação pública e o que chega ao gabinete.')])))

# 17 METRICA
P.append(pg(17, 'A métrica', '''<h2>Um número<br>por <span>mês.</span></h2>
<p class="lead">Não é seguidor. É saber se o trabalho está chegando a quem precisa.</p>''' + tbl(['Mês', 'Métrica', 'Como medir'], [
 ('1', 'quem viu a prestação de contas', 'alcance do carrossel'),
 ('2', 'demandas que chegaram', 'planilha do gabinete'),
 ('3', 'demandas com retorno mostrado', 'itens com prova')]) +
 '<div class="box"><p class="mo">Regra</p><p style="margin-top:10px">O ponto de partida é o número do mês 1. Nenhuma meta é inventada antes de medir.</p></div>'))

# 18 RELATORIO
P.append(pg(18, 'Relatório do mês', '''<h2>Uma página.<br><span>Toda virada de mês.</span></h2>''' + tbl(['Campo', 'Preenchimento'], [
 ('Posts', '<span class="blank">— —</span> publicados, por linha'),
 ('Métrica', '<span class="blank">— —</span> (comparado ao mês anterior)'),
 ('Melhor peça', '<span class="blank">— —</span> e por que funcionou'),
 ('Demandas', '<span class="blank">— —</span> recebidas · <span class="blank">— —</span> com retorno'),
 ('Ajuste', 'o que muda no próximo mês')]) +
 '<p class="mut" style="margin-top:30px;font-size:34px">Modelo em branco: a sua equipe preenche com os números reais do mês.</p>'))

# 19 DUAS PORTAS
P.append(f'''<section class="pg" style="padding:0">
<div class="ph" style="background-image:url(img/plenario-goiania-mesa-g.jpg);background-position:50% 30%"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(17,18,20,.7),#111214 55%)"></div>
<div style="position:absolute;top:88px;left:84px;right:84px">{head(19, 'Próximo passo')}
<h2 style="font-size:120px">Duas<br><span>portas.</span></h2>
<p class="lead">O plano está pronto. Agora é escolher quem executa.</p></div>
<div style="position:absolute;left:84px;right:84px;bottom:170px"><div class="two" style="margin-top:0">
<div class="card" style="background:rgba(17,18,20,.85)"><p class="mo">Porta 1</p><h3 style="margin-top:14px">Faça com<br>sua equipe</h3><p>Use este plano como manual do gabinete. Inclui 30 minutos de conversa para tirar dúvidas.</p></div>
<div class="card on" style="background:var(--acc)"><p class="mo" style="color:#0E0F11">Porta 2</p><h3 style="margin-top:14px;color:#0E0F11">A gente<br>executa</h3><p style="color:#0E0F11">Nossa equipe coloca o plano em prática com você. Conversa de 15 minutos para ver se faz sentido.</p></div>
</div><p class="mo" style="margin-top:34px;color:var(--cr)">Plano do Mandato · 90 dias · a partir de R$&nbsp;297 · por Lindson Almeida</p></div>
{foot(19, CR_G2)}</section>''')

assert len(P) == 19, len(P)
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">'
open('plano.html', 'w').write(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">{FONTS}<style>{CSS % ACC}</style></head><body>{"".join(P)}</body></html>')
print('ok plano.html')
