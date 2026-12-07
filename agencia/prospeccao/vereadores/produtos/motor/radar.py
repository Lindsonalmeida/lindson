#!/usr/bin/env python3
"""Radar da Cadeira (P1) · PDF 1600×900, 9 páginas. Conta Zuleide, 07/12/2026.
python3 radar.py --uf MA --cidade TIMON --nome "MARCOS MOURA" [--foto foto.jpg] [--cor '#E30613'] [--leituras leituras.json] --saida pasta/
Todo número vem do JSON oficial do TSE (tse.py). leituras.json = {"1": "...", "2": "...", "3": "..."} preenchido na revisão."""
import argparse, json, os, datetime
import tse
from base import *
ap = argparse.ArgumentParser()
for a in ('uf', 'cidade', 'nome', 'saida'): ap.add_argument('--' + a, required=True)
ap.add_argument('--foto'); ap.add_argument('--cor'); ap.add_argument('--leituras')
o = ap.parse_args()
cm = tse.camara(o.uf, o.cidade); me = tse.achar(cm, o.nome)
ch = next(c for c in cm['chapas'] if me in c['cands'])
A = o.cor or cor(me['partido'])
LEIT = json.load(open(o.leituras)) if o.leituras else {}
TOP = ('Radar da Cadeira', f"{cm['cidade']}/{cm['uf']} · {me['nome']}")
FONTE = f"Fonte: TSE, resultado oficial 2024 (resultados.tse.jus.br) · gerado em {datetime.date.today():%d/%m/%Y}"
NP = 9; P = []; num = lambda i: f'{i:02d}/{NP:02d}'
cargo = 'vereador' if me['eleito'] else 'suplente'
if me['eleito']:
    sup = ch['suplentes']; alvo = sup[0] if sup else None
    hero = me['votos'] - alvo['votos'] if alvo else None
    hero_txt = f"votos entre você e a 1ª suplência da sua chapa ({alvo['nome'].title()})" if alvo else 'sua chapa não teve suplente'
    rivais = sorted(sup, key=lambda z: abs(me['votos'] - z['votos']))[:3]
else:
    ult = ch['eleitos'][-1] if ch['eleitos'] else None
    hero = ult['votos'] - me['votos'] if ult else None
    hero_txt = f"votos entre você e o último eleito da sua chapa ({ult['nome']})" if ult else 'sua chapa não elegeu ninguém em 2024'
    rivais = sorted([z for z in ch['suplentes'] if z is not me], key=lambda z: abs(me['votos'] - z['votos']))[:3]
pos_chapa = ch['cands'].index(me) + 1; pos_cid = cm['cands'].index(me) + 1
# 1 capa
fd = foto_data(o.foto)
foto = (f'<div style="position:absolute;right:0;top:0;width:520px;height:900px;background:#2A2D33 url({fd}) center/cover;filter:grayscale(1)"></div>' if fd else
        '<div style="position:absolute;right:0;top:0;width:520px;height:900px;background:#2A2D33"><svg width="520" height="900"><circle cx="260" cy="360" r="115" fill="#3A3D44"/><path d="M60 900 Q70 540 260 540 Q450 540 460 900Z" fill="#3A3D44"/></svg><div class="k" style="position:absolute;top:44px;left:30px">foto do ' + cargo + '</div></div>')
