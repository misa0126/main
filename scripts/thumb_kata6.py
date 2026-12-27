"""答えをたとえた絵を背景にした2枚(デルタの30本を調べて決めた作り方。docs/delta_haikei.md)。
PYTHONPATH=. python scripts/thumb_kata6.py <出力> <thumb_toukou2_bg.py の出力フォルダ>
聖人ブッダ = 顔は仏、服はキリスト教のステンドグラス(物語の中身はそのままで、服だけ着がえた) / 食のタブー = 中身が人の群れの豚(禁じられた肉の正体は仲間の結束)"""
import os,sys
import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
from material_collector import thumb_ichigyou as t,thumb_kata as kata
T=sys.argv[2]+'/';O=sys.argv[1];os.makedirs(O,exist_ok=True);W,H=1280,720;Y,X=np.mgrid[0:H,0:W].astype(float)
fin=lambda a:Image.fromarray(np.clip(t.zara(np.clip(a,0,255).astype(np.float32),14),0,255).astype(np.uint8)).convert('RGBA')
rng=np.random.default_rng(3)
mura=sum(nd.zoom(rng.random((9*k+3,16*k+3)),(H/(9*k+3),W/(16*k+3)),order=3)[:H,:W]/k**.7 for k in(1,3,9,30));mura=(mura-mura.min())/np.ptp(mura)
def aff(im,z,cx,cy,x,y): return np.asarray(im.transform((W,H),Image.AFFINE,(1/z,0,cx-x/z,0,1/z,cy-y/z),Image.BICUBIC),float)
# 聖人の影が仏
b=np.asarray(Image.open(T+'buddha2.png').convert('RGB'),float)
m=nd.binary_opening(b[...,0]>b[...,2]+14,iterations=2);l,k=nd.label(m);m=nd.binary_fill_holes(nd.binary_closing(l==1+np.argmax(nd.sum(m,l,range(1,k+1))),iterations=9))
kage=aff(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)),1.22,640,110,640,14)[...,None]/255
Z,CX,CY,PX,PY=1.18,640,205,640,206                    # 目が2行の字のすき間に来る
B=aff(Image.fromarray(b.astype(np.uint8)),Z,CX,CY,PX,PY);M=aff(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)),Z,CX,CY,PX,PY)[...,None]/255
L=B.mean(-1)/255
# 服 = ステンドグラス(形のちがうガラスを黒い鉛の線でつなぐ)
from scipy.spatial import cKDTree
pt=np.c_[rng.uniform(0,W,900),rng.uniform(200,H+20,900)]
for _ in range(2):                                      # 粒をそろえる
    q_=cKDTree(pt).query(np.c_[X[::4,::4].ravel(),Y[::4,::4].ravel()])[1]
    for a_ in(0,1): pt[:,a_]=np.bincount(q_,(X,Y)[a_][::4,::4].ravel(),900)/np.maximum(np.bincount(q_,minlength=900),1)
dd,ii=cKDTree(pt).query(np.c_[X.ravel(),Y.ravel()],k=2)
sen=np.clip((dd[:,1]-dd[:,0]-3.2)/2,0,1).reshape(H,W)[...,None]
iro=np.array([(20,70,200),(30,120,230),(12,40,140),(60,170,240),(190,24,40),(225,60,50)],float)
c_=iro[rng.choice(6,900,p=[.27,.24,.17,.14,.1,.08])][ii[:,0].reshape(H,W)]
glass=c_*(np.clip(L*1.5+.22,0,1.55)[...,None])*sen+np.array((4,4,10.))*(1-sen)
kubi=330-.62*np.clip(abs(X-640)-8,0,95)                           # ここより下が服
fuku=np.clip((Y-kubi)/3,0,1)[...,None]
kin=B*1.12
hotoke=kin*(1-fuku)+glass*fuku
# 後ろ = 暗い石の壁と、十字の入ったキリスト教の後光
R=np.hypot(X-640,Y-190);wa=np.clip(1-abs(R-222)/7,0,1)+np.clip(1-abs(R-196)/3,0,1)
ju=(R<196)&((abs(X-640)<26+.10*abs(Y-190))|(abs(Y-190)<26+.10*abs(X-640)))
a=np.array((104,14,24.))*(.25+1.0*mura[...,None])
a=a+np.exp(-((R/330)**2))[...,None]*np.array((70,44,14.))
a=a*(1-.55*ju[...,None])+np.array((196,132,34.))*.55*ju[...,None]*(.75+.4*mura[...,None])
w_=np.clip(wa,0,1)[...,None];a=a*(1-w_)+np.array((226,160,50.))*w_
fu=nd.gaussian_filter(M[...,0],14)[...,None]*(1-M);a=a*(1-.75*fu)
a=a*(1-M)+hotoke*M
# 中身が人の群れの豚
m=np.asarray(Image.open(T+'kage.png').convert('L'),float)/255
m=m*np.clip((1147-9*((Y-300)/110)**2-X)/2+(Y<195)*999+(Y>470)*999,0,1)   # おしりを丸く
m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).transform((W,H),Image.AFFINE,(1,0,-45,0,1/1.08,-22/1.08),Image.BICUBIC),float)[...,None]/255   # 頭とおなかを、大きい字と霊夢の間に出す
# 人の群れ = 頭と肩の影を、奥から手前へ何列も重ねる(顔は描かない)
from PIL import ImageDraw
S_=2;g=Image.new('RGB',(W*S_,H*S_),(16,2,4));d=ImageDraw.Draw(g)
for r in range(13):
    y=50+r*56
    for n in range(-1,20):
        x=n*70+(r%2)*35+rng.uniform(-6,6);h=y+rng.uniform(-7,7);q_=rng.uniform(.92,1.08);v=rng.choice([.5,.72,1.,1.]);iro_=tuple(int(c*v) for c in(228,34,30))
        for e,cc in((5,(16,2,4)),(0,iro_)):
            E_=lambda x0,y0,x1,y1,**k:d.ellipse([int(p*S_) for p in(x0-e,y0-e,x1+e,y1+e)],fill=cc)
            d.rounded_rectangle([int(p*S_) for p in(x-31*q_-e,h+20*q_-e,x+31*q_+e,h+110)],int(22*S_),fill=cc)
            d.rectangle([int(p*S_) for p in(x-7*q_-e,h+8,x+7*q_+e,h+30)],fill=cc)
            E_(x-15*q_,h-22*q_,x+15*q_,h+16*q_)
naka=np.asarray(g.resize((W,H),Image.LANCZOS),float)*(.7+.6*mura[...,None])
fuchi=nd.gaussian_filter(m[...,0],16)[...,None]*(1-m)
soto=np.array((52,54,60.))*(.35+.9*mura[...,None])+np.array((255,190,170.))*fuchi*.9
q=soto*(1-m)+naka*m
kata.build([('聖人ブッダ',t.ichigyou(fin(a),'聖人ブッダ',ue='キリスト教にいた仏')),('食のタブー',t.ichigyou(fin(q),'食のタブー',ue='神が禁じた肉'))],O,'toukou')
