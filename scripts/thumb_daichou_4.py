"""台本ができている5本(台帳No.1〜4・191)のサムネ。文字は台帳のサムネ案のまま、背景は今の型(本物の昔の絵を組み合わせて、答えをたとえる)。
PYTHONPATH=. python scripts/thumb_daichou_4.py <出力> <素材>
素材: leo2=ダ・ヴィンチの胎児の素描 boilly=ボワイーの35人の顔 islandia=オルテリウスのアイスランド地図(1590年) comb=昔の蜂の巣の版画
      bee=ステルーティのハチの版画(1625年) egil=写本のエギル(「スカラグリームの息子」が名前の人) taiji・aka=胎児と赤い帽子の人(どれも rembg の切り抜き)
      fuda=18世紀ごろのフランスの絵札4枚(右上が王、右下が女王)
オス = 同じ女王の札が並ぶ中に、赤い王の札が1枚(メスだけのコピーの中へ、もう1人分の手札を持ってくる)
胎児の謎 = 青い母の体の中で、1人だけ色のちがう子 / 友達のパラドックス = 大勢の顔から1人に糸が集まる
ミツバチ = 巣を背に、針を向けて横たわるハチ / 苗字のない国 = アイスランドの古地図の前に立つ、苗字のない男"""
import os,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
from material_collector import thumb_ichigyou as t,thumb_kata as kata
O,F=sys.argv[1],sys.argv[2]+'/';os.makedirs(O,exist_ok=True);W,H=1280,720;Y,X=np.mgrid[0:H,0:W].astype(float)
fin=lambda a,z=12:Image.fromarray(np.clip(t.zara(np.clip(a,0,255).astype(np.float32),z),0,255).astype(np.uint8)).convert('RGBA')
op=lambda n:Image.open(F+n+'.png')
def put(im,z,cx,cy,x=640,y=360,kaku=0,fill=0):
    """元の画像の(cx,cy)が画面の(x,y)に来るように z 倍・kaku 度(左回り)で置く"""
    if z<1: im=im.filter(ImageFilter.GaussianBlur(.35/z))
    c,s=np.cos(np.radians(kaku))/z,np.sin(np.radians(kaku))/z
    return np.asarray(im.transform((W,H),Image.AFFINE,(c,-s,cx-c*x+s*y,s,c,cy-s*x-c*y),Image.BICUBIC,fillcolor=fill),float)
def iro(g,*c):
    q=np.linspace(0,1,len(c));return np.stack([np.interp(g,q,[k[i] for k in c]) for i in range(3)],-1)
nobasu=lambda g,lo,hi,p=1.:np.clip((g/255-lo)/(hi-lo),0,1)**p
kurasa=lambda k=.75,r=1.:(1-k*np.clip(np.hypot((X-640)/(760*r),(Y-360)/(470*r))-.45,0,1))[...,None]
def kiri(n,lo=.25,hi=.75,**k):
    """切り抜きの色と、もやを落とした形"""
    im=op(n).convert('RGBA');return put(im.convert('RGB'),**k),np.clip((put(im.getchannel('A'),**k)/255-lo)/(hi-lo),0,1)
def nose(a,c,m,kage=.8,hikari=None,r=16):
    """うしろを暗くして(ふちを光らせて)主役をのせる"""
    a=a*(1-kage*nd.gaussian_filter(m,r)[...,None])
    if hikari: a=a+(nd.gaussian_filter(m,12)*(1-m))[...,None]*np.array(hikari,float)
    m=m[...,None];return a*(1-m)+c*m
sharp=lambda g,k=1.2:g+k*(g-nd.gaussian_filter(g,3))
# 胎児の謎: 素描の子宮と胎児を同じ倍率で重ねる(taiji は leo2 の(200,390)から4倍で切り抜いたもの)
def taiji(z,x,y):
    K=dict(cx=372,cy=560,x=x,y=y)
    g=put(op('leo2').convert('L'),z,**K,fill=150)
    a=iro(nobasu(sharp(g,.6),.12,.82,1.1),(2,6,26),(10,44,120),(44,120,205),(130,205,245))*kurasa(.8)*.85
    c,m=kiri('taiji',.5,.95,z=z/4,cx=(372-200)*4,cy=(560-390)*4,x=x,y=y)
    l,k=nd.label(m>.5);m=m*nd.gaussian_filter((nd.binary_fill_holes(nd.binary_closing(l==1+np.argmax(nd.sum(m,l,range(1,k+1))),iterations=8))).astype(float),1)
    s=nd.binary_fill_holes(nd.binary_closing(m>.4,iterations=8));m=nd.gaussian_filter(s.astype(float),1.2)
    return nose(a,iro(nobasu(sharp(c.mean(-1),.6),.08,.8),(40,2,4),(196,34,14),(255,128,44),(255,226,160)),m,.55,(255,110,40))
