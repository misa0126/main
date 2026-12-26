"""投稿済みの2本(ブッダの聖人・宗教の食タブー)のサムネを、題材の名前+小さい字の形に作り直したときの背景。ユーザーの希望(2026年12月26日)。
PYTHONPATH=. python scripts/thumb_toukou2_bg.py <出力フォルダ>   … pip install rembg onnxruntime が要る。約1分半
ブッダ = 金の仏像の顔(目は2行の文字の間、輪は聖人の光輪)と、紫と青のステンドグラス / 食のタブー = 豚の顔(ピンク)と金の鎖(深い青緑)"""
import os, sys
import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
os.makedirs(sys.argv[1], exist_ok=True); os.chdir(sys.argv[1])
E = ", grainy screen print poster, bold two color, high contrast, dramatic light, highly detailed, masterpiece"
ai = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32, variant="fp16")
for na, sd, p in (("c1_1", 1, "giant golden buddha statue face close up, front view, symmetrical, closed eyes, plain dark emerald background"),
                  ("p_0", 0, "one giant pink pig face, front view, centered, symmetrical, big ears and big snout, plain dark teal background")):
    ai(p + E, num_inference_steps=3, guidance_scale=0., width=768, height=432, generator=torch.Generator().manual_seed(sd)).images[0].save(na + ".png")
from PIL import Image, ImageDraw, ImageFilter
from scipy.spatial import cKDTree
from material_collector.thumb_haikei import noise
from rembg import remove,new_session
W,H=1280,720; G=ImageFilter.GaussianBlur; Y,X=np.mgrid[0:H,0:W].astype(float)
sv=lambda a,n:Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(n)
# ブッダ: 金色に。130画素上げて、下は肩を続ける
ses=new_session("isnet-general-use")
c=remove(Image.open("c1_1.png").convert("RGB"),session=ses).resize((W,H),Image.LANCZOS); a=np.asarray(c).astype(float)
UP=130
low=np.asarray(c.crop((0,H-34,W,H)).resize((W,34+UP),Image.BICUBIC)).astype(float)
b=np.concatenate([a[UP:H-34],low],0)
sx=(X-662)  # 下へいくほど肩が広がる
f=b[...,:3].mean(-1)/255; m=b[...,3]/255
kata=H-UP-34; w_=300+330*np.sqrt(np.clip((Y-kata+6)/170,0,1)); sh=(Y>kata-6)&(np.abs(sx)<w_)
hida=np.clip(.10+.55*np.sin((np.abs(sx)*.62-(Y-kata)*1.0)/17)**8+.25*np.clip(1-(w_-np.abs(sx))/40,0,1),0,1)
m=np.where(Y>kata-6,np.maximum(np.where(np.abs(sx)<w_,1.,0),0),m); kubi=np.clip((np.abs(sx)-215)/14,0,1); f=np.where(Y>kata,f*(1-kubi)+hida*kubi,f)
from scipy import ndimage as nd; m=nd.gaussian_filter(m,.8)
xs=[0,.22,.5,.75,1]; gold=np.stack([np.interp(f*1.12,xs,v) for v in([18,95,222,255,255],[6,42,140,214,250],[14,14,24,96,215])],-1)
rr=np.random.default_rng(5); ang=np.arctan2(Y-250,X-640); r=np.hypot(X-640,(Y-250))
pts=[];R=[70,170,270,350,430,520,620,730,850]
for i,q in enumerate(R):
    n=int(8+q/22)
    for j in range(n):
        t=2*np.pi*(j+.5*(i%2))/n+rr.normal(0,.03); pts.append((640+(q+rr.normal(0,12))*np.cos(t),250+(q+rr.normal(0,12))*np.sin(t)))
