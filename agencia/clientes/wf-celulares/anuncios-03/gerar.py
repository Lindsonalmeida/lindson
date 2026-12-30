# WF Celulares · anuncios-03: 6 criativos de anúncio (18/12), versão Pro escura (Designer gráfico · conta Leandro · 10/11/2026)
# v1 (artes-01) REPROVADA: "quero algo mais premium, esse branco parece pobre".
# Base: preto profundo, grafite, titânio escuro e azul profundo; produto grande, luz de estúdio, reflexo em vidro preto,
# tipografia fina de keynote, preço elegante, selos em vidro fosco. Imagens: Apple Newsroom (press images) -
# uso autorizado pelo Lindson em 10/11 ("pode pegar as imagens na internet"); fontes no README.
# Composição copiada de (TEMPLATE.md, seção artes-02): apple.com/iphone-17-pro (produto central + título fino),
# keynote (número gigante), Bang & Olufsen (produto lateral + texto em coluna), Nothing (ficha numerada),
# Samsung Unpacked (lineup em perspectiva com reflexo), Apple Newsroom (close de câmera sangrado).
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..', 'identidade'))
import gerar3 as g
PRATA, BRANCO, TITA, TG = g.PRATA, g.BRANCO, g.TITA, g.TIT_GRAD
F = {'preto': 'radial-gradient(ellipse 80% 60% at 50% 55%,#1c1c1f,#000 70%)',
     'titanio': 'radial-gradient(ellipse 90% 70% at 50% 40%,#3a3632,#14120f 75%)',
     'azul': 'radial-gradient(ellipse 90% 70% at 50% 45%,#0f2350,#030812 75%)'}
GRAD = lambda t: f'<span style="background:{TG};-webkit-background-clip:text;color:transparent">{t}</span>'
VIDRO = 'background:rgba(255,255,255,.08);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);border:1px solid rgba(255,255,255,.16)'
selo = lambda t: f'<span style="display:inline-block;{VIDRO};border-radius:40px;padding:14px 28px;font:400 24px Inter;color:{BRANCO};margin:0 10px 12px 0">{t}</span>'
MARCA = f'<div style="display:flex;align-items:center;gap:14px">{g.sim_bm(64)}<span style="font:500 24px Inter;color:{BRANCO};letter-spacing:-.01em">WF Celulares</span></div>'
ZAP = f'<div style="font:300 24px Inter;color:{PRATA};letter-spacing:.02em">WhatsApp (98) 98827-1882</div>'
ILU = lambda pos='right:30px;top:28px': f'<div style="position:absolute;{pos};font:300 14px Inter;color:#6e6e73">Imagem ilustrativa · Apple Newsroom</div>'
def preco(v, t=120, al='left'):
    r, c = v.split(',')
    return (f'<div style="text-align:{al};font:200 {t}px/1 Inter;letter-spacing:-.04em;color:{BRANCO}"><span style="font-size:{t*.28}px;font-weight:300;vertical-align:top;margin-right:10px;color:{PRATA}">R$</span>'
            f'{r}<span style="font-size:{t*.34}px">,{c}</span></div>')
def chao(img, x, y, w, h, pos='50% 50%'):
    """produto + reflexo no vidro preto (copia o piso espelhado das keynotes)."""
    return (f'<img src="img/{img}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:cover;object-position:{pos}">'
            f'<img src="img/{img}" style="position:absolute;left:{x}px;top:{y+h}px;width:{w}px;height:{h}px;object-fit:cover;object-position:{pos};transform:scaleY(-1);opacity:.22;'
            f'-webkit-mask-image:linear-gradient(to top,#000,transparent 35%)">')
P = []
P = []
def sec(id, tom, corpo):
    P.append(f'<section class="f" id="{id}" style="width:1080px;height:1350px;background:#000"><div style="position:absolute;inset:0;background:{F[tom]}"></div>{corpo}</section>')
CTA = f'<span style="display:inline-block;background:{BRANCO};color:#000;border-radius:40px;padding:18px 38px;font:500 26px Inter">Chame no WhatsApp</span>'
ILU2 = ILU()

# 01 · iPhone 11 · lineup central + preço centralizado · titânio
sec('01-iphone-11', 'titanio', f'''
<div style="position:absolute;left:0;right:0;top:70px;display:flex;justify-content:center">{MARCA}</div>
<div style="position:absolute;left:0;right:0;top:170px;text-align:center;font:200 150px/1 Inter;letter-spacing:-.05em;color:{BRANCO}">iPhone {GRAD("11")}</div>
<div style="position:absolute;left:0;right:0;top:345px;text-align:center;font:300 30px Inter;color:{PRATA}">Branco · 128 GB</div>
{chao("11-lineup.png",160,430,760,470,"50% 50%")}
<div style="position:absolute;left:0;right:0;top:1000px">{preco("1.399,00",130,"center")}</div>
<div style="position:absolute;left:0;right:0;bottom:70px;text-align:center">{CTA}<div style="margin-top:16px">{ZAP}</div></div>{ILU2}''')

# 02 · 13 Pro Max · texto em coluna à esquerda, produto sangrando à direita · azul
sec('02-iphone-13-pro-max', 'azul', f'''
<img src="img/13.png" style="position:absolute;left:380px;top:470px;width:900px;height:720px;object-fit:contain">
<div style="position:absolute;left:70px;top:80px">{MARCA}</div>
<div style="position:absolute;left:70px;top:210px;font:300 28px Inter;color:{PRATA}">128 GB</div>
<div style="position:absolute;left:70px;top:255px;font:200 112px/1 Inter;letter-spacing:-.05em;color:{BRANCO}">iPhone 13<br>{GRAD("Pro Max")}</div>
<div style="position:absolute;left:70px;top:1040px">{preco("2.499,00")}</div>
<div style="position:absolute;left:70px;bottom:70px">{CTA}</div>
<div style="position:absolute;right:70px;bottom:88px">{ZAP}</div>{ILU2}''')