# 友達のパラドックス: 大勢の顔 → 赤い1人へ糸
def tomodachi():
    z,cx,cy,x,y=1.42,560,262,640,150
    g=put(op('boilly').convert('L'),z,cx,cy,x,y)
    a=iro(nobasu(sharp(g,.5),.06,.8,.9),(4,12,16),(16,62,70),(70,140,142),(196,226,210))*kurasa(.75)*.8
    s=Image.new('L',(W*2,H*2));d=ImageDraw.Draw(s)
    for px,py in KAO:
        q=((px-cx)*z+x,(py-cy)*z+y);d.line([(x*2,(y+10)*2),(q[0]*2,q[1]*2)],fill=255,width=6);d.ellipse([q[0]*2-14,q[1]*2-14,q[0]*2+14,q[1]*2+14],fill=255)
    s=np.asarray(s.resize((W,H),Image.LANCZOS),float)/255
    a=a*(1-.6*nd.gaussian_filter(s,3)[...,None])+nd.gaussian_filter(s,7)[...,None]*np.array((255,40,20.))*1.3
    a=a*(1-s[...,None])+np.array((255,74,44.))*s[...,None]
    c,m=kiri('aka',.2,.6,z=z/4,cx=(cx-430)*4,cy=(cy-140)*4,x=x,y=y)
    m=m*np.clip((cy+112-((Y-y)/z+cy))/14,0,1)
    return nose(a,iro(nobasu(sharp(c.mean(-1),.5),.08,.82),(36,0,4),(190,14,18),(250,74,44),(255,224,180)),m,.6,(255,70,40))
KAO=[(145,190),(268,170),(410,180),(700,110),(720,250),(890,262),(985,170),(1050,345),(185,350),(1150,300),(560,385),(640,470),(480,520),(300,460),(170,560),(830,480),(970,480),(1130,470),(1000,650),(420,680),(560,700),(720,730),(880,760),(290,700)]
# ミツバチ: 巣を背に、横向きのハチ
def hachi():
    g=put(op('comb').convert('L').crop((25,20,420,470)).resize((1185,1350),3),1.12,592,640,640,360)
    a=iro(nobasu(sharp(g,.5),.1,.85,1.2),(10,2,6),(92,8,16),(190,28,22),(240,90,50))*kurasa(.8)*.72
    c,m=kiri('bee',.12,.5,z=.53,cx=720,cy=880,x=612,y=338,kaku=90)
    m=np.maximum(m,nd.gaussian_filter(nd.binary_fill_holes(nd.binary_closing(m>.5,iterations=3)).astype(float),1))
    return nose(a,iro(nobasu(sharp(c.mean(-1),.8),.1,.72,.8),(18,8,2),(150,84,4),(255,190,30),(255,244,190)),m,.85,(255,170,40))
# 苗字のない国: 古地図の海と島の前に、写本の男
def myouji(z,y):
    im=op('islandia').convert('RGB').crop((270,250,2720,1930))
    b=put(im,.53,1225,840,640,360);g=b.mean(-1)
    shima=nd.gaussian_filter(np.clip((b[...,0]-b[...,2]-22)/40,0,1),1.5)[...,None]
    L=nobasu(sharp(g,.6),.12,.86,1.1)
    a=(iro(L,(0,8,10),(4,54,56),(20,112,106),(110,190,170))*(1-shima)+iro(L,(4,14,8),(40,90,50),(120,160,80),(214,220,150))*shima)*kurasa(.7)*.88
    c,m=kiri('egil',.35,.8,z=z,cx=560,cy=150,x=640,y=y)
    G=c.mean(-1,keepdims=True);c=np.clip((G+(c-G)*1.35-14)*1.08,0,255)
    return nose(a,c,m,.85,(255,190,90),20)
# オス: 紫の女王の札がずらりと並ぶ中に、赤と金の王の札が1枚
def osu():
    im=op('fuda').convert('RGB');o,q=im.crop((368,36,702,570)),im.crop((368,698,699,1225))
    w,h=232,369;f=Image.new('L',(W+400,H+400),0);s=q.convert('L').resize((w,h),Image.LANCZOS)
    for i in range(-1,8):
        for j in range(3): f.paste(s,(i*(w+12)-40+(j%2)*122+200,j*(h+12)-24+200))
    g=np.asarray(f.rotate(-5,Image.BICUBIC,center=(W/2+200,H/2+200)).crop((200,200,W+200,H+200)),float)
    a=iro(nobasu(sharp(g,.5),.03,.92,1.1),(8,2,20),(52,20,104),(112,66,184),(186,150,232))*kurasa(.75)*.8
    K=dict(z=1.47,cx=167,cy=0,x=640,y=186,kaku=3)
    c=put(o,**K);m=nd.gaussian_filter((put(Image.new('L',o.size,255),**K)>128).astype(float),.8)
    G=c.mean(-1,keepdims=True);c=np.clip((G+(c-G)*1.25)*np.array((1.,.86,.62))*1.02,0,255)
    return nose(a,c,m,.9,(255,120,50),22)
if __name__=='__main__':
    P=[('No1_オス',t.ichigyou(fin(osu()),'オス',ue='子を産まない性別',y=560)),
       ('No2_胎児の謎',t.ichigyou(fin(taiji(2.35,640,376)),'胎児の謎',shita='母の中にいる他人')),
       ('No3_友達のパラドックス',t.ichigyou(fin(tomodachi()),'友達のパラドックス')),
       ('No4_ミツバチ',t.ichigyou(fin(hachi()),('命と引きかえの一刺し','ミツバチ'))),
       ('No191_苗字のない国',t.ichigyou(fin(myouji(.62,110)),'苗字のない国',shita='親子で名前が違う'))]
    kata.build(P,O,'daichou')
    for n,ps in P: ps[0][1].convert('RGB').save(f'{O}/背景_{n}.png')
