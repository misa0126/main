"""伸びたサムネ3本の置き方(心臓がん・4足6足・炎0種)を、別の題に当てはめた見本(2026年12月26日「他のチャンネルを真似た方がクリックされる」。返事待ち)。
PYTHONPATH=. python scripts/thumb_mane_mihon.py <出力> <素材>   素材: npm の @iconify-json/game-icons の elephant cartwheel を白い900pxの透明PNG(w_名前.png)に、wh0.png=Commons「Humpback Whale underwater shot.jpg」の切り抜き"""
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from material_collector import thumb_kata as k,thumb_rui as tr
O,E=sys.argv[1],sys.argv[2];W,H=1280,720;os.makedirs(O,exist_ok=True)
Y,X=np.mgrid[0:H,0:W].astype(float);rng=np.random.default_rng(3)
img=lambda a:Image.fromarray(np.clip(a+rng.normal(0,4,(H,W,1)),0,255).astype('uint8')).convert('RGBA')
def ic(n,h,flip=False):
    m=Image.open(f'{E}/w_{n}.png').convert('RGBA');m=m.crop(m.getchannel('A').getbbox());m=m.resize((round(m.width*h/m.height),h),Image.LANCZOS)
    return m.transpose(0) if flip else m
def tint(m,c): o=Image.new('RGBA',m.size,c+(0,));o.putalpha(m.getchannel('A'));return o
def T(ps,t,size,cx,cy,color=None,mw=1240,font=k.MINCHO,left=None):
    l=k.text(t,size,mw,red=t if color else '',color=color or '赤',font=font)
    k.put(ps,'文字_'+t,l,cx if left is None else left+l.width/2,cy,t)
def P(ps,n,m,cx,cy,g=None,s=.9,r=24):
    x,y=round(cx-m.width/2),round(cy-m.height/2)
    if g:k.glow(ps,m,x,y,g,r,s)
    ps.append((n,m,x,y,''))
noise=lambda s:np.asarray(Image.fromarray(rng.integers(0,255,(H//s,W//s),dtype='uint8')).resize((W,H),3).filter(ImageFilter.GaussianBlur(s/3)),float)/255
# A 心臓がんの形: 上に色のラベル3つ、なぜ→赤い特大→白、右に光る主役
d=np.hypot((X-900)/800,(Y-300)/480)[...,None]
a=np.array((14,70,120.))*np.clip(1.15-d,0.06,1)+6
a+=(np.clip(np.sin((X*.9+Y*.35)/70+noise(120)*5),0,1)*np.clip(1-Y/520,0,1)*26)[...,None]*np.array((.5,.9,1.))
A=k.bg_layers(img(a))
w=Image.open(f'{E}/wh0.png');w=w.crop(w.getchannel('A').point(lambda v:255*(v>60)).getbbox());w=w.resize((800,round(w.height*800/w.width)),Image.LANCZOS)
q=np.asarray(w.convert('RGB'),float);q=(q-105)*1.3+130;w=Image.merge('RGBA',(*Image.fromarray(np.clip(q,0,255).astype('uint8')).split(),w.getchannel('A')))
w=w.transpose(0);al=np.asarray(w.getchannel('A'),float)*np.clip((np.arange(w.width)-10)/130,0,1);w.putalpha(Image.fromarray(al.astype('uint8')))   # 顔を右に。切れた尾は闇にとかす
P(A,'クジラ',w,862,290,(60,190,255),.95,34)
for t,c,x in(('サメ:えら','水色',215),('マグロ:えら','緑',560),('クジラ:肺','黄',905)): T(A,t,62,x,50,c,font=k.SANS)
T(A,'なぜ',105,0,175,left=40);T(A,'クジラ',205,0,345,'赤',left=24,mw=600);T(A,'は',100,0,400,left=615)
T(A,'海で溺れるのか',180,640,590,mw=830);k.corners(A,'下',150)
# B 4足6足の形: 白い絵2つの中に数字、下に※なぜ+赤
sky=np.stack([np.interp(Y,[0,300,470,480,720],v) for v in((70,150,205,52,20),(52,104,140,36,14),(50,74,80,26,12))],-1)
sky*=(.62+.5*noise(60)*np.where(Y<470,1,.5)+.0)[...,None]*(1-.35*np.clip(np.hypot((X-640)/760,(Y-330)/460)-.4,0,1))[...,None]
B=k.bg_layers(img(sky))
P(B,'大きいゾウ',ic('elephant',420),370,250,(0,0,0),1,16);P(B,'小さいゾウ',ic('elephant',108),950,406,(0,0,0),1,14)
T(B,'4m',135,400,215,'赤');T(B,'1m',120,950,268,'黄')
T(B,'※なぜ',92,0,628,left=172);T(B,'縮んだのか？',185,775,602,'赤',mw=590);k.corners(B,'下',150)
# C 炎:0種の形: 上に色のラベル2つ、真ん中に赤い特大「車輪:0種」
r=np.hypot((X-640)/330,(Y-370)/330);a=np.array((30,70,150.))*(np.clip(1.25-r,0,1)**.7*(.6+.7*noise(50)))[...,None]+5
C=k.bg_layers(img(np.asarray(Image.fromarray(np.clip(a,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(9)),float)))
P(C,'車輪',tint(ic('cartwheel',560),(120,140,175)),640,360);C[-1][1].putalpha(C[-1][1].getchannel('A').point(lambda v:v*70//100))
P(C,'ゾウ',ic('elephant',200),1010,592,(0,0,0),1,12)
T(C,'足：あり',88,280,75,'水色',font=k.SANS);T(C,'翼：あり',88,990,75,'黄',font=k.SANS)
T(C,'車輪：0種',270,640,335,'赤',mw=1200)
f,g=tr.face('reimu','にやり',185),tr.face('marisa','驚き',185);C+=[('霊夢',f,8,H-f.height-4,''),('魔理沙',g,f.width-6,H-g.height-4,'')]
k.build([('A_クジラ',A),('B_縮んだゾウ',B),('C_車輪',C)],O,'mane')