P.append(f'''<section class="pg">{foto}<div class="k" style="margin-top:20px">Radar da Cadeira · chapa {e(ch['sigla'])} · {e(cm['cidade'])} 2024</div>
<div style="margin-top:110px" class="k">{e(me['nome'])} · {e(me['partido'])} · {e(me['situacao'].lower())}</div>
<div class="hero" style="margin-top:18px">{f(hero) if hero is not None else '—'}</div><div class="rule"></div>
<div style="font:400 34px/1.3 Archivo;max-width:860px">{e(hero_txt)}</div>
<div class="mono" style="position:absolute;bottom:60px;left:120px;color:#9AA0A8;font-size:20px">por Lindson Almeida</div></section>''')
# 2 a régua da cidade
P.append(page(f'''<div class="k" style="margin-top:40px">01 · A régua da cidade</div><h1 style="margin-top:20px">{e(cm['cidade'])} 2024:<br><em>{cm['vagas']} cadeiras.</em></h1>
<div class="cols" style="grid-template-columns:repeat(4,1fr);margin-top:90px">
<div class="box"><div class="big">{f(cm['qe'])}</div><div class="k">quociente eleitoral</div></div>
<div class="box"><div class="big">{f(cm['validos'])}</div><div class="k">votos válidos</div></div>
<div class="box"><div class="big">{len(cm['cands'])}</div><div class="k">candidatos</div></div>
<div class="box"><div class="big">{len(cm['chapas'])}</div><div class="k">chapas</div></div></div>
<p class="lead" style="margin-top:56px">Quociente eleitoral = votos válidos ÷ cadeiras ({f(cm['validos'])} ÷ {cm['vagas']}, arredondado pelo TSE). É o preço de uma cadeira pela conta cheia.</p>''', top=TOP, n=num(2), fonte=FONTE))
# 3 a conta da chapa
mx = max(c['votos'] for c in cm['chapas'])
q2 = lambda x: f"{x:.2f}".replace('.', ',')
rows = ''.join(f'<tr class="{"me" if c is ch else ""}"><td style="width:260px">{e(c["sigla"])}</td><td style="width:520px"><div class="bar {"me" if c is ch else ""}"><i style="width:{100*c["votos"]/mx:.1f}%"></i></div></td><td class="n">{f(c["votos"])}</td><td class="n">{q2(c["qp"])}</td><td class="n">{c["vagas"]}</td></tr>' for c in cm['chapas'][:8])
P.append(page(f'''<div class="k" style="margin-top:10px">02 · O quociente partidário</div><h2 style="margin-top:14px">A chapa {e(ch['sigla'])} fez<br><em>{ch['qp']:.2f} quocientes.</em></h2>'''.replace(f"{ch['qp']:.2f}", f"{ch['qp']:.2f}".replace('.', ',')) + f'''
<table style="margin-top:30px"><tr><th>chapa</th><th></th><th class="n">votos</th><th class="n">quocientes</th><th class="n">cadeiras</th></tr>{rows}</table>
<p class="mono" style="margin-top:18px;font-size:15px;color:#9AA0A8">Quociente partidário = votos da chapa (nominais + legenda) ÷ quociente eleitoral ({f(ch['votos'])} ÷ {f(cm['qe'])}). Cadeiras além da parte inteira vêm das sobras (média). As 8 maiores chapas.</p>''', top=TOP, n=num(3), fonte=FONTE))
# 4 ele na chapa
P.append(page(f'''<div class="k" style="margin-top:40px">03 · Os seus votos</div><h1 style="margin-top:20px">{f(me['votos'])} votos.<br><em>{pos_chapa}º da chapa.</em></h1>
<div class="cols" style="grid-template-columns:repeat(3,1fr);margin-top:90px">
<div class="box"><div class="big">{pct(me['votos'], ch['votos'])}</div><div class="k">dos votos da chapa ({f(ch['votos'])})</div></div>
<div class="box"><div class="big">{pos_cid}º</div><div class="k">na cidade, entre {len(cm['cands'])}</div></div>
<div class="box"><div class="big">{pct(me['votos'], cm['qe'])}</div><div class="k">de um quociente eleitoral</div></div></div>
<p class="lead" style="margin-top:56px">Situação no TSE: <b>{e(me['situacao'])}</b>. A chapa {e(ch['sigla'])} ocupou {ch['vagas']} cadeira(s); a ordem dentro dela é a ordem de votos.</p>''', 'cl', TOP, num(4), FONTE))
# 5 distância para cada suplente
lst = ch['suplentes'][:7]
mxv = max([me['votos']] + [z['votos'] for z in lst]) or 1
rr = f'<tr class="me"><td>{e(me["nome"])}</td><td>{e(me["partido"])}</td><td style="width:520px"><div class="bar me"><i style="width:{100*me["votos"]/mxv:.1f}%"></i></div></td><td class="n">{f(me["votos"])}</td><td class="n">—</td></tr>'
rr += ''.join(f'<tr><td>{i+1}º suplente · {e(z["nome"])}</td><td>{e(z["partido"])}</td><td><div class="bar"><i style="width:{100*z["votos"]/mxv:.1f}%"></i></div></td><td class="n">{f(z["votos"])}</td><td class="n">{"+" if me["votos"]>=z["votos"] else "−"}{f(abs(me["votos"]-z["votos"]))}</td></tr>' for i, z in enumerate(lst))
P.append(page(f'''<div class="k" style="margin-top:10px">04 · A fila da chapa</div><h2 style="margin-top:14px">Distância para<br><em>cada suplente.</em></h2>
<table style="margin-top:26px;font-size:20px"><tr><th>nome de urna</th><th>partido</th><th></th><th class="n">votos 2024</th><th class="n">diferença</th></tr>{rr}</table>
<p class="mono" style="margin-top:14px;font-size:15px;color:#9AA0A8">Diferença = seus votos − votos do suplente. Suplentes na ordem oficial (votos). {"Mostrando 7 de " + str(len(ch['suplentes'])) + "." if len(ch['suplentes']) > 7 else ""}</p>''', top=TOP, n=num(5), fonte=FONTE))
# 6 os 3 mais próximos
cards = ''.join(f'''<div class="box"><div class="k">{e(z['situacao'])} · {e(z['partido'])} · nº {e(z['numero'])}</div><div style="font:400 52px/1.05 Anton;text-transform:uppercase;margin:16px 0 26px;min-height:110px">{e(z['nome'])}</div>
<div class="big">{f(z['votos'])}</div><div class="k">votos em 2024 · {pct(z['votos'], cm['validos'], 2)} dos válidos</div>
<div style="font:400 26px Archivo;margin-top:26px">{"−" if me["votos"]>=z["votos"] else "+"}{f(abs(me['votos']-z['votos']))} votos em relação a você</div></div>''' for z in rivais)
P.append(page(f'''<div class="k" style="margin-top:10px">05 · Quem está mais perto</div><h2 style="margin-top:14px">Os 3 nomes<br><em>mais próximos.</em></h2>
<div class="cols" style="grid-template-columns:repeat(3,1fr);margin-top:50px">{cards}</div>
<p class="mono" style="margin-top:34px;font-size:15px;color:#6B7078">Só dado público do TSE: nome de urna, partido, número, votos e situação. Cargos, presença pública e notícias entram na revisão, com fonte; homônimo não confirmado nunca é atribuído.</p>''', 'cl', TOP, num(6), FONTE))
# 7 três leituras
cad_media = ch['votos'] // ch['vagas'] if ch['vagas'] else None
L = [('A posição na chapa', f"Você foi o {pos_chapa}º de {len(ch['cands'])} na chapa {ch['sigla']}, com {f(me['votos'])} votos." + (f" O 1º suplente ({alvo['nome']}) ficou a {f(hero)} votos." if me['eleito'] and alvo else '')),
     ('A chapa decide junto', f"A chapa somou {f(ch['votos'])} votos = " + f"{ch['qp']:.2f}".replace('.', ',') + f" quocientes e ficou com {ch['vagas']} cadeira(s)." + (f" Em média, {f(cad_media)} votos por cadeira." if cad_media else '') + " Em 2028 a sua cadeira depende também do total da chapa."),
     ('Quem está perto', 'Os 3 nomes mais próximos somaram ' + f(sum(z['votos'] for z in rivais)) + ' votos em 2024: ' + ', '.join(f"{z['nome']} ({f(z['votos'])})" for z in rivais) + '.')]