# 03 · 14 Pro Max 512 · close de câmera sangrado no topo + ficha · preto
sec('03-iphone-14-pro-max', 'preto', f'''
<img src="img/14.png" style="position:absolute;left:-40px;top:-40px;width:1160px;height:780px;object-fit:cover;object-position:50% 40%;-webkit-mask-image:linear-gradient(#000 70%,transparent)">
<div style="position:absolute;left:70px;top:740px;font:300 28px Inter;color:{PRATA}">Seminovo · 512 GB</div>
<div style="position:absolute;left:70px;top:785px;font:200 104px/1 Inter;letter-spacing:-.05em;color:{BRANCO}">iPhone 14 {GRAD("Pro Max")}</div>
<div style="position:absolute;left:70px;top:930px">{preco("3.850,00",120)}</div>
<div style="position:absolute;left:70px;bottom:70px">{CTA}</div>
<div style="position:absolute;right:70px;bottom:120px">{MARCA}</div><div style="position:absolute;right:70px;bottom:74px">{ZAP}</div>{ILU2}''')

# 04 · 15 Pro Max titânio natural · produto vertical à direita + kit em selos · titânio
sec('04-iphone-15-pro-max', 'titanio', f'''
<img src="img/15.jpg" style="position:absolute;left:470px;top:0;width:700px;height:1350px;object-fit:cover;object-position:0% 50%;-webkit-mask-image:linear-gradient(90deg,transparent,#000 30%)">
<div style="position:absolute;left:70px;top:80px">{MARCA}</div>
<div style="position:absolute;left:70px;top:230px;font:300 28px Inter;color:{PRATA}">Titânio natural · 256 GB</div>
<div style="position:absolute;left:70px;top:275px;font:200 112px/1 Inter;letter-spacing:-.05em;color:{BRANCO}">iPhone 15<br>{GRAD("Pro Max")}</div>
<div style="position:absolute;left:70px;top:560px;width:430px">{selo("Carregador")}{selo("Película")}{selo("Capa")}</div>
<div style="position:absolute;left:70px;top:1010px">{preco("3.950,00")}</div>
<div style="position:absolute;left:70px;bottom:70px">{CTA}<div style="margin-top:16px">{ZAP}</div></div>{ILU2}''')

# 05 · 17 Pro Max prata · título central no topo, lineup com reflexo · preto
sec('05-iphone-17-pro-max-prata', 'preto', f'''
<div style="position:absolute;left:0;right:0;top:70px;display:flex;justify-content:center">{MARCA}</div>
<div style="position:absolute;left:0;right:0;top:165px;text-align:center;font:300 28px Inter;color:{PRATA}">Seminovo · com garantia</div>
<div style="position:absolute;left:0;right:0;top:210px;text-align:center;font:200 112px/1 Inter;letter-spacing:-.05em;color:{BRANCO}">iPhone 17 {GRAD("Pro Max")}</div>
<div style="position:absolute;left:0;right:0;top:340px;text-align:center;font:300 34px Inter;color:{PRATA}">Prata · 256 GB</div>
{chao("17-lineup.jpg",140,430,800,470,"80% 50%")}
<div style="position:absolute;left:0;right:0;top:1010px">{preco("6.950,00",130,"center")}</div>
<div style="position:absolute;left:0;right:0;bottom:70px;text-align:center">{CTA}<div style="margin-top:16px">{ZAP}</div></div>{ILU2}''')

# 06 · 17 Pro Max laranja 512 · produto grande centro-baixo, número 512 gigante atrás · azul
sec('06-iphone-17-pro-max-laranja', 'azul', f'''
<div style="position:absolute;left:0;right:0;top:300px;text-align:center;font:200 460px/.8 Inter;letter-spacing:-.06em;opacity:.35">{GRAD("512")}</div>
<img src="img/17-orange.jpg" style="position:absolute;left:290px;top:420px;width:500px;height:560px;object-fit:cover;object-position:50% 50%">
<div style="position:absolute;left:70px;top:80px">{MARCA}</div>
<div style="position:absolute;left:70px;top:190px;font:200 96px/1 Inter;letter-spacing:-.05em;color:{BRANCO}">iPhone 17 {GRAD("Pro Max")}</div>
<div style="position:absolute;right:70px;top:96px;font:300 26px Inter;color:{PRATA}">Laranja · garantia de 6 meses</div>
<div style="position:absolute;left:0;right:0;top:1020px">{preco("7.900,00",130,"center")}</div>
<div style="position:absolute;left:0;right:0;bottom:70px;text-align:center">{CTA}<div style="margin-top:16px">{ZAP}</div></div>{ILU2}''')

html = ('<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@100;200;300;400;500;600&display=swap" rel="stylesheet">'
        '<style>body{margin:0;background:#333}section.f{position:relative;overflow:hidden;margin:0 0 40px}img{display:block;mix-blend-mode:lighten}</style></head><body>' + ''.join(P) + '</body></html>')
open(os.path.join(D, 'pecas.html'), 'w').write(html); print(len(P), 'artes')
