import json, math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
T=float(sys.argv[1]) if len(sys.argv)>1 else 14.5
OUT=sys.argv[2] if len(sys.argv)>2 else 'video.mp4'
ONLY=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
BG=(10,10,10); Y=(245,197,24)
ANTON='/home/user/lindson/conteudo/reels/cinema-ia/motor/Anton.ttf'
SERIF='/mnt/skills/examples/canvas-design/canvas-fonts/InstrumentSerif-Italic.ttf'
MONO='/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf'
MAN='manrope.ttf'
d=json.load(open('geo/br.geojson'))
def proj(lon,lat): return ((lon+74.2)*24*0.97, (5.6-lat)*24)
states=[]
for f in d['features']:
    g=f['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    rings=[[proj(*p[:2]) for p in poly[0]] for poly in polys]
    big=max(rings,key=len); xs=[p[0] for p in big]; ys=[p[1] for p in big]
    A=0;cx=0;cy=0
    for i in range(len(big)-1):
        x0,y0=big[i];x1,y1=big[i+1];c=x0*y1-x1*y0;A+=c;cx+=(x0+x1)*c;cy+=(y0+y1)*c
    A/=2; states.append(dict(s=f['properties']['sigla'],rings=rings,c=(cx/(6*A),cy/(6*A))))
# São Luís real coord as start
SL=proj(-44.30,-2.53)
by={s['s']:s for s in states}
order=['MA']; left=set(by)-{'MA'}
while left:
    c=by[order[-1]]['c']; n=min(left,key=lambda k:(by[k]['c'][0]-c[0])**2+(by[k]['c'][1]-c[1])**2); order.append(n); left.remove(n)
pts=[SL]+[by[k]['c'] for k in order[1:]]
# timeline
T0,T1=1.2,7.9   # tour
HOP=(T1-T0)/(len(pts)-1)
TB=8.3          # phase B
import os
A2=float(os.environ.get('A2','0.75')); S1=float(os.environ.get('S1','2.15')); S2=float(os.environ.get('S2','2.65'))
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def eo(x): x=max(0,min(1,x)); return 1-(1-x)**3
OX,OY=95,330   # map offset
photo=Image.open('/home/user/centrallindsonalmeida/site/img/lindson-hero.webp').convert('RGBA').transpose(Image.FLIP_LEFT_RIGHT)
# subtle warm rim: none added (avoid glow); slight color grade
f_an=ImageFont.truetype(ANTON,168); f_se=ImageFont.truetype(SERIF,66); f_mo=ImageFont.truetype(MONO,30); f_mo2=ImageFont.truetype(MONO,64); f_ma=ImageFont.truetype(MAN,40); f_ma.set_variation_by_axes([800]) if hasattr(f_ma,'set_variation_by_axes') else None
def dot(r):
    s=r*8; im=Image.new('RGBA',(s,s)); dr=ImageDraw.Draw(im)
    for k in range(10,0,-1):
        rr=r*(1+k*0.28); a=int(18*(11-k)/10)
        dr.ellipse([s/2-rr,s/2-rr,s/2+rr,s/2+rr],fill=Y+(a,))
    dr.ellipse([s/2-r,s/2-r,s/2+r,s/2+r],fill=(255,236,150,255)); return im
DOT=dot(11)
def poss(t):
    k=(t-T0)/HOP
    if k<=0: return pts[0],0
    if k>=len(pts)-1: return pts[-1],len(pts)-1
    i=int(k); u=ease(k-i); a,b=pts[i],pts[i+1]
    return (a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u), i
def arrive(j): return T0+j*HOP
def words(img,dr,text,font,x,y,t0,t,col,gap=None,center=False):
    ws=text.split(' '); sp=font.getlength(' ')
    total=sum(font.getlength(w) for w in ws)+sp*(len(ws)-1)
    cx=(W-total)/2 if center else x
    for i,w in enumerate(ws):
        a=eo((t-(t0+i*0.09))/0.35)
        if a>0:
            lay=Image.new('RGBA',(int(font.getlength(w))+60,font.size*2),(0,0,0,0))
            ImageDraw.Draw(lay).text((30,font.size*0.3),w,font=font,fill=col+(int(255*a),))
            bl=(1-a)*10
            if bl>0.3: lay=lay.filter(ImageFilter.GaussianBlur(bl))
            img.alpha_composite(lay,(int(cx-30),int(y-font.size*0.3+(1-a)*24)))
        cx+=font.getlength(w)+sp
def frame(n):
    t=n/FPS
    img=Image.new('RGBA',(W,H),BG+(255,))
    # map layer
    m=Image.new('RGBA',(W,H),(0,0,0,0)); dm=ImageDraw.Draw(m)
    pos,idx=poss(t)
    lit={order[j]:min(1,(t-arrive(j))/0.35) for j in range(len(order)) if t>=arrive(j)}
    draw_in=ease((t-0.1)/1.0)
    for s in states:
        L=lit.get(s['s'],0)
        for r in s['rings']:
            rr=[(OX+x,OY+y) for x,y in r]
            if L>0:
                fc=(int(10+(245-10)*0.16*L),int(10+(197-10)*0.16*L),int(10+(24-10)*0.16*L),255)
                dm.polygon(rr,fill=fc)
            cl=tuple(int(70+(245-70)*L*0.85) if i==0 else int(70+((197,24)[i-1]-70)*L*0.85) for i in range(3))
            dm.line(rr,fill=cl+(int(255*draw_in),),width=2)
    # trail
    tr=[(OX+p[0],OY+p[1]) for p in pts[:idx+1]]+[(OX+pos[0],OY+pos[1])]
    if t>=T0 and len(tr)>1: dm.line(tr,fill=Y+(200,),width=3,joint='curve')
    for j in range(len(order)):
        if t>=arrive(j):
            p=pts[j]; ra=5; dm.ellipse([OX+p[0]-ra,OY+p[1]-ra,OX+p[0]+ra,OY+p[1]+ra],fill=Y+(255,))
            # pop ring
            u=(t-arrive(j))/0.5
            if u<1:
                R=8+40*eo(u); dm.ellipse([OX+p[0]-R,OY+p[1]-R,OX+p[0]+R,OY+p[1]+R],outline=Y+(int(220*(1-u)),),width=3)
    if t>=0.6 and t<TB+0.6:
        a=min(1,(t-0.6)/0.4)
        dd=DOT.copy(); dd.putalpha(dd.getchannel('A').point(lambda v:int(v*a)))
        m.alpha_composite(dd,(int(OX+pos[0]-DOT.width/2),int(OY+pos[1]-DOT.height/2)))
    # camera: slow push during tour, then pull back and dim in B
    b=ease((t-TB)/0.9)
    sc=1.0+0.05*ease(t/T1)-0.12*b
    dim=1-0.62*b
    mm=m.resize((int(W*sc),int(H*sc)),Image.BILINEAR)
    if dim<1: mm.putalpha(mm.getchannel('A').point(lambda v:int(v*dim)))
    shift_y=-int(180*b)+int(260*b)  # settle map toward lower half
    img.alpha_composite(mm,(int((W-W*sc)/2),int((H-H*sc)/2)+shift_y))
    # photo: phase A small bottom-left, enters from below; phase B grows (parallax vs map)
    ent=eo((t-0.3)/1.1)
    hA=820; hB=1240
    h=int(hA+(hB-hA)*ease((t-TB)/1.1)); h=int(h*(1+0.015*math.sin(t*0.8)))
    ph=photo.resize((int(photo.width*h/photo.height),h),Image.LANCZOS)
    a=ent
    if a<1: ph.putalpha(ph.getchannel('A').point(lambda v:int(v*a)))
    px=int(-60+ (1-ent)*-80 + 0.9*math.sin(t*0.6)*6 + ease((t-TB)/1.1)*-10)
    py=H-int(h*0.86)+int((1-ent)*160)
    # soft dark gradient under photo bottom to blend frame edge
    img.alpha_composite(ph,(px,py))
    g=Image.new('L',(1,300)); g.putdata([int(255*(i/299)**1.6) for i in range(300)])
    shade=Image.new('RGBA',(W,300),BG+(255,)); shade.putalpha(g.resize((W,300)))
    img.alpha_composite(shade,(0,H-300))
    dr=ImageDraw.Draw(img)
    # phase A labels
    if t<TB+0.3:
        aa=min(eo((t-0.4)/0.5),1-ease((t-TB)/0.3))
        dr.text((70,270),'SÃO LUÍS, MA  →  BRASIL',font=f_mo,fill=Y+(int(255*aa),))
        cnt=len(lit)
        if t>=T0-0.2:
            s=f'{cnt:02d}'; dr.text((1010,1470),s,font=f_mo2,fill=Y+(int(255*aa),),anchor='rs')
            dr.text((1010,1515),f'de 27 estados  ·  {order[max(0,cnt-1)]}',font=f_mo,fill=(220,220,220,int(255*aa)),anchor='rs')
    # light leak at transition
    lk=(t-(TB-0.15))/0.6
    if 0<lk<1:
        L=Image.new('RGBA',(W,H),(0,0,0,0)); x=int(-600+2200*lk)
        band=Image.new('L',(700,1)); band.putdata([int(150*math.sin(math.pi*i/699)*math.sin(math.pi*lk)) for i in range(700)])
        band=band.resize((700,H)); col=Image.new('RGBA',(700,H),(255,170,40,255)); col.putalpha(band)
        L.alpha_composite(col,(0,0)) if False else None
        img.alpha_composite(col.rotate(0),(x,0)) if -700<x<W else None
    # phase B text
    if t>=TB+0.3:
        words(img,dr,'NÓS VAMOS SER',f_an,0,300,TB+0.35,t,(245,245,240),center=True)
        words(img,dr,'OS MAIORES!',f_an,0,490,TB+A2,t,Y,center=True)
    if t>=TB+S1-0.05:
        words(img,dr,'Vamos revolucionar o marketing',f_se,0,720,TB+S1,t,(240,240,235),center=True)
        words(img,dr,'de vereadores no Brasil inteiro.',f_se,0,800,TB+S2,t,(240,240,235),center=True)
    # signature
    sa=eo((t-0.8)/0.6)
    dr=ImageDraw.Draw(img)
    dr.text((1010,1640),'lindson almeida',font=f_ma,fill=(245,245,240,int(255*sa)),anchor='rs')
    tw=f_ma.getlength('lindson almeida'); dr.ellipse([1014,1628,1026,1640],fill=Y+(int(255*sa),))
    return img.convert('RGB')
if ONLY:
    for n in ONLY: frame(n).save(f'f{n}.png')
else:
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE)
    for n in range(int(T*FPS)):
        p.stdin.write(frame(n).tobytes())
    p.stdin.close(); p.wait()
print(order)
