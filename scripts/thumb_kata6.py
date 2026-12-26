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
m=m*np.clip((1147-9*((Y-300)/110)**2-X)/2+(Y<195)*999+(Y>470)*999,0,1);m=m[...,None]   # おしりを丸く
if not os.path.exists(O+'/mure.png'):
    import torch
    from diffusers import AutoPipelineForText2Image
    AutoPipelineForText2Image.from_pretrained('stabilityai/sd-turbo',torch_dtype=torch.float32,variant='fp16')('black silhouette marching crowd holding poles and torches, bottom of image, plain empty orange background above, stencil',num_inference_steps=3,guidance_scale=0.,width=768,height=432,generator=torch.Generator().manual_seed(3)).images[0].save(O+'/mure.png')
c=Image.open(O+'/mure.png').convert('L').resize((W,H),Image.LANCZOS);c=np.clip((np.asarray(c,float)/255-.3)*3,0,1)[...,None]
naka=np.array((226,34,30.))*c+np.array((16,2,4.))*(1-c)
fuchi=nd.gaussian_filter(m[...,0],16)[...,None]*(1-m)
soto=np.array((52,54,60.))*(.35+.9*mura[...,None])+np.array((255,190,170.))*fuchi*.9
q=soto*(1-m)+naka*m
kata.build([('聖人ブッダ',t.ichigyou(fin(a),'聖人ブッダ',ue='キリスト教にいた仏')),('食のタブー',t.ichigyou(fin(q),'食のタブー',ue='神が禁じた肉'))],O,'toukou')
