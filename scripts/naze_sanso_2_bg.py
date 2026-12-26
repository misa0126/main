"""酸素の回のサムネ(作り直し)の絵を描く。dreamshaper-xl-v2-turbo(約7GB。メモリ8GBくらい)を bfloat16 で使う。4コアのCPUで1枚5分くらい。
sd-turbo よりずっと絵がうまく、人・どくろ・部屋の形がくずれない。そのままだと色がくすむので、明暗を広げてから描き直し(img2img)、naze_sanso_2_thumb.py でも色を整える。
mkdir -p 作業/xl 作業/w; python scripts/naze_sanso_2_bg.py <作業>"""
import sys

import numpy as np
import torch
from diffusers import AutoPipelineForImage2Image, AutoPipelineForText2Image
from PIL import Image, ImageEnhance, ImageFilter

S = sys.argv[1]
t = AutoPipelineForText2Image.from_pretrained("Lykon/dreamshaper-xl-v2-turbo", torch_dtype=torch.bfloat16, variant="fp16")
i2 = AutoPipelineForImage2Image.from_pipe(t)
Q1 = ", masterpiece oil painting, dramatic lighting, cinematic, epic, intricate detail, rich muted colors"
Q = ", masterpiece oil painting, dramatic lighting, high contrast, vivid colors, deep black shadows, sharp, intricate detail"
G = lambda n: torch.Generator().manual_seed(n)


def kaku(name, p):
    t(p, num_inference_steps=5, guidance_scale=1.0, width=1152, height=648, generator=G(1)).images[0].save(f"{S}/xl/{name}.png")


def naosu(k, p):
    i2(p + Q, image=Image.open(f"{S}/w/{k}_in.png"), num_inference_steps=5, strength=.45, guidance_scale=1.0, width=1280, height=720, generator=G(1)).images[0].save(f"{S}/xl/{k}_out.png")


kaku("mask1", "a lone person wearing an old gas mask standing in a beautiful green meadow with flowers, brilliant blue sky and giant white clouds, wind" + Q1)
kaku("jikken1", "18th century scientist laboratory at night, a large glass bell jar glowing with bright gas on a wooden table, a candle flame burning fiercely inside, dark room, chiaroscuro, in the style of Joseph Wright of Derby" + Q1)
kaku("sora1", "giant skull made of storm clouds filling the upper sky, looming over a dark ancient ocean, turquoise and golden light, tiny black rocks in the sea" + Q)

# 切り取り(顔・火が文字の上に来るように)と、明暗を広げる
def lev(im,gam=1.0,sat=1.4,lo=1,hi=99.3):
    a=np.asarray(im,np.float32);l,h=np.percentile(a,(lo,hi));a=np.clip((a-l)/(h-l),0,1)**gam
    a=a*a*(3-2*a)*.5+a*.5
    return ImageEnhance.Color(Image.fromarray((a*255).astype(np.uint8))).enhance(sat)
m=Image.open(S+"/xl/mask1.png");k=1152/900
m=m.crop([int(v*k) for v in (85,170,682,506)]).resize((1280,720),Image.LANCZOS)
lev(m,1.0,1.7).save(S+"/w/mask_in.png")
j=Image.open(S+"/xl/jikken1.png").resize((1280,720),Image.LANCZOS);j=lev(j,1.15,1.6)
c=Image.new("RGB",(1280,720));up=225;c.paste(j,(0,-up))
t=j.crop((0,650,1280,720)).resize((1280,up),Image.LANCZOS).filter(ImageFilter.GaussianBlur(6))
c.paste(t,(0,720-up))
a=np.asarray(c,np.float32);y,x=np.mgrid[0:720,0:1280]
fx,fy=(442/900*1280),(270/510*720-up)
r=np.hypot(x-fx,y-fy);g=np.exp(-r/150)*.7+np.exp(-r/50)*.6
a=a*(1-.55*np.clip((y-500)/220,0,1))[...,None]+g[...,None]*np.array((255,150,50))
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(S+"/w/jikken_in.png")

naosu("mask", "a person wearing a gas mask standing in a green meadow with flowers, brilliant blue sky, giant white clouds")
naosu("jikken", "glass bell jar with a fiercely burning flame inside on a wooden table, 18th century laboratory at night, dark room")
