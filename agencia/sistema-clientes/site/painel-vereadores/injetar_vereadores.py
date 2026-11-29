#!/usr/bin/env python3
# Aba "Vereadores" do admin (pedido do Lindson, 29/11/2026). Faz duas coisas no repo privado CentralLindsonALmeida:
# 1) gera functions/_vereadores_idx.js (fora do site público: /functions é bloqueado) com PDFs de dossiê servidos atrás do login
#    (painel/admin-rede/dossie-*/*.pdf), os prompts da extensão (agencia/prospeccao/vereador/PROMPT-DOSSIE-*.md) e dados de cidade
#    (cidades.json aqui ao lado: só com fonte; sem fonte = "a levantar");
# 2) põe o link no menu (depois de "Robôs"/"SDR") e ../admin-vereadores.js entre <!--vereadores--> no painel/admin.html. Idempotente.
# Uso: python3 injetar_vereadores.py [/home/user/centrallindsonalmeida]
import glob, json, os, re, sys, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(D, '..', '..', '..', '..'))
LINK = '<a href="#vereadores" data-v="vereadores"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 21h18M5 21V10l7-5 7 5v11M9 21v-6h6v6"/></svg>Vereadores</a>'
def slug(s):
    s = unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'^-|-$', '', re.sub(r'[^a-z0-9]+', '-', s))
def versao(f):
    m = re.search(r'v(\d+)\.pdf$', f, re.I); return (os.path.basename(f).startswith('Dossi'), int(m.group(1)) if m else 1)
def indice(priv):
    dossies = {}
    # 1) dossiês em dados/clientes-arquivos/<slug>/ (servidos por /api/vereadores?pdf=, só admin); versão mais nova por pasta
    for pasta in sorted(glob.glob(os.path.join(priv, 'dados', 'clientes-arquivos', '*'))):
        fs = [f for f in glob.glob(os.path.join(pasta, '*.pdf')) if 'dossi' in os.path.basename(f).lower()]
        if fs: dossies[os.path.basename(pasta)] = '/api/vereadores?pdf=' + os.path.basename(pasta)
    # 2) cópias atrás do login em painel/admin-rede/dossie-*/ (link direto)
    for f in sorted(glob.glob(os.path.join(priv, 'painel', 'admin-rede', 'dossie-*', '*.pdf'))):
        pasta = os.path.basename(os.path.dirname(f))[len('dossie-'):]
        dossies[pasta] = '/' + os.path.relpath(f, priv).replace(os.sep, '/')
    arquivos = {}
    for pasta in sorted(glob.glob(os.path.join(priv, 'dados', 'clientes-arquivos', '*'))):
        fs = [f for f in glob.glob(os.path.join(pasta, '*.pdf')) if 'dossi' in os.path.basename(f).lower()]
        if fs: arquivos[os.path.basename(pasta)] = '/' + os.path.relpath(max(fs, key=versao), priv).replace(os.sep, '/')
    prompts = {}
    for f in sorted(glob.glob(os.path.join(RAIZ, 'agencia', 'prospeccao', 'vereador', 'PROMPT-DOSSIE-*.md'))):
        nome = os.path.basename(f)[len('PROMPT-DOSSIE-'):-3]
        if 'COMPLEMENTO' in nome: continue  # o principal vale; complemento fica no repo
        m = re.search(r'```\n(.*?)\n```', open(f, encoding='utf-8').read(), re.S)
        if m: prompts[slug(nome)] = m.group(1).strip()
    cj = os.path.join(D, 'cidades.json'); cidades = json.load(open(cj, encoding='utf-8')) if os.path.exists(cj) else {}
    ej = os.path.join(D, 'dossies-enviados.json'); env = json.load(open(ej, encoding='utf-8')) if os.path.exists(ej) else {}
    return {'enviados': env.get('enviados', []), 'pendentes': env.get('pendentes', []), 'dossies': dossies, 'arquivos': arquivos, 'prompts': prompts, 'cidades': cidades, 'tse': tse2024()}
