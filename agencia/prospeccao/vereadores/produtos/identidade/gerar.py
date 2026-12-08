# Identidade da linha de entrada para vereadores (conta Zuleide, 07/12/2026)
# Gera SVG (fontes embutidas, subset) para logos, selos, capas e cards.
# Referencias copiadas (ver README): Eurasia Group Top Risks (ranking/tipografia, Mapa),
# Pentagram Coqual (numero heroi ampliado, Radar/Alerta/Prestacao),
# The Economist 2018 (um unico vermelho sobre sistema neutro).
import base64, io, os
from fontTools.ttLib import TTFont
from fontTools import subset

D = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(D, 'fontes')
OUT = D
G, CARD, CREAM, INK, GREY = '#111214', '#2A2D33', '#F1F0ED', '#15161A', '#9AA0A8'
PARTY = '#E30613'  # PDT, demo
CHARS = ''.join(chr(c) for c in range(0x20, 0x7f)) + 'ÀÁÂÃÇÉÊÍÓÔÕÚàáâãçéêíóôõúº°ª·—–→×’“”…%'

_fonts = {}
def font_b64(fn):
    if fn not in _fonts:
        opt = subset.Options(); opt.layout_features = ['*']; opt.notdef_outline = True
        f = TTFont(os.path.join(F, fn))
        s = subset.Subsetter(opt); s.populate(text=CHARS); s.subset(f)
        b = io.BytesIO(); f.save(b); _fonts[fn] = base64.b64encode(b.getvalue()).decode()
    return _fonts[fn]

def style(fams):
    m = {'Anton': 'Anton-Regular.ttf', 'Archivo': 'Archivo.ttf', 'ArchivoI': 'Archivo-Italic.ttf',
         'Plex': 'IBMPlexMono-Regular.ttf'}
    css = ''
    for k in fams:
        fam = 'Archivo' if k == 'ArchivoI' else k
        st = 'italic' if k == 'ArchivoI' else 'normal'
        wt = '100 900' if fam == 'Archivo' else '400'
        css += (f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{wt};"
                f"src:url(data:font/ttf;base64,{font_b64(m[k])}) format('truetype');}}")
    return f'<style>{css}</style>'

# medidas
_tt = {}
def width(text, fam, size, ls=0):
    fn = {'Anton': 'Anton-Regular.ttf', 'Archivo': 'Archivo.ttf', 'ArchivoI': 'Archivo-Italic.ttf',
          'Plex': 'IBMPlexMono-Regular.ttf'}[fam]
    if fn not in _tt:
        t = TTFont(os.path.join(F, fn)); _tt[fn] = (t.getBestCmap(), t['hmtx'], t['head'].unitsPerEm)
    cmap, hm, upm = _tt[fn]
    w = sum(hm[cmap.get(ord(c), cmap[32])][0] for c in text)
    return w * size / upm + ls * len(text)

def wrap(text, fam, size, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if width(t, fam, size) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')

def T(x, y, s, fam, size, fill, ls=0, anchor='start', weight=None, italic=False):
    f = 'Archivo' if fam == 'ArchivoI' else fam
    w = f' font-weight="{weight}"' if weight else (' font-weight="400"' if f == 'Archivo' else '')
    it = ' font-style="italic"' if italic or fam == 'ArchivoI' else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f}" font-size="{size}"{w}{it} fill="{fill}" '
            f'letter-spacing="{ls}" text-anchor="{anchor}">{esc(s)}</text>')

def svg(w, h, body, fams, bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'{style(fams)}{b}{body}</svg>')

def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s)

