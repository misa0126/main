"""サムネの形の見本4枚(ユーザーが2026年12月26日に「この形で決まり」)。題材の名前を大きく1行、必要な回だけ上に小さい行。
背景は、大きな主役1つ+話につながる後ろの模様を、反対の色でぶつける。
  オス = クジャクのオス(青緑)と赤 / ゾウとがん = ゾウ(水色)と、一面のがん細胞(赤)
  暗い夜空の謎 = 数えきれない星と、見上げる小さな人 / 魔女狩り = 炎と緑の煙の中の魔女の影
PYTHONPATH=. python scripts/thumb_delta_mihon.py <出力フォルダ> <thumb_delta_mihon_bg.py の出力フォルダ>"""
import sys

import numpy as np
from PIL import Image, ImageFilter
from scipy.spatial import cKDTree

from material_collector import thumb_ichigyou as t, thumb_kata as kata
from material_collector.thumb_haikei import noise

W,H=t.W,t.H
G=ImageFilter.GaussianBlur
op=lambda n:np.asarray(Image.open(f"{sys.argv[2]}/{n}.png").convert("RGB"),np.float32)
fin=lambda a,z=13:Image.fromarray(np.clip(t.zara(a,z),0,255).astype(np.uint8)).convert("RGBA")
blur=lambda m,q:np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).filter(G(q)),np.float32)[...,None]/255
Y,X=np.mgrid[0:H,0:W]
vg=(1-.6*np.clip(np.hypot((X-640)/800,(Y-360)/500)-.35,0,1))[...,None]
# 魔女: AIの絵のまま
m1=fin(op('majo')*1.02)
# ゾウ: 後ろを、がん細胞の模様に
e=op('zou'); mk_=(e[...,0]-e[...,2]>4).astype(float); mk_[330:400,1090:1230]*=e[330:400,1090:1230].min(-1)<165; mk_=blur(mk_,1.2)  # 牙は白いので、後ろとまちがえないようにする
rr=np.random.default_rng(8);pts=np.stack([rr.uniform(-60,1340,150),rr.uniform(-60,780,150)],1)
dd,_=cKDTree(pts).query(np.stack([X+22*np.sin(Y/37.),Y+22*np.cos(X/41.)],-1).reshape(-1,2),k=2)
d1=dd[:,0].reshape(H,W);d2=dd[:,1].reshape(H,W);ed=np.clip((d2-d1)/26,0,1)[...,None];nu=np.clip((19-d1)/7,0,1)[...,None]
cell=np.array((40,2,10.))*(1-ed)+np.array((205,24,34.))*ed*(.55+.7*noise(5,6,6,.6)[...,None]);cell=cell*(1-nu)+np.array((255,150,70.))*nu
g=e.mean(-1,keepdims=True)/255
el=np.clip(np.array((6,18,34.))+np.array((150,245,255.))*np.clip(g*1.75-.12,0,1.1),0,255)
m2=fin(cell*vg*mk_+el*(1-mk_))
# オス: クジャク。首が2本あるので、左半分を折り返して1羽にする
o=op('osu');c=672;o2=o.copy();n_=W-c;o2[:,c:]=o[:,c-1:c-1-n_:-1] if c>=n_ else o[:,c:]
o2=np.roll(o2,640-c,1);bgm=blur(((o2[...,0]>o2[...,2]+18)&(o2[...,0]>95)).astype(float),1.5)
red=np.array((150,8,22.))*(.45+1.0*noise(21,4,6,.6)[...,None])*vg
m3=fin(o2*1.12*(1-bgm)+red*bgm)
# 夜空: 小さな人と、数えきれない星
y0=op('yoru');sil=(y0.max(-1)<42).astype(np.uint8)*255
si=np.asarray(Image.fromarray(sil).crop((560,320,740,650)).resize((66,120),Image.LANCZOS),np.float32)/255
r2=np.random.default_rng(2);nn=noise(33,3,7,.6);band=np.exp(-(((Y-250)+(X-640)*.42)/170.)**2)
sk=np.array((3,7,30.))+band[...,None]*(nn[...,None]**1.5)*np.array((190,80,40.))+nn[...,None]**2*np.array((10,60,150.))
for q,b,k in((.986,.8,2.),(.996,1.4,9),(.9993,2.6,38)):
    f=r2.random((H,W));f=(f>1-(1-q)*(.5+1.6*band))*255
    sk=sk+np.asarray(Image.fromarray(f.astype(np.uint8)).filter(G(b)),np.float32)[...,None]*k*np.array((1,.96,.82))
sk=np.clip(sk,0,255)
hill=(Y>680-58*np.exp(-((X-640)/260.)**2)+6*np.sin(X/57.)).astype(np.float32)
hill[513:633,607:673]=np.maximum(hill[513:633,607:673],si)
glow=np.exp(-(((X-640)/330.)**2+((Y-560)/130.)**2))[...,None]*np.array((40,110,190.))
m4=fin((sk+glow)*(1-hill[...,None])+np.array((2,3,8.))*hill[...,None])

if __name__ == "__main__":
    kata.build([("オス", t.ichigyou(m3, "オス", ue="子を産まない性別")),
             ("ゾウとがん", t.ichigyou(m2, "ゾウとがん", ue="巨体のパラドックス", meishi=("がん",))),
             ("暗い夜空の謎", t.ichigyou(m4, "暗い夜空の謎")),
             ("魔女狩り", t.ichigyou(m1, "魔女狩り", ue="科学の時代の狂気", meishi=("り",)))], sys.argv[1], "delta")
