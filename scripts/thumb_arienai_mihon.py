"""「いまの型は無視してあなたならどう作る？」への見本4枚(2026年12月26日。返事待ち。決まりではない)。
考え方: ありえない1枚の絵が、そのまま問いになる。明るい1色の背景に物は1つ、文字は絵を見て初めて意味が分かる短い一言。
python scripts/thumb_arienai_mihon.py <出力> <素材>   (リポジトリの一番上で PYTHONPATH=. を付ける)
素材: npm の @iconify-json/fluent-emoji の leopard elephant dog whale ring-buoy wheel を 900px の透明PNG(e_名前.png)にした物"""
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from material_collector import thumb_rui as tr
R='material_collector/';O,E=sys.argv[1],sys.argv[2];W,H=1280,720
F=R+'zukai_assets/NotoSansJP-Black.ttf'
def bg(c,floor=520,lx=.6,ly=.35):
    Y,X=np.mgrid[0:H,0:W].astype(float);c=np.array(c,float)
    d=np.hypot((X-W*lx)/900,(Y-H*ly)/620)[...,None]
    a=c*(1.13-.42*np.clip(d,0,1.3)**1.5)
    if floor: a*=(1-.10*np.clip((Y-floor)/60,0,1))[...,None]
    a+=np.random.default_rng(1).normal(0,2.2,(H,W,1));return Image.fromarray(np.clip(a,0,255).astype('uint8')).convert('RGBA')
def fit(im,h): return im.resize((round(im.width*h/im.height),round(h)),Image.LANCZOS)
def shadow(b,cx,y,w,h=26,k=130):
    l=Image.new('L',(W,H));ImageDraw.Draw(l).ellipse((cx-w/2,y-h/2,cx+w/2,y+h/2),fill=k);l=l.filter(ImageFilter.GaussianBlur(14));b.paste((10,10,25,255),(0,0),l)
def text(b,lines,x,y,size,col,anchor='l',gap=1.12,big=None):
    d=ImageDraw.Draw(b)
    for i,t in enumerate(lines):
        d.text((x,y+i*size*gap),t,font=ImageFont.truetype(F,size),fill=col,anchor=anchor+'t')
def faces(b,x,y,h,mr='驚き',mm='にやり',flip=False,only=None):
    a,c=tr.face('reimu',mr,h,flip),tr.face('marisa',mm,h,not flip if False else flip)
    b.alpha_composite(a,(x,y-a.height));b.alpha_composite(c,(x+a.width-20,y-c.height))
def e(n,w=None,h=None):
    m=Image.open(f'{E}/e_{n}.png').convert('RGBA');m=m.crop(m.getchannel('A').point(lambda v:255*(v>60)).getbbox())
    return fit(m,h) if h else fit(m,m.height*w/m.width)
at=lambda b,m,x,y:b.alpha_composite(m,(round(x),round(y)))
# 1 車輪
b=bg((30,150,225),600,.68,.5)
c=e('leopard',w=740);cw,ch=c.size;cutY=int(ch*.76)
a=np.array(c);a[cutY:,:int(cw*.9)]=0;c=Image.fromarray(a)     # 足を消す(しっぽは残す)
wh=e('wheel',w=250);x0,y0=498,165
for cx in(725,1025): shadow(b,cx,668,250)
at(b,c,x0,y0)
for cx in(725,1025): at(b,wh,cx-125,420)
text(b,['なぜ、','いない？'],40,34,122,(255,255,255,255))
faces(b,30,694,200);b.convert('RGB').save(O+'/m1.jpg',quality=93)
# 2 ゾウ
b=bg((255,196,20),600,.68,.5)
el=e('elephant',h=365);dg=e('dog',h=175);fy=640
shadow(b,925,fy,400);shadow(b,575,fy,190)
at(b,el,712,fy-365);at(b,dg.transpose(0),478,fy-172)
d=ImageDraw.Draw(b);k=(25,22,30,255);X=1212
[d.line((X,p,X,q),fill=k,width=12) for p,q in((fy-352,fy-235),(fy-145,fy-14))]
for y,q in((fy-365,1),(fy,-1)): d.polygon([(X,y),(X-24,y+q*38),(X+24,y+q*38)],fill=k)
d.text((X,fy-190),'1m',font=ImageFont.truetype(F,66),fill=k,anchor='mm')
text(b,['これで、大人。'],44,38,150,(25,22,30,255))
faces(b,30,694,200);b.convert('RGB').save(O+'/m2.jpg',quality=93)
# 3 クジラ
b=bg((250,92,84),0,.68,.5)
w=e('whale',h=530);r=e('ring-buoy',w=730).resize((730,270),Image.LANCZOS)
wx,wy=665,120;rx,ry=wx+w.width/2-365,wy+262
shadow(b,wx+w.width/2,662,400)
at(b,r,rx,ry);at(b,w,wx,wy);at(b,r.crop((0,135,730,270)),rx,ry+135)
text(b,['海で、','溺れる。'],44,40,140,(255,255,255,255))
faces(b,20,700,200,'焦り','驚き');b.convert('RGB').save(O+'/m3.jpg',quality=93)
b=bg((92,66,190),0,.7,.45)
d=ImageDraw.Draw(b)
# 鏡(枠+ガラス)
def rr(box,r,f):
    l=Image.new('L',(W*2,H*2));ImageDraw.Draw(l).rounded_rectangle([v*2 for v in box],r*2,fill=255);b.paste(f,(0,0),l.resize((W,H),Image.LANCZOS))
sh=Image.new('L',(W,H));ImageDraw.Draw(sh).rounded_rectangle((800,50,1240,690),60,fill=170);b.paste((15,5,50,255),(0,0),sh.filter(ImageFilter.GaussianBlur(22)))
rr((790,34,1230,674),60,(255,205,70,255));rr((812,56,1208,652),42,(196,140,30,255));rr((818,62,1202,646),38,(206,238,250,255))
g=Image.new('RGBA',(W,H));gd=ImageDraw.Draw(g)
for x,w in((1010,70),(1110,24)): gd.polygon([(x,62),(x+w,62),(x+w-330,646),(x-330,646)],fill=(255,255,255,120))
m=Image.new('L',(W,H));ImageDraw.Draw(m).rounded_rectangle((818,62,1202,646),38,fill=255)
g.putalpha(Image.composite(g.getchannel('A'),Image.new('L',(W,H)),m));b.alpha_composite(g)
r=Image.open(R+'thumb_assets/reimu_驚き.png').convert('RGBA')
up=fit(r,318).transpose(Image.FLIP_TOP_BOTTOM);b.alpha_composite(up,(1010-up.width//2,205))
a=tr.face('reimu','驚き',330);b.alpha_composite(a,(395,372))
text(b,['なぜ、','こうならない？'],46,48,104,(255,255,255,255))
b.convert('RGB').save(O+'/m4.jpg',quality=93)