# ---------- simbolos (master 64 px de altura, traco 2 px, cantos retos) ----------
SYMW = {'radar': 64, 'mapa': 96, 'alerta': 96, 'prestacao': 84}
def sym(k, fg, x=0, y=0, s=1, seal=False):
    a = f'stroke="{fg}" stroke-width="2" fill="none" stroke-linecap="square" stroke-linejoin="miter"'
    if k == 'radar':
        g = (f'<path d="M46 46 A28 28 0 0 0 18 18" {a}/>' +
             ('' if seal else f'<line x1="4" y1="46" x2="60" y2="46" {a}/>') +
             f'<circle cx="18" cy="46" r="5" fill="{PARTY}"/>')
    elif k == 'mapa':
        g = ''
        rows = [32] if seal else [18, 32, 46]
        cols = [34, 48, 62] if seal else [6 + 14 * i for i in range(7)]
        for ri, yy in enumerate(rows):
            for ci, xx in enumerate(cols):
                hollow = (seal and ci == 1) or (not seal and ri == 0 and ci == 3)
                if hollow: g += f'<circle cx="{xx}" cy="{yy}" r="4" fill="none" stroke="{PARTY}" stroke-width="2"/>'
                else: g += f'<circle cx="{xx}" cy="{yy}" r="5" fill="{fg}"/>'
    elif k == 'alerta':
        g = ''
        for i in range(7):
            xx = 6 + 14 * i
            g += (f'<circle cx="{xx}" cy="32" r="5" fill="{PARTY}"/>' if i == 0 else
                  f'<circle cx="{xx}" cy="32" r="4" fill="none" stroke="{fg}" stroke-width="2"/>')
    else:
        off = 18 if seal else 0
        g = (f'<path d="M{14+off} 8 H{38+off} L{48+off} 18 V56 H{14+off} Z" {a}/>'
             f'<path d="M{38+off} 8 V18 H{48+off}" {a}/>' +
             ('' if seal else f'<line x1="48" y1="38" x2="70" y2="38" {a}/><circle cx="76" cy="38" r="5" fill="{PARTY}"/>'))
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'

P = {
    'radar': dict(nome='Radar da Cadeira', a='RADAR', b='DA CADEIRA'),
    'mapa': dict(nome='Mapa da Câmara', a='MAPA', b='DA CÂMARA'),
    'alerta': dict(nome='Alerta da Cidade', a='ALERTA', b='DA CIDADE'),
    'prestacao': dict(nome='Prestação do Mandato', a='PRESTAÇÃO', b='DO MANDATO'),
}

def lockup(k, fg, sub, x, y, s=1.0):
    """simbolo a esquerda, palavra Anton e complemento Plex Mono espacado. Retorna (svg, largura)."""
    p = P[k]; sc = 2 * s
    sw = SYMW[k] * sc
    tx = x + sw + 36 * s
    A = 104 * s
    body = sym(k, fg, x, y, sc)
    # linha do simbolo em y+92*s (46*2); base do Anton alinhada a ela
    base = y + 92 * s
    body += T(tx, base, p['a'], 'Anton', round(A, 1), fg, ls=1 * s)
    body += T(tx + 2 * s, base + 50 * s, p['b'], 'Plex', round(20 * s, 1), sub, ls=round(7 * s, 1))
    wa = width(p['a'], 'Anton', A, 1 * s); wb = width(p['b'], 'Plex', 20 * s, 7 * s)
    return body, (tx - x) + max(wa, wb)

def logos():
    for k in P:
        for mode, bg, fg, sub in [('escuro', G, CREAM, GREY), ('claro', CREAM, INK, '#5C6169')]:
            body, w = lockup(k, fg, sub, 72, 48, 1.0)
            W = int(w + 144); H = 240
            save(f'logo-{k}-{mode}.svg', svg(W, H, body, ['Anton', 'Plex'], bg))
        # selo
        for mode, bg, fg in [('escuro', G, CREAM), ('claro', CREAM, INK)]:
            S = 200
            iw = SYMW[k] if k not in ('prestacao',) else 84
            sc = 1.5
            ix = (S - (64 if k == 'radar' else 96 if k in ('mapa', 'alerta') else 84) * sc) / 2
            body = (f'<rect x="1" y="1" width="{S-2}" height="{S-2}" fill="none" stroke="{fg}" stroke-width="2"/>'
                    + sym(k, fg, ix, 36, sc, seal=True)
                    + T(S / 2, 168, P[k]['nome'].upper(), 'Plex', 11, GREY if mode == 'escuro' else '#5C6169', ls=1.6, anchor='middle'))
            save(f'selo-{k}-{mode}.svg', svg(S, S, body, ['Plex'], bg))

# ---------- grade 1600x900 ----------
M, GUT = 96, 32
CW = (1600 - 2 * M - 11 * GUT) / 12
def col(n): return M + (n - 1) * (CW + GUT)
def span(a, b): return col(b) + CW - col(a)