pts=np.array(pts); d,k=cKDTree(pts).query(np.stack([X,Y],-1).reshape(-1,2),k=2)
e=((d[:,1]-d[:,0])/9).reshape(H,W).clip(0,1); k=k[:,0].reshape(H,W)
C=np.array([(88,20,190),(130,24,200),(40,24,170),(180,30,150),(24,60,200),(70,10,130)],float)[rr.integers(0,6,len(pts))]*rr.uniform(.6,1.25,(len(pts),1))
bg=C[k]*(.55+.8*noise(4,6,6,.6)[...,None])*(1.35-.0009*r[...,None])
bg=bg*e[...,None]+np.array((10,4,18.))*(1-e[...,None])
ring=np.exp(-((r-452)/11)**2)[...,None]; bg=bg*(1-ring)+np.array((255,196,70.))*ring; bg+=np.exp(-((r-452)/60)**2)[...,None]*np.array((90,50,10.))
sv(bg*(1-m[...,None])+gold*m[...,None],"buddha0.png")
# 豚: 金の鎖
q=remove(Image.open("p_0.png").convert("RGB"),session=ses).resize((W,H),Image.LANCZOS)
qa=np.asarray(q).copy(); mk=nd.binary_opening(np.asarray(nd.binary_fill_holes(nd.binary_closing(np.pad(qa[...,3]>70,40,mode='edge'),iterations=22)))[40:-40,40:-40],iterations=5); mk[:24,60:235]=0; lb,n=nd.label(mk); mk=lb==1+np.argmax(nd.sum(mk,lb,range(1,n+1)))
fr=np.asarray(Image.open("p_0.png").convert("RGB").resize((W,H),Image.LANCZOS)); q=Image.fromarray(np.dstack([fr,(nd.gaussian_filter(mk.astype(float),1.2)*255).astype(np.uint8)]))
g=np.array((4,70,74.))*(.5+1.0*noise(9,4,6,.6)[...,None])*(1.25-.0008*np.hypot(X-640,Y-300)[...,None])
im=Image.fromarray(np.clip(g,0,255).astype(np.uint8)).convert("RGBA")
def chain(p0,p1,s=1.):
    p0,p1=np.array(p0,float),np.array(p1,float); L=np.hypot(*(p1-p0)); an=-np.degrees(np.arctan2(*(p1-p0)[::-1])); st=62*s
    for lay in(1,0):
        for i in range(int(L/st)+1):
            if i%2!=lay: continue
            w,h=(int(104*s),int(58*s)) if lay==0 else (int(98*s),int(20*s)); K=3; l=Image.new("RGBA",(w*K+60,h*K+60)); D=ImageDraw.Draw(l); bx=(30,30,30+w*K,30+h*K)
            for t,(o,col) in enumerate([(0,(40,18,0)),(7,(150,84,8)),(14,(236,160,30)),(21,(255,226,130))]):
                wd=int((17*s*K if lay==0 else 9*s*K))-2*o*(1 if lay==0 else .6)
                if wd>0: D.rounded_rectangle((bx[0]+o,bx[1]+o,bx[2]-o,bx[3]-o),radius=(h*K)//2-o if h*K//2>o else 1,outline=col,width=int(max(2,wd*(1 if t<3 else .35))))
            l=l.resize((l.width//K,l.height//K),Image.LANCZOS).rotate(an,expand=True,resample=Image.BICUBIC); c_=p0+(p1-p0)/L*i*st
            im.alpha_composite(l,(int(max(0,c_[0]-l.width/2)),int(max(0,c_[1]-l.height/2)))) if 0<=c_[0]-l.width/2<W and 0<=c_[1]-l.height/2<H else im.paste(l,(int(c_[0]-l.width/2),int(c_[1]-l.height/2)),l)
for p in[((-20,150),(700,-90)),((-20,430),(1300,-20)),((-20,-60),(1300,430)),((560,-60),(1300,200)),((-20,330),(300,740)),((1300,330),(980,740)),((-20,660),(500,470)),((1300,660),(800,470))]: chain(*p,1.15)
im.alpha_composite(q); im.convert("RGB").save("buta.png")
# ブッダだけ、1280×720でもう一度描きこむ(豚は描き直すと片目がつぶれたので、そのまま)
AutoPipelineForImage2Image.from_pipe(ai)("giant golden buddha statue, robe folds on shoulders, golden halo, violet and blue stained glass background, grainy screen print, high contrast, highly detailed, masterpiece",
    image=Image.open("buddha0.png"), num_inference_steps=6, strength=.34, guidance_scale=0., width=1280, height=720, generator=torch.Generator().manual_seed(0)).images[0].save("buddha.png")
