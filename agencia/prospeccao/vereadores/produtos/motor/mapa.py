#!/usr/bin/env python3
"""Mapa da Câmara (P2) · PDF 1600×900, 6 páginas. Conta Zuleide, 07/12/2026.
python3 mapa.py --uf MA --cidade TIMON --nome "MARCOS MOURA" [--cor '#E30613'] --saida pasta/
Fragilidade da cadeira = votos do eleito − votos do 1º suplente da chapa dele (menor margem = cadeira mais frágil)."""
import argparse, os, datetime
import tse
from base import *
ap = argparse.ArgumentParser()
for a in ('uf', 'cidade', 'nome', 'saida'): ap.add_argument('--' + a, required=True)
ap.add_argument('--cor'); o = ap.parse_args()
cm = tse.camara(o.uf, o.cidade); me = tse.achar(cm, o.nome); A = o.cor or cor(me['partido'])
TOP = ('Mapa da Câmara', f"{cm['cidade']}/{cm['uf']} · {me['nome']}")
FONTE = f"Fonte: TSE, resultado oficial 2024 (resultados.tse.jus.br) · gerado em {datetime.date.today():%d/%m/%Y}"
NP = 6; P = []; num = lambda i: f'{i:02d}/{NP:02d}'
eleitos = []
for ch in cm['chapas']:
    s1 = ch['suplentes'][0] if ch['suplentes'] else None
    for z in ch['eleitos']:
        eleitos.append(dict(z, margem=(z['votos'] - s1['votos']) if s1 else None, s1=s1['nome'] if s1 else '—', s1v=s1['votos'] if s1 else None))
rank = sorted([x for x in eleitos if x['margem'] is not None], key=lambda x: x['margem'])
pos = next((i + 1 for i, x in enumerate(rank) if x['sq'] == me['sq']), None)
mine = next((x for x in eleitos if x['sq'] == me['sq']), None)
# 1 capa
hero = f'{pos}<span style="font-size:.4em;vertical-align:.95em">º</span>' if pos else '—'
sub = (f"cadeira mais frágil entre as {len(rank)} da Câmara de {cm['cidade'].title()} · margem de {f(mine['margem'])} votos sobre o 1º suplente" if pos else
       f"{me['nome']} é {me['situacao'].lower()}: o mapa mostra a fila de cada cadeira")
P.append(f'''<section class="pg"><div class="k" style="margin-top:20px">Mapa da Câmara · {e(cm['cidade'])}/{e(cm['uf'])} · 2024</div>
<div style="margin-top:110px" class="k">{e(me['nome'])} · {e(me['partido'])} · posição no ranking de fragilidade</div>
<div class="hero" style="margin-top:40px">{hero}</div><div class="rule"></div><div style="font:400 34px/1.3 Archivo;max-width:1100px">{e(sub)}</div>
<div class="mono" style="position:absolute;bottom:60px;left:120px;color:#9AA0A8;font-size:20px">por Lindson Almeida</div></section>''')
# 2 todos os eleitos
el = sorted(eleitos, key=lambda x: -x['votos']); h = (len(el) + 1) // 2
def tb(lst, start):
    return '<table class="tight" style="font-size:18px"><tr><th>#</th><th>vereador(a) eleito(a)</th><th>partido</th><th class="n">votos</th></tr>' + ''.join(
        f'<tr class="{"me" if x["sq"]==me["sq"] else ""}"><td class="mono" style="width:50px">{start+i}</td><td>{e(x["nome"])}</td><td>{e(x["partido"])}</td><td class="n">{f(x["votos"])}</td></tr>' for i, x in enumerate(lst)) + '</table>'
P.append(page(f'''<div class="k" style="margin-top:10px">01 · Quem senta na Câmara</div><h2 style="margin-top:14px;font-size:54px">{len(el)} cadeiras,<br><em>{len(el)} nomes.</em></h2>
<div class="cols" style="grid-template-columns:1fr 1fr;margin-top:22px;gap:60px">{tb(el[:h],1)}{tb(el[h:],h+1)}</div>''', 'cl', TOP, num(2), FONTE))
# 3 suplência por partido
def sp(ch, i):
    z = ch['suplentes'][i] if len(ch['suplentes']) > i else None
    return f'{e(z["nome"])} <small>{f(z["votos"])}</small>' if z else '—'