def silhouette(x, y, w, h, label=True):
    cx = x + w / 2
    r = min(w, h) * 0.17
    hy = y + h * 0.40
    sh = (f'<path d="M{x+w*0.12:.0f} {y+h:.0f} C{x+w*0.14:.0f} {hy+r*2.1:.0f} {cx-r*1.6:.0f} {hy+r*1.55:.0f} {cx:.0f} {hy+r*1.55:.0f} '
          f'C{cx+r*1.6:.0f} {hy+r*1.55:.0f} {x+w*0.86:.0f} {hy+r*2.1:.0f} {x+w*0.88:.0f} {y+h:.0f} Z" fill="#3A3E45"/>')
    b = (f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{CARD}"/>'
         f'<circle cx="{cx:.0f}" cy="{hy:.0f}" r="{r:.0f}" fill="#3A3E45"/>' + sh)
    if label:
        b += T(x + 24, y + 40, 'FOTO DO VEREADOR · P&B', 'Plex', 14, GREY, ls=2)
    return b

def sig(y=804): return T(96, y, 'por Lindson Almeida', 'Plex', 16, GREY)
def exemplo(x, y): return T(x, y, 'NÚMERO DE EXEMPLO', 'Plex', 13, GREY, ls=2.4)
def label(x, y, s): return T(x, y + 18, s, 'Plex', 18, GREY, ls=2.2)

def cover_radar():
    b = label(96, 96 - 18 + 0, 'RADAR DA CADEIRA · CHAPA PDT · CIDADE EXEMPLO 2024')
    b += exemplo(96, 236)
    b += T(90, 560, '412', 'Anton', 340, CREAM)
    b += f'<rect x="96" y="604" width="480" height="2" fill="{PARTY}"/>'
    b += T(96, 662, 'votos entre você e o 1º suplente', 'Archivo', 28, CREAM)
    b += silhouette(col(9), 0, 1600 - col(9), 900)
    b += sig()
    return b

def cover_mapa():
    b = label(96, 78, 'MAPA DA CÂMARA · CIDADE EXEMPLO · 21 CADEIRAS')
    b += exemplo(96, 180)
    b += T(96, 306, 'Nº', 'Anton', 96, CREAM, ls=1)
    b += T(96 + width('Nº', 'Anton', 96, 1) + 20, 470, '9', 'Anton', 300, CREAM)
    b += T(96, 526, 'sua posição entre 21 cadeiras', 'Archivo', 28, CREAM)
    b += silhouette(96, 564, span(1, 3), 200, label=False)
    b += T(96 + 16, 564 + 30, 'FOTO DO VEREADOR', 'Plex', 12, GREY, ls=2)
    # grade de cadeiras, colunas 7-12, 3 linhas x 7 (ordenadas por forca)
    x0 = col(7) + 40; pitch = 64; y0 = 300
    for r in range(3):
        b += T(x0 - 40, y0 + r * 120 + 5, f'{r*7+1:02d}', 'Plex', 13, GREY, ls=1)
        for c in range(7):
            n = r * 7 + c + 1
            cx = x0 + 40 + c * pitch; cy = y0 + r * 120
            b += f'<circle cx="{cx}" cy="{cy}" r="12" fill="{PARTY if n == 9 else CREAM}"/>'
    b += f'<rect x="{x0}" y="{y0+330}" width="{40+6*pitch+12+12}" height="2" fill="#3A3E45"/>'
    b += T(x0, y0 + 362, 'MAIS FORTE → MAIS FRÁGIL', 'Plex', 13, GREY, ls=2.4)
    b += sig()
    return b

def cover_alerta():
    b = label(96, 78, 'ALERTA DA CIDADE · SEG 07.12')
    b += exemplo(96, 196)
    b += T(90, 470, '23', 'Anton', 300, CREAM)
    b += T(96, 526, 'vezes que seu nome', 'Archivo', 28, CREAM)
    b += T(96, 562, 'apareceu na semana', 'Archivo', 28, CREAM)
    x = col(6) + 40; w = 1600 - 96 - x
    heads = [('Câmara vota o orçamento de 2027 em primeira discussão', 'PORTAL LOCAL · 03.12'),
             ('Moradores pedem iluminação na avenida principal', 'RÁDIO DA CIDADE · 04.12'),
             ('Vereador rival anuncia emenda para a saúde', 'JORNAL REGIONAL · 05.12')]
    y = 236
    b += T(x, 196, 'MANCHETES DE EXEMPLO', 'Plex', 13, GREY, ls=2.4)
    for i, (h, src) in enumerate(heads):
        b += f'<rect x="{x}" y="{y-2}" width="{w}" height="1" fill="#3A3E45"/>'
        b += T(x, y + 44, f'{i+1:02d}', 'Plex', 18, GREY, ls=1)
        ls_ = wrap(h, 'Archivo', 28, w - 72)
        for j, ln in enumerate(ls_):
            b += T(x + 72, y + 44 + j * 38, ln, 'Archivo', 28, CREAM)
        yy = y + 44 + (len(ls_) - 1) * 38 + 34
        b += T(x + 72, yy, src, 'Plex', 14, GREY, ls=1.6)
        y = yy + 40
    b += f'<rect x="{x}" y="{y-2}" width="{w}" height="1" fill="#3A3E45"/>'
    y += 70
    b += f'<rect x="{x}" y="{y-10}" width="48" height="2" fill="{PARTY}"/>'
    for j, ln in enumerate(wrap('Leitura: responda à emenda do rival antes da sessão de quinta.', 'ArchivoI', 28, w - 72)):
        b += T(x + 72, y + j * 38, ln, 'ArchivoI', 28, CREAM)
    b += sig()
    return b

