#!/usr/bin/env python3
"""Alerta da Cidade (P3) · mensagem de segunda-feira. Conta Zuleide, 07/12/2026.
python3 alerta.py --cidade Timon --uf MA --nome "Marcos Moura" --rivais "Alynne Macêdo,Edivar Ribeiro" --saida pasta/
Fonte = a mesma do monitor da Central (functions/api/noticias.js): Google Notícias RSS, Bing de reserva.
NÃO ENVIA NADA. Gera alerta-<data>.txt (WhatsApp) e alerta-<data>.html para revisão humana."""
import argparse, os, re, html, datetime, unicodedata, urllib.request, urllib.parse
from email.utils import parsedate_to_datetime
ap = argparse.ArgumentParser()
for a in ('cidade', 'uf', 'nome', 'saida'): ap.add_argument('--' + a, required=True)
ap.add_argument('--camara', help='padrão: "Câmara Municipal de <cidade>"'); ap.add_argument('--rivais', default='')
ap.add_argument('--dias', type=int, default=7); ap.add_argument('--max', type=int, default=5)
o = ap.parse_args()
cam = o.camara or f'Câmara Municipal de {o.cidade}'
rivais = [r.strip() for r in o.rivais.split(',') if r.strip()][:3]
BUSCAS = [('cidade', f'"{o.cidade}" {o.uf}'), ('câmara', f'"{cam}"'), ('vereador', f'"{o.nome}" {o.cidade}')] + [('rival', f'"{r}" {o.cidade}') for r in rivais]
FONTES = [lambda q: f'https://news.google.com/rss/search?q={urllib.parse.quote(q + f" when:{o.dias}d")}&hl=pt-BR&gl=BR&ceid=BR:pt-419',
          lambda q: f'https://www.bing.com/news/search?q={urllib.parse.quote(q)}&format=rss&setlang=pt-BR&cc=BR']
def ent(s): return re.sub(r'<[^>]+>', '', html.unescape(re.sub(r'<!\[CDATA\[([\s\S]*?)\]\]>', r'\1', s))).strip()
def tag(x, t):
    m = re.search(rf'<{t}[^>]*>([\s\S]*?)</{t}>', x, re.I); return ent(m.group(1)) if m else ''
def ler(xml):
    out = []
    for x in re.findall(r'<item>([\s\S]*?)</item>', xml, re.I):
        t, fo = tag(x, 'title'), tag(x, 'source')
        if fo and t.endswith(' - ' + fo): t = t[:-(len(fo) + 3)]
        l = tag(x, 'link')
        try: d = parsedate_to_datetime(tag(x, 'pubDate'))
        except Exception: d = None
        if t and l.startswith('http'): out.append(dict(titulo=t, link=l, fonte=fo, data=d))
    return out
def busca(q):
    for fn in FONTES:
        try:
            r = urllib.request.urlopen(urllib.request.Request(fn(q), headers={'User-Agent': 'Mozilla/5.0'}), timeout=25).read().decode('utf-8', 'ignore')
            it = ler(r)
            if it: return it
        except Exception as ex: print('  fonte falhou:', type(ex).__name__)
    return []
norm = lambda s: re.sub(r'[^a-z0-9 ]', '', unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode())
agora = datetime.datetime.now(datetime.timezone.utc); corte = agora - datetime.timedelta(days=o.dias)
vistos, itens = [], []
PESO = {'vereador': 0, 'rival': 1, 'câmara': 2, 'cidade': 3}
for tipo, q in BUSCAS:
    res = busca(q); print(f'{tipo:9} {q}: {len(res)}')
    for n in res:
        k = frozenset(w for w in norm(n['titulo']).split() if len(w) > 3)
        if (n['data'] and n['data'] < corte) or any(len(k & v) / max(1, len(k | v)) > 0.45 for v in vistos): continue
        vistos.append(k); n['tipo'] = tipo; itens.append(n)
itens.sort(key=lambda n: (PESO[n['tipo']], -(n['data'].timestamp() if n['data'] else 0)))
top = itens[:o.max]
hoje = datetime.date.today(); seg = hoje + datetime.timedelta(days=(7 - hoje.weekday()) % 7)
FAZER = '[REVISAR ANTES DE ENVIAR] O que fazer: ' + ('escrever 1 linha de leitura estratégica a partir da notícia 1, sem promessa e sem atacar ninguém.' if top else 'semana sem notícia relevante: sugerir 1 pauta própria do mandato.')
L = [f'*Alerta da Cidade · {o.cidade}/{o.uf}*', f'Semana até {seg:%d/%m/%Y} · para {o.nome}', '']
for i, n in enumerate(top, 1):
    L += [f'*{i}.* {n["titulo"]}', f'_{n["fonte"] or "fonte"} · {n["data"]:%d/%m}_' if n['data'] else f'_{n["fonte"]}_', n['link'], '']
if not top: L += ['Nenhuma notícia nova nos últimos 7 dias nas buscas salvas.', '']
L += [FAZER, '', 'Fonte: Google Notícias (busca pública). Lindson Almeida']
os.makedirs(o.saida, exist_ok=True)
base = os.path.join(o.saida, f'alerta-{norm(o.nome).replace(" ", "-")}-{seg:%Y-%m-%d}')
open(base + '.txt', 'w').write('\n'.join(L))
e = html.escape
li = ''.join(f'<li><a href="{e(n["link"])}">{e(n["titulo"])}</a><span>{e(n["fonte"])}{" · " + n["data"].strftime("%d/%m") if n["data"] else ""} · {e(n["tipo"])}</span></li>' for n in top)
open(base + '.html', 'w').write(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Alerta da Cidade</title>
<style>body{{background:#111214;color:#F1F0ED;font:17px/1.5 Archivo,system-ui,sans-serif;max-width:720px;margin:0 auto;padding:40px 16px}}h1{{font:400 44px/1 Anton,Impact,sans-serif;text-transform:uppercase}}
.k{{font:13px ui-monospace,monospace;letter-spacing:.18em;text-transform:uppercase;color:#9AA0A8}}ol{{padding-left:22px}}li{{margin:18px 0;border-top:2px solid #E30613;padding-top:12px}}a{{color:#F1F0ED}}li span{{display:block;color:#9AA0A8;font-size:14px}}
.rev{{border:1.5px dashed #9AA0A8;padding:14px;color:#c9c8c4}}</style></head><body><div class="k">Alerta da Cidade · {e(o.cidade)}/{e(o.uf)}</div><h1>Semana até {seg:%d/%m}</h1><p>Para {e(o.nome)}</p><ol>{li or "<p>Nenhuma notícia nova.</p>"}</ol><p class="rev">{e(FAZER)}</p><p class="k">Fonte: Google Notícias · Lindson Almeida</p></body></html>''')
print(base + '.txt'); print(base + '.html')
