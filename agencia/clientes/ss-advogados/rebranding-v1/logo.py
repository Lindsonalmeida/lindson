# Logos S&S v1 (conta Leandro, 30/12/2026). Texto convertido em contorno (fontTools).
# A = "Dois pilares, um nexo" (evolução da coluna: 2 pilares = 2 sócios, a verga = Nexus). B = monograma S&S.
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
D=os.path.dirname(os.path.abspath(__file__))
F={'s':TTFont(D+'/fontes/cg-600.ttf'),'i':TTFont(D+'/fontes/cg-i500.ttf'),'n':TTFont('/usr/share/fonts/opentype/inter/Inter-Medium.otf')}
def txt(t,f,size,x,y,track=0,anchor='l'):
  fo=F[f];gs=fo.getGlyphSet();cm=fo.getBestCmap();upm=fo['head'].unitsPerEm;sc=size/upm
  w=sum(gs[cm[ord(c)]].width*sc+track for c in t)-track
  if anchor=='c': x-=w/2
  pen=SVGPathPen(gs);cx=x
  for c in t:
    g=gs[cm[ord(c)]];g.draw(TransformPen(pen,(sc,0,0,-sc,cx,y)));cx+=g.width*sc+track
  return pen.getCommands(),w
def width(t,f,size,track=0): return txt(t,f,size,0,0,track)[1]
# Símbolo A em viewBox 100: verga (nexo) + 2 pilares com canelura + base
def symA(c):
  return (f'<g fill="{c}"><rect x="14" y="14" width="72" height="9"/>'
          f'<rect x="19" y="27" width="26" height="4"/><rect x="55" y="27" width="26" height="4"/>'
          f'<path fill-rule="evenodd" d="M22 33h20v49H22z M30.5 39h3v37h-3z"/>'
          f'<path fill-rule="evenodd" d="M58 33h20v49H58z M66.5 39h3v37h-3z"/>'
          f'<rect x="14" y="86" width="72" height="4"/></g>')
def symB(c):
  ws=width('S','s',50);wa=width('&','i',30)
  x0=50-(2*ws+wa+2)/2
  s1,_=txt('S','s',50,x0,67);a,_=txt('&','i',30,x0+ws+1,63);s2,_=txt('S','s',50,x0+ws+wa+2,67)
  return (f'<g fill="{c}"><circle cx="50" cy="50" r="46" fill="none" stroke="{c}" stroke-width="2.2"/>'
          f'<path d="{s1}"/><path d="{s2}"/><path d="{a}"/></g>')
SYM={'A':symA,'B':symB}
def svg_sym(o,c,w=None,bg=None):
  b=f'<rect width="100" height="100" fill="{bg}"/>' if bg else ''
  ws=f' width="{w}" height="{w}"' if w else ''
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"{ws}>{b}{SYM[o](c)}</svg>'
def svg_hor(o,c,w=None):
  s,ws=txt('S&S','s',78,128,64,2);n,_=txt('ADVOGADOS ASSOCIADOS','n',15.5,131,92,4.2)
  W=max(128+ws,131+width('ADVOGADOS ASSOCIADOS','n',15.5,4.2))+6
  wa=f' width="{w}"' if w else ''
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} 100"{wa}>{SYM[o](c)}<path fill="{c}" d="{s}"/><path fill="{c}" d="{n}"/></svg>'
def svg_ver(o,c,w=None):
  s,_=txt('S&S','s',96,160,262,3,'c');n,_=txt('ADVOGADOS ASSOCIADOS','n',15,160,298,4.4,'c')
  wa=f' width="{w}"' if w else ''
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 310"{wa}><g transform="translate(95,20) scale(1.3)">{SYM[o](c)}</g><path fill="{c}" d="{s}"/><path fill="{c}" d="{n}"/></svg>'
def svg_assin(c,w=None):  # assinatura conceito
  s,ws=txt('Nexus Juris','i',40,0,40,0.5);wa=f' width="{w}"' if w else ''
  return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ws+2:.0f} 52"{wa}><path fill="{c}" d="{s}"/></svg>'
M,N,MF,PD,LT='#0F2240','#091527','#F2EFE9','#8A93A3','#B59B6A'
if __name__=='__main__':
  L=D+'/logo/'
  for o in 'AB':
    for nm,c in [('cor',M),('branca',MF),('preta','#0A0A0A')]:
      open(f'{L}ss-opcao{o}-horizontal-{nm}.svg','w').write(svg_hor(o,c))
      open(f'{L}ss-opcao{o}-vertical-{nm}.svg','w').write(svg_ver(o,c))
      open(f'{L}ss-opcao{o}-simbolo-{nm}.svg','w').write(svg_sym(o,c))
    a=svg_sym(o,MF).replace('viewBox="0 0 100 100">',f'viewBox="-22 -22 144 144"><circle cx="50" cy="50" r="72" fill="{M}"/>')
    open(f'{L}ss-opcao{o}-avatar.svg','w').write(a)
  open(L+'nexus-juris-assinatura-cor.svg','w').write(svg_assin(LT))
  print('ok')