def cover_prestacao():
    b = label(96, 78, 'PRESTAÇÃO DO MANDATO · NOV · 1.240 CONTATOS COM CONSENTIMENTO')
    b += exemplo(96, 236)
    b += T(90, 560, '38%', 'Anton', 300, CREAM)
    b += f'<rect x="96" y="604" width="480" height="2" fill="#3A3E45"/>'
    b += T(96, 662, 'responderam a prestação de contas', 'Archivo', 28, CREAM)
    b += f'<circle cx="{96+480+14}" cy="605" r="6" fill="{PARTY}"/>'
    b += silhouette(col(8), 0, 1600 - col(8), 900)
    b += sig()
    return b

COVERS = {'radar': cover_radar, 'mapa': cover_mapa, 'alerta': cover_alerta, 'prestacao': cover_prestacao}

# ---------- cards de oferta 1080x1350 ----------
CARDS = {
    'radar': dict(t='Quantos votos separam você do suplente?',
                  i=['A conta da sua chapa em 2024, com dado oficial do TSE', 'Quantos votos faltam para cada suplente',
                     'Os 3 nomes mais perto da sua vaga, só com informação pública'],
                  prazo='72 h', preco='R$ 297', per='', btn='Quero meu Radar',
                  tiers=[('Normal · 72 h', 'a partir de', 'R$ 297', ''), ('Prioridade · 48 h', 'a partir de', 'R$ 347', ''), ('Urgente · 24 h', 'a partir de', 'R$ 397', '')],
                  nota='VALOR VIRA CRÉDITO NA GESTÃO EM 30 DIAS'),
    'mapa': dict(t='Onde você está na fila da Câmara?',
                 i=['Todos os eleitos e suplentes da sua Câmara', 'Quem tem a cadeira mais frágil',
                    'Em que lugar você está nessa fila'],
                 prazo='48 h', preco='R$ 197', per='', btn='Quero o Mapa',
                 tiers=[('Normal · 48 h', 'a partir de', 'R$ 197', ''), ('Urgente · 24 h', 'a partir de', 'R$ 247', '')],
                 nota='VALOR VIRA CRÉDITO NA GESTÃO EM 30 DIAS'),
    'alerta': dict(t='O que falaram de você esta semana?',
                   i=['Toda segunda, o que saiu sobre você, os rivais e a Câmara',
                      'Uma linha dizendo o que fazer com isso', 'Tudo guardado num painel só seu'],
                   prazo='1ª edição na próxima segunda', preco='R$ 297', per='/tri', btn='Receber às segundas',
                   tiers=[('Trimestral · 3 meses', 'a partir de', 'R$ 297', '/tri'), ('Anual · 12 meses', 'a partir de', 'R$ 970', '/ano'), ('Alerta + Conversa · 30 min/mês', '', 'sob consulta', '')],
                   nota='1ª EDIÇÃO NA PRÓXIMA SEGUNDA'),
    'prestacao': dict(t='Seu mandato chegando a quem pediu para receber',
                      i=['Envio mensal só para quem autorizou o gabinete',
                         'Cada resposta registrada', 'Relatório do mês: quem respondeu e o quê'],
                      prazo='Depois do parecer jurídico', preco='', per='/mês', btn='Entrar na lista de espera',
                      nota='EM VALIDAÇÃO JURÍDICA'),
}

