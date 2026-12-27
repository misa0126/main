"""投稿済みの2本(ブッダの聖人・宗教の食タブー)のサムネを、題材の名前+小さい字の形に作り直したときの背景(2026年12月26日の2回目)。
python scripts/thumb_toukou2_bg.py <出力フォルダ>   … pip install rembg onnxruntime が要る。約2分
ブッダ = 座った金の仏像の全身と、青く光る大聖堂の丸窓 / 食のタブー = 赤く光る豚の全身と、深い緑の雷雲。
1回目(顔のどアップ・明るい色)は「なんか違う 背景の感じの更新されてない？」と言われた"""
import os,sys

import numpy as np,torch
from PIL import Image,ImageFilter
from scipy import ndimage as nd
from diffusers import AutoPipelineForText2Image,AutoPipelineForImage2Image
from rembg import remove,new_session
os.makedirs(sys.argv[1],exist_ok=True);os.chdir(sys.argv[1])
W,H=1280,720;Y,X=np.mgrid[0:H,0:W].astype(float)
ai=AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo",torch_dtype=torch.float32,variant="fp16")
E=", grainy screen print poster, bold two color, high contrast, dramatic light, highly detailed, masterpiece"
for na,sd,p in(("d1_4",4,"one giant pig full body side view standing, made of glowing red light, wrinkled skin texture, dark teal storm cloud background"),
    ("e1_1",1,"golden buddha statue sitting in meditation, full body, hands folded in lap, front view, huge gothic cathedral rose window glowing blue behind, dark")):   # 6枚ずつ作って選んだ
    ai(p+E,num_inference_steps=3,guidance_scale=0.,width=768,height=432,generator=torch.Generator().manual_seed(sd)).images[0].save(na+".png")
ai("dark green thunder storm clouds, rays of divine light breaking through from above, empty sky, no people, grainy screen print poster, bold two color, high contrast, highly detailed, masterpiece",num_inference_steps=3,guidance_scale=0.,width=768,height=432,generator=torch.Generator().manual_seed(0)).images[0].save("sora.png")
ses=new_session("isnet-general-use")
def cut(n):
    a=np.asarray(remove(Image.open(n).convert("RGB"),session=ses))[...,3]
    m=nd.binary_fill_holes(a>90);l,k=nd.label(m);return l==1+np.argmax(nd.sum(m,l,range(1,k+1)))
def put(n,m,z,cx,cy,x,y):   # 元の絵の(cx,cy)が(x,y)に来るよう、z倍で置く
    A=(1/z,0,cx-x/z,0,1/z,cy-y/z);im=Image.open(n).convert("RGB").transform((W,H),Image.AFFINE,A,Image.BICUBIC)
    mm=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)).transform((W,H),Image.AFFINE,A,Image.BICUBIC)
    return np.asarray(im,float),np.clip((np.asarray(mm,float)/255-.35)/.4,0,1)[...,None]
gm=lambda f,xs,c:np.stack([np.interp(f,xs,[q[i] for q in c]) for i in range(3)],-1)
vg=(1.1-.75*np.clip(np.hypot((X-640)/800,(Y-360)/480)-.3,0,1))[...,None]
sv=lambda a,n:Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(n)
m=cut("d1_4.png");
p,a=put("d1_4.png",m,1.95,388,275,640,408); a=a*(1-((X>1146)&(Y>190)))[...,None]
s=np.asarray(Image.open("sora.png").convert("L").resize((W,H),Image.LANCZOS),float)/255
bg=gm(s,[0,.35,.7,1],[(0,10,10),(4,58,48),(40,130,95),(170,215,150)])*vg
jimen=np.clip((Y-(632+7*np.sin(X/43.)+4*np.sin(X/17.)))/10,0,1)[...,None]; bg=bg*(1-jimen)+np.array((3,12,10.))*jimen
f=p.mean(-1)/255;pig=gm(np.clip(f*1.55,0,1),[0,.25,.55,.8,1],[(18,0,8),(120,8,18),(214,40,30),(255,130,80),(255,214,165)])
sv(bg*(1-a)+pig*a,"buta2_0.png")
m=cut("e1_1.png"); c_=382; w=min(c_,767-c_); m[:,c_-w:c_+w]|=m[:,c_-w:c_+w][:,::-1]&(np.mgrid[0:432,0:768][0][:,c_-w:c_+w]>300)
p,a=put("e1_1.png",m,2.05,382,226,640,420)
s=p.mean(-1)/255;s=np.clip((s-.12)*1.25,0,1)
bg=gm(s,[0,.35,.7,1],[(2,2,16),(22,16,110),(40,70,220),(150,210,255)])*vg*1.0
g=np.clip(p.mean(-1)/255*1.25,0,1);bud=gm(g,[0,.25,.5,.75,1],[(20,6,2),(110,48,8),(222,142,26),(255,206,86),(255,246,205)])
glow=np.exp(-(np.hypot(X-640,Y-270)/300)**2)[...,None]*np.array((60,60,130.))
sv((bg+glow)*(1-a)+bud*a,"buddha2_0.png")
r=AutoPipelineForImage2Image.from_pipe(ai)
for n,q in(("buta2","one giant glowing red pig side view standing on black ground, dark green storm clouds, light rays"),("buddha2","golden buddha statue sitting, hands folded in lap, glowing blue stained glass rose window of a dark cathedral")):
    r(q+", grainy screen print, high contrast, highly detailed, masterpiece",image=Image.open(n+"_0.png"),num_inference_steps=5,strength=.4 if n=='buta2' else .5,guidance_scale=0.,width=W,height=H,generator=torch.Generator().manual_seed(1 if n=='buta2' else 0)).images[0].save(n+".png")
# 豚の耳が3つあるので、真ん中の耳を、下の空でうめる
a=np.asarray(Image.open("buta2.png").convert("RGB")).astype(float);Y,X=np.mgrid[0:720,0:1280]
sen=np.where(X<172,187-(X-119)*21/53,166)          # 頭のりんかく
m=(X>112)&(X<178)&(Y>96)&(Y<sen)&(a[...,0]>a[...,1]+12)
m=nd.binary_dilation(m,iterations=4)&(Y<sen)&(X<186)
m=nd.gaussian_filter(m.astype(float),1.1)[...,None]
s=np.roll(a,(-175,118),(0,1))*.9
a=a*(1-m)+s*m;im=Image.fromarray(a.clip(0,255).astype(np.uint8));im.save("buta2.png")
# 豚の形だけの影(scripts/thumb_kata4_mihon.py の「放射」で使う)
_,k=put("d1_4.png",cut("d1_4.png"),1.95,388,275,640,408);k=k[...,0]*255
k[(X>1146)&(Y>190)]=0;k[(X>112)&(X<186)&(Y<sen)]=0
Image.fromarray(k.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)).save("kage.png")