trs = ''.join(f'<tr class="{"me" if me in ch["cands"] else ""}"><td>{e(ch["sigla"])}</td><td class="n">{ch["vagas"]}</td><td>{sp(ch,0)}</td><td>{sp(ch,1)}</td><td>{sp(ch,2)}</td></tr>' for ch in cm['chapas'] if ch['vagas'])
P.append(page(f'''<div class="k" style="margin-top:10px">02 · A fila de cada partido</div><h2 style="margin-top:14px;font-size:54px">Os 3 primeiros<br><em>suplentes por chapa.</em></h2>
<table class="tight" style="margin-top:26px;font-size:18px"><tr><th>chapa</th><th class="n">cadeiras</th><th>1º suplente · votos</th><th>2º suplente · votos</th><th>3º suplente · votos</th></tr>{trs}</table>
<p class="mono" style="margin-top:12px;font-size:14px;color:#9AA0A8">Só chapas que elegeram alguém. Ordem de suplência = ordem de votos dentro da chapa (TSE).</p>''', top=TOP, n=num(3), fonte=FONTE))
# 4 ranking de fragilidade
mx = max(x['margem'] for x in rank) or 1; h = (len(rank) + 1) // 2
def rk(lst, start):
    return '<table class="tight" style="font-size:16px"><tr><th>#</th><th>eleito(a)</th><th>1º suplente da chapa</th><th class="n">margem</th></tr>' + ''.join(
        f'<tr class="{"me" if x["sq"]==me["sq"] else ""}"><td class="mono" style="width:44px">{start+i}</td><td>{e(x["nome"])} <small>{e(x["partido"])}</small></td><td style="color:#6B7078">{e(x["s1"])}</td><td class="n">{f(x["margem"])}</td></tr>' for i, x in enumerate(lst)) + '</table>'
P.append(page(f'''<div class="k" style="margin-top:10px">03 · Ranking de fragilidade</div><h2 style="margin-top:14px;font-size:54px">Da cadeira mais frágil<br><em>à mais folgada.</em></h2>
<div class="cols" style="grid-template-columns:1fr 1fr;margin-top:20px;gap:60px">{rk(rank[:h],1)}{rk(rank[h:],h+1)}</div>''', 'cl', TOP, num(4), FONTE))
# 5 fórmula e posição
P.append(page(f'''<div class="k" style="margin-top:40px">04 · Como a conta é feita</div><h2 style="margin-top:14px">Margem = seus votos<br><em>− votos do 1º suplente.</em></h2>
<div class="cols" style="grid-template-columns:1fr 1fr;margin-top:50px;font:400 22px/1.55 Archivo;color:#D9D8D4">
<div><p>Se um vereador sai, quem assume é o 1º suplente da <b>mesma chapa</b> (partido ou federação). Por isso a régua de cada cadeira é a distância, em votos de 2024, entre o eleito e esse suplente.</p>
<p style="margin-top:18px">Menor margem = cadeira mais frágil = 1º lugar no ranking. Chapa sem suplente fica fora do ranking.</p></div>
<div>{f'<div class="big" style="color:{A}">{pos}º de {len(rank)}</div><p style="margin-top:12px">{e(me["nome"])}: {f(me["votos"])} votos − {f(mine["s1v"])} de {e(mine["s1"])} (1º suplente da chapa) = <b>{f(mine["margem"])}</b>.</p>' if pos else f'<p>{e(me["nome"])} não está entre os eleitos de 2024 ({e(me["situacao"])}).</p>'}
<p class="mono" style="font-size:15px;margin-top:22px;color:#9AA0A8">É uma régua de 2024, não previsão de 2028. Não mede comunicação nem mandato. Sem dado de eleitor.</p></div></div>''', top=TOP, n=num(5), fonte=FONTE))
P.append(f'''<section class="pg ac"><div style="margin-top:200px"><h1>Mapa<br><em>da Câmara.</em></h1><p style="font:400 30px/1.4 Archivo;margin-top:40px">Feito para {e(me['nome'])} · {e(cm['cidade'])}/{e(cm['uf'])}.</p>
<p class="mono" style="margin-top:120px;font-size:20px">por Lindson Almeida · {NP:02d}/{NP:02d}</p></div></section>''')
os.makedirs(o.saida, exist_ok=True)
slug = tse.norm(me['nome']).lower().replace(' ', '-')
hp = os.path.join(o.saida, f'mapa-{slug}.html'); open(hp, 'w').write(doc(f"Mapa da Câmara · {me['nome']}", A, P))
pdf = os.path.join(o.saida, f'Mapa da Camara - {me["nome"].title()}.pdf'); render(hp, pdf, '1,2,3,4,5'); print(pdf)