def card(k):
    c = CARDS[k]; X = 88; W = 1080 - 2 * X
    b, _ = lockup(k, CREAM, GREY, X, 72, 0.62)
    y = 300
    for j, ln in enumerate(wrap(c['t'], 'Archivo', 56, W)):
        b += T(X - 3, y + j * 66, ln, 'Archivo', 56, CREAM, weight=600, ls=-1)
    y += (j) * 66 + 80
    b += T(X, y, 'VOCÊ RECEBE', 'Plex', 16, GREY, ls=3)
    y += 28
    for n, it in enumerate(c['i']):
        b += f'<rect x="{X}" y="{y}" width="{W}" height="1" fill="#3A3E45"/>'
        lines = wrap(it, 'Archivo', 30, W - 96)
        for j, ln in enumerate(lines):
            b += T(X + 96, y + 50 + j * 40, ln, 'Archivo', 30, CREAM)
        b += T(X, y + 50, f'{n+1:02d}', 'Plex', 20, GREY, ls=1)
        y += 50 + (len(lines) - 1) * 40 + 28
    b += f'<rect x="{X}" y="{y}" width="{W}" height="1" fill="#3A3E45"/>'
    y += 60
    half = X + W / 2 + 16
    if c.get('tiers'):
        y -= 12
        b += T(X, y, 'PRAZO E VALOR', 'Plex', 16, GREY, ls=3)
        y += 4
        for n, (lab, pre, val, per) in enumerate(c['tiers']):
            y += 84
            b += T(X, y, lab, 'Archivo', 32, CREAM, weight=600)
            if n == 0:
                b += f'<circle cx="{X-30}" cy="{y-11}" r="6" fill="{PARTY}"/>'
            big = val.startswith('R$')
            vw = width(val, 'Anton', 42, 1) if big else width(val, 'Archivo', 30)
            pw2 = width(per, 'Archivo', 24) + 4 if per else 0
            xr = X + W - pw2 - vw
            if big: b += T(xr, y, val, 'Anton', 42, CREAM, ls=1)
            else: b += T(xr, y, val, 'Archivo', 30, GREY)
            if per: b += T(X + W - pw2 + 4, y, per, 'Archivo', 24, CREAM)
            if pre: b += T(xr - 12, y, pre, 'Archivo', 22, GREY, anchor='end')
            b += f'<rect x="{X}" y="{y+28}" width="{W}" height="1" fill="#3A3E45"/>'
        assert y + 40 < 1350 - 232, (k, y)
    else:
        b += T(X, y, 'PRAZO', 'Plex', 16, GREY, ls=3)
        b += T(half, y, 'VALOR', 'Plex', 16, GREY, ls=3)
        pz = wrap(c['prazo'], 'Archivo', 34, W / 2 - 40)
        for jj, ln in enumerate(pz):
            b += T(X, y + 52 + jj * 42, ln, 'Archivo', 34, CREAM, weight=600)
        if c['preco']:
            b += T(half, y + 56, 'a partir de', 'Archivo', 24, GREY)
            pw = width('a partir de ', 'Archivo', 24)
            b += T(half + pw, y + 56, c['preco'], 'Anton', 56, CREAM, ls=1)
            if c['per']:
                b += T(half + pw + width(c['preco'], 'Anton', 56, 1) + 6, y + 56, c['per'], 'Archivo', 26, CREAM)
        else:
            b += T(half, y + 52, 'Sem venda por enquanto', 'Archivo', 30, CREAM)
        assert y + 56 + 40 < 1350 - 232, (k, y)
    # botao (bloco reto, sem pilula)
    by = 1350 - 96 - 96 - 40
    b += f'<rect x="{X}" y="{by}" width="{W}" height="96" fill="{CREAM}"/>'
    b += T(X + 36, by + 60, c['btn'], 'Archivo', 32, INK, weight=600)
    b += f'<line x1="{X+W-92}" y1="{by+48}" x2="{X+W-40}" y2="{by+48}" stroke="{INK}" stroke-width="2"/>'
    b += f'<path d="M{X+W-54} {by+36} L{X+W-40} {by+48} L{X+W-54} {by+60}" fill="none" stroke="{INK}" stroke-width="2"/>'
    b += T(X, 1350 - 72, 'por Lindson Almeida', 'Plex', 16, GREY)
    if c.get('nota'):
        b += T(1080 - X, 1350 - 72, c['nota'], 'Plex', 14, GREY, ls=2, anchor='end')
    return b

if __name__ == '__main__':
    logos()
    for k, f in COVERS.items():
        save(f'capa-{k}.svg', svg(1600, 900, f(), ['Anton', 'Archivo', 'ArchivoI', 'Plex'], G))
    for k in CARDS:
        save(f'card-{k}.svg', svg(1080, 1350, card(k), ['Anton', 'Archivo', 'Plex'], G))
    print('ok')