blk = ''.join(f'''<div class="box"><div class="k">leitura {i+1}</div><div style="font:400 40px/1.05 Anton;text-transform:uppercase;margin:14px 0 18px">{e(t)}</div><p style="font:400 21px/1.5 Archivo;color:#D9D8D4">{e(x)}</p>
<div class="slot">{e(LEIT.get(str(i+1)) or '[Leitura do analista: preencher na revisão (humano ou Claude), sem promessa de voto.]')}</div></div>''' for i, (t, x) in enumerate(L))
P.append(page(f'''<div class="k" style="margin-top:10px">06 · Leituras estratégicas</div><h2 style="margin-top:14px">O que os números<br><em>dizem para 2028.</em></h2>
<div class="cols" style="grid-template-columns:repeat(3,1fr);margin-top:44px">{blk}</div>''', top=TOP, n=num(7), fonte=FONTE))
# 8 método
P.append(page(f'''<div class="k" style="margin-top:40px">07 · Método e fontes</div><h2 style="margin-top:14px">De onde vem<br><em>cada número.</em></h2>
<div class="cols" style="grid-template-columns:1fr 1fr;margin-top:50px;font:400 22px/1.55 Archivo;color:#2A2D33">
<div><p><b>Fonte única:</b> resultado oficial do TSE, eleição municipal de 06/10/2024, cargo vereador ({e(cm['cidade'])}/{e(cm['uf'])}).</p><p class="mono" style="font-size:14px;margin-top:12px;word-break:break-all">{e(cm['fonte'])}</p>
<p style="margin-top:18px">Quociente eleitoral, votos, situação e ordem de suplência são os publicados pelo TSE. Diferença = votos de um − votos do outro.</p></div>
<div><p><b>O que este material não é:</b> não é pesquisa de intenção de voto, não é previsão e não promete voto nem reeleição. A conta de 2028 muda com o comparecimento e com as chapas.</p>
<p style="margin-top:18px"><b>Sem dado de eleitor.</b> Só dados públicos de candidatos.</p></div></div>''', 'cl', TOP, num(8), FONTE))
# 9 contracapa
P.append(f'''<section class="pg ac"><div style="margin-top:200px"><h1>Radar<br><em>da Cadeira.</em></h1><p style="font:400 30px/1.4 Archivo;margin-top:40px;max-width:900px">Feito para {e(me['nome'])} · {e(cm['cidade'])}/{e(cm['uf'])}.</p>
<p class="mono" style="margin-top:120px;font-size:20px">por Lindson Almeida · {NP:02d}/{NP:02d}</p></div></section>''')
os.makedirs(o.saida, exist_ok=True)
slug = tse.norm(me['nome']).lower().replace(' ', '-')
h = os.path.join(o.saida, f'radar-{slug}.html'); open(h, 'w').write(doc(f"Radar da Cadeira · {me['nome']}", A, P))
pdf = os.path.join(o.saida, f'Radar da Cadeira - {me["nome"].title()}.pdf'); render(h, pdf, '1,3,5,6,7,9'); print(pdf)
