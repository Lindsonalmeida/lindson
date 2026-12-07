#!/usr/bin/env python3
"""Carregador do TSE 2024 para qualquer cidade (conta Zuleide, 07/12/2026).
Fonte oficial: resultados.tse.jus.br/oficial/ele2024/619 (divulgação JSON, mesma URL dos dossiês).
Uso: python3 tse.py MA TIMON  -> resumo da Câmara; cache em motor/cache/tse/.
Sem rede: procura o arquivo nas 37+ pastas do privado (dados/clientes-arquivos/*/material/tse/)."""
import json, os, sys, glob, unicodedata, urllib.request
D = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(D, 'cache', 'tse')
CENTRAL = os.environ.get('CENTRAL', '/home/user/centrallindsonalmeida')
BASE = 'https://resultados.tse.jus.br/oficial/ele2024/619'
def norm(s): return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().upper().strip()
def _get(url, dest):
    if os.path.exists(dest): return json.load(open(dest))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    data = urllib.request.urlopen(req, timeout=60).read()
    open(dest, 'wb').write(data); return json.loads(data)
def municipios():
    return _get(f'{BASE}/config/mun-e000619-cm.json', os.path.join(CACHE, 'mun-e000619-cm.json'))
def codigo(uf, cidade):
    uf = uf.lower()
    for a in municipios()['abr']:
        if a['cd'] == uf:
            for m in a['mu']:
                if norm(m['nm']) == norm(cidade): return m['cd'], m['nm']
    raise SystemExit(f'Cidade não achada no TSE: {cidade}/{uf.upper()}')
def _local(uf, cod, cargo):
    for f in glob.glob(f'{CENTRAL}/dados/clientes-arquivos/*/material/tse/r_{uf}_{cargo}.json'):
        try:
            if json.load(open(f)).get('cdabr') == cod: return f
        except Exception: pass
def bruto(uf, cidade, cargo='0013'):
    uf = uf.lower()
    try: cod, nome = codigo(uf, cidade)
    except Exception as e:
        if isinstance(e, SystemExit): raise
        cod, nome = None, cidade.upper()
    dest = os.path.join(CACHE, f'{uf}{cod}-c{cargo}.json')
    if cod:
        try: return _get(f'{BASE}/dados/{uf}/{uf}{cod}-c{cargo}-e000619-u.json', dest), nome, f'{BASE}/dados/{uf}/{uf}{cod}-c{cargo}-e000619-u.json'
        except Exception: pass
    for f in glob.glob(f'{CENTRAL}/dados/clientes-arquivos/*/material/tse/r_{uf}_{cargo}.json'):
        j = json.load(open(f))
        if cod is None or j.get('cdabr') == cod: return j, nome, f + ' (cópia local do TSE)'
    raise SystemExit('TSE fora do ar e cidade sem cópia local.')
def n(x): return int(str(x or '0').replace('.', '') or 0)
def camara(uf, cidade):
    """Câmara 2024: chapas (agremiações), candidatos, eleitos, suplentes, quocientes."""
    j, nome, fonte = bruto(uf, cidade)
    c = j['carg'][0]; qe = n(c.get('qe')); vagas = n(c.get('nv'))
    chapas, cands = [], []
    for a in c['agr']:
        nom = sum(n(p.get('tvtn')) for p in a['par']); leg = sum(n(p.get('tvtl')) for p in a['par']); tot = nom + leg
        ch = dict(id=a['n'], nome=a['nm'], sigla=a['com'].replace(' / ', '/'), tipo={'i': 'partido', 'f': 'federação', 'c': 'coligação'}.get(a['tp'], a['tp']),
                  votos=tot, nominais=nom, legenda=leg, vagas=n(a.get('vag')), qp=(tot / qe if qe else 0), cands=[])
        for p in a['par']:
            for x in p['cand']:
                st = x['st']; el = st.startswith('Eleito')
                cd = dict(nome=x['nmu'].strip(), civil=x['nm'], numero=x['n'], partido=p['sg'], chapa=ch['sigla'], votos=n(x['vap']),
                          pct=x['pvap'], situacao=st, eleito=el, suplente=(st == 'Suplente'), sq=x['sqcand'], valido=x.get('dvt', ''))
                ch['cands'].append(cd); cands.append(cd)
        ch['cands'].sort(key=lambda z: -z['votos'])
        ch['eleitos'] = [z for z in ch['cands'] if z['eleito']]
        ch['suplentes'] = [z for z in ch['cands'] if z['suplente']]
        chapas.append(ch)
    chapas.sort(key=lambda z: -z['votos'])
    v = j.get('v', {}); e = j.get('e', {})
    return dict(uf=uf.upper(), cidade=nome, vagas=vagas, qe=qe, validos=n(v.get('vv')), aptos=n(e.get('te')), comparec=n(e.get('c')),
                chapas=chapas, cands=sorted(cands, key=lambda z: -z['votos']), fonte=fonte, data_tse=j.get('dg'))
def achar(cm, nome):
    k = norm(nome)
    hits = [c for c in cm['cands'] if norm(c['nome']) == k] or [c for c in cm['cands'] if k in norm(c['nome']) or k in norm(c['civil'])]
    if len(hits) != 1: raise SystemExit(f'Nome "{nome}": {len(hits)} resultados {[h["nome"] for h in hits]}')
    return hits[0]
FOTO = 'https://resultados.tse.jus.br/oficial/ele2024/619/fotos/{uf}/{sq}.jpeg'  # foto pública do candidato (padrão do dossiê)
if __name__ == '__main__':
    cm = camara(sys.argv[1], ' '.join(sys.argv[2:]))
    print(f"{cm['cidade']}/{cm['uf']} · {cm['vagas']} vagas · QE {cm['qe']} · válidos {cm['validos']} · fonte {cm['fonte']}")
    for ch in cm['chapas']:
        print(f"  {ch['sigla']:<22} {ch['votos']:>7} votos · QP {ch['qp']:.2f} · {ch['vagas']} vagas · eleitos: {', '.join(z['nome'] for z in ch['eleitos'])}")
