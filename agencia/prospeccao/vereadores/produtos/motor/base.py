"""Base visual da linha Vereador (identidade de produtos/identidade: grafite, creme, 1 cor do partido; Anton + Archivo + Plex Mono)."""
import os, html, subprocess, base64
D = os.path.dirname(os.path.abspath(__file__)); FONT = os.path.join(D, '..', 'identidade', 'fontes')
# Cor do partido = a que os dossiês já usaram (maioria em dados/clientes-arquivos/*/dados.json, 07/12/2026).
CORES = {'MDB': '#12A04B', 'PL': '#1A64C8', 'PP': '#33B5F0', 'PSD': '#1F6FD1', 'PSB': '#E30613', 'PDT': '#E30613', 'PT': '#D7141A',
         'PSDB': '#2E8BE6', 'CIDADANIA': '#2E8BE6', 'UNIÃO': '#1F5FC4', 'PODE': '#2FB36B', 'SOLIDARIEDADE': '#F26B21', 'AVANTE': '#F07D1A',
         'AGIR': '#1E5BB8', 'REPUBLICANOS': '#1F6FD1', 'PC do B': '#D7141A', 'PV': '#12A04B', 'PSOL': '#F2B90C', 'REDE': '#0E8C8C',
         'NOVO': '#F26B21', 'MOBILIZA': '#0E8C8C', 'PRTB': '#12A04B', 'PRD': '#1A64C8', 'DC': '#1F6FD1', 'PMB': '#6B4BC3'}
def cor(partido): return CORES.get(partido, '#E30613')
def e(s): return html.escape(str(s))
def f(nr): return f'{nr:,}'.replace(',', '.')
def pct(a, b, d=1): return (f'{100*a/b:.{d}f}%'.replace('.', ',')) if b else '—'
def foto_data(p):
    if not p or not os.path.exists(p): return None
    ext = 'jpeg' if p.lower().endswith(('jpg', 'jpeg')) else p.rsplit('.', 1)[-1]
    return f'data:image/{ext};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def css(A):
    ff = lambda n, fn, st='normal', w='400': f"@font-face{{font-family:'{n}';src:url('file://{FONT}/{fn}');font-style:{st};font-weight:{w}}}"
    return ff('Anton', 'Anton-Regular.ttf') + ff('Archivo', 'Archivo.ttf', w='100 900') + ff('Archivo', 'Archivo-Italic.ttf', 'italic', '100 900') + ff('Plex', 'IBMPlexMono-Regular.ttf') + f"""
@page{{size:1600px 900px;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Archivo;color:#F1F0ED;background:#111214}}
.pg{{width:1600px;height:900px;position:relative;overflow:hidden;background:#111214;page-break-after:always;padding:96px 120px}}
.pg.cl{{background:#F1F0ED;color:#15161A}}.pg.ac{{background:{A}}}
.top{{position:absolute;top:44px;left:120px;right:120px;display:flex;justify-content:space-between;font:400 15px Plex;letter-spacing:.22em;text-transform:uppercase;color:#9AA0A8}}
.bot{{position:absolute;bottom:40px;left:120px;right:120px;display:flex;justify-content:space-between;font:400 13px Plex;letter-spacing:.06em;color:#8A9098}}
.cl .bot,.cl .top{{color:#6B7078}}
h1{{font:400 96px/0.98 Anton;text-transform:uppercase;letter-spacing:.005em}}h1 em,h2 em{{font-style:normal;color:{A}}}
h2{{font:400 64px/1.02 Anton;text-transform:uppercase}}
.ac h1 em,.ac h2 em{{color:#111214}}
.k{{font:400 15px Plex;letter-spacing:.2em;text-transform:uppercase;color:#9AA0A8}}.cl .k{{color:#6B7078}}
.lead{{font:400 28px/1.42 Archivo;max-width:1040px;color:#D9D8D4}}.cl .lead{{color:#2A2D33}}
.hero{{font:400 300px/0.86 Anton;letter-spacing:-.01em}}
.rule{{height:3px;background:{A};width:600px;margin:34px 0}}
.mono{{font-family:Plex}}
table{{border-collapse:collapse;width:100%;font:400 22px Archivo}}td,th{{padding:13px 10px;border-bottom:1px solid #2A2D33;text-align:left}}
.cl td,.cl th{{border-color:#D3D1CB}}th{{font:400 13px Plex;letter-spacing:.16em;text-transform:uppercase;color:#9AA0A8}}
td.n,th.n{{text-align:right;font-variant-numeric:tabular-nums}}tr.me td{{color:{A};font-weight:700}}
.bar{{height:14px;background:#3A3D44}}.bar i{{display:block;height:100%;background:#F1F0ED}}.cl .bar{{background:#DDDBD5}}.cl .bar i{{background:#15161A}}
.bar.me i{{background:{A}!important}}
table.tight td,table.tight th{{padding:7px 8px}}td small{{color:#8A9098;font-size:.8em}}
.cols{{display:grid;gap:40px}}
.box{{border-top:3px solid {A};padding-top:22px}}
.big{{font:400 120px/1 Anton}}
.slot{{border:1.5px dashed #9AA0A8;padding:18px 22px;font:400 20px/1.45 Archivo;color:#9AA0A8;margin-top:14px}}
.cl .slot{{color:#6B7078}}
"""
def doc(title, A, pages):
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{e(title)}</title><style>{css(A)}</style></head><body>{"".join(pages)}</body></html>'
def page(body, cls='', top=('', ''), n='', fonte=''):
    return f'<section class="pg {cls}"><div class="top"><span>{e(top[0])}</span><span>{e(top[1])}</span></div>{body}<div class="bot"><span>{e(fonte)}</span><span>{e(n)}</span></div></section>'
def render(html_path, pdf_path, pngs='1'):
    subprocess.run(['node', os.path.join(D, 'render.js'), html_path, pdf_path, pngs], check=True, timeout=240)