def tse2024():
    # Votos de vereador 2024 do TSE (tse2024.json aqui ao lado, gerado com fonte e data; ambíguo = fora). Por cidade, os eleitos
    # da base em ordem de votos: rk = posição entre eleitos da base, prio 3 = Top 3, 2 = outro eleito, 1 = suplente, 0 = candidato.
    f = os.path.join(D, 'tse2024.json')
    if not os.path.exists(f): return {}
    L = json.load(open(f, encoding='utf-8'))['leads']; por = {}
    for i, v in L.items():
        if v['situacao'].startswith('eleito'): por.setdefault(v['cidade'], []).append(i)
    out = {}
    for i, v in L.items():
        e = v['situacao'].startswith('eleito')
        rk = sorted(por[v['cidade']], key=lambda k: -L[k]['votos']).index(i) + 1 if e else None
        out[i] = {'votos': v['votos'], 'sit': v['situacao'], 'partido': v['partido'], 'urna': v['urna'], 'pos': v['pos'], 'posEleito': v['posEleito'],
                  'vagas': v['vagas'], 'rk': rk, 'prio': (3 if rk <= 3 else 2) if e else (1 if v['situacao'] == 'suplente' else 0)}
    return out
def injetar(out, priv=None):
    priv = priv or os.environ.get('CENTRAL_PRIV') or ('/home/user/centrallindsonalmeida' if os.path.isdir('/home/user/centrallindsonalmeida/dados') else out)
    idx = indice(priv)
    os.makedirs(os.path.join(out, 'functions'), exist_ok=True)
    open(os.path.join(out, 'functions', '_vereadores_idx.js'), 'w', encoding='utf-8').write(
        '// Gerado por agencia/sistema-clientes/site/painel-vereadores/injetar_vereadores.py (repo lindson). Não editar à mão.\nexport const IDX = ' + json.dumps(idx, ensure_ascii=False) + ';\n')
    caminho = os.path.join(out, 'painel', 'admin.html'); h = open(caminho, encoding='utf-8').read()
    if 'data-v="vereadores"' not in h:
        alvo = re.search(r'<a href="#robos" data-v="robos">.*?</a>', h, re.S) or re.search(r'<a href="#sdr" data-v="sdr">.*?</a>', h, re.S)
        if not alvo: raise SystemExit('Link da aba SDR/Robôs não achado no menu do admin.')
        h = h[:alvo.end()] + LINK + h[alvo.end():]
    bloco = '<!--vereadores-->\n<script>\n' + open(os.path.join(D, '..', 'admin-vereadores.js'), encoding='utf-8').read().replace('</', '<\\/') + '</script>\n<!--/vereadores-->'
    LINK2 = '<a href="#dossies" data-v="dossies"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M6 3h9l4 4v14H6zM14 3v5h5M9 13h7M9 17h5"/></svg>Dossiês enviados</a>'
    if 'data-v="dossies"' not in h: h = h.replace(LINK, LINK + LINK2, 1)
    js2 = open(os.path.join(D, '..', 'admin-dossies.js'), encoding='utf-8').read()
    bloco = bloco.replace('</script>\n<!--/vereadores-->', '</script>\n<script>\n' + js2.replace('</', '<\\/') + '</script>\n<!--/vereadores-->')
    if '<!--vereadores-->' in h: h = re.sub(r'<!--vereadores-->.*?<!--/vereadores-->', lambda m: bloco, h, flags=re.S)
    else: h = h.replace('</body>', bloco + '\n</body>', 1) if '</body>' in h else h.rstrip('\n') + '\n' + bloco + '\n'
    open(caminho, 'w', encoding='utf-8').write(h)
    return f"ok ({len(idx['dossies'])} dossiês, {len(idx['prompts'])} prompts, {len(idx['cidades'])} cidades com dado, {len(idx['tse'])} com votos TSE 2024)"
if __name__ == '__main__': print('aba Vereadores:', injetar(sys.argv[1] if len(sys.argv) > 1 else '/home/user/centrallindsonalmeida'))
