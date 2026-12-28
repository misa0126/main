"""台帳No.5〜10のサムネ。文字は台帳のサムネ案のまま、背景は決まった型(本物の昔の絵を組み合わせて、答えをたとえる)。
PYTHONPATH=. python scripts/thumb_daichou_5_10.py <出力> <素材> [番号 …]
素材: uitoru_e=ダ・ヴィンチのウィトルウィウス的人体図 me=ルドゥーの目の版画(劇場がうつる目) semi17=17年ゼミの標本 tabibito(_e)=フリードリヒ「雲海の上の旅人」 yozora=セラリウスの星図(1660年)
      rouba=デンナーの老婆の肖像 shachi=昔の図鑑のシャチ zou=ブロットマンのインドゾウ(1824年) saibou=フックの細胞の図(1665年)。_e が付かない物は rembg の切り抜き
5 = 体の中が空っぽの宇宙になっている人(骨・筋肉の図は前に不採用) / 6 = 白目に黒い穴があいた目 / 7 = 大発生したセミの群れ / 8 = 星だらけの空の前に立つ人
9 = おばあさんと、同じように産み終えても生きるシャチ / 10 = 体が細胞でできたゾウ"""
import sys
import numpy as np
from scripts.thumb_daichou_4 import put,iro,nobasu,kurasa,kiri,nose,sharp,fin,op,O,X,Y,t,kata,nd,Image,ImageDraw
from scripts.thumb_toukou2_5 import koku
R=np.random.default_rng(5)
def hiroge(im,p,box=None):
    """絵のふちが見えないよう、外がわを折り返して広げる"""
    a=np.asarray(im.crop(box) if box else im);return Image.fromarray(np.pad(a,((p,p),(p,p))+((0,0),)*(a.ndim-2),'reflect'))
def hoshi(n=900,b=(3,6,26),c=(20,34,96)):
    """すきまの多い宇宙"""
    k=nd.gaussian_filter(R.normal(size=X.shape),70);k=(k-k.min())/np.ptp(k);a=iro(k**2,b,b,c);s=np.zeros(X.shape)
    s[R.integers(0,720,n),R.integers(0,1280,n)]=R.random(n)**3;return np.clip(a+(s*255+nd.gaussian_filter(s,1.3)*2600+nd.gaussian_filter(s,5)*5000)[...,None]*np.array((.8,.9,1.)),0,255)
# 体の形(方眼の絵の座標。元の絵 = /2+(90,260))
KATA=[(148,40),(205,50),(262,108),(370,140),(470,188),(570,215),(690,215),(650,160),(665,95),(705,45),(780,35),(850,50),(890,95),(900,160),(865,215),(985,210),(1080,180),(1200,120),(1290,95),(1330,55),(1410,38),(1400,95),(1340,135),(1230,175),(1010,268),(1110,272),(1310,265),(1370,245),(1455,265),(1440,305),(1330,318),(1200,335),(940,338),(905,390),(880,500),(885,580),(905,690),(950,760),(975,850),(1000,960),(1070,1070),(1110,1190),(1225,1225),(1180,1270),(1110,1300),(1085,1270),(1060,1190),(970,1090),(930,980),(880,890),(850,1000),(840,1130),(845,1290),(980,1350),(980,1370),(700,1380),(690,1290),(645,1160),(645,1080),(665,990),(650,860),(600,930),(540,1000),(500,1090),(440,1190),(420,1285),(340,1245),(390,1200),(410,1100),(450,1000),(560,870),(580,780),(645,655),(665,580),(680,500),(650,400),(605,338),(440,330),(240,322),(125,310),(105,270),(130,240),(240,268),(400,268),(560,275),(380,215),(270,150),(200,110),(150,80)]
def karada(z=1.5,cx=478,cy=279,x=640,y=22):
    K=dict(z=z,cx=cx,cy=cy,x=x,y=y);b=put(op('uitoru_e').convert('RGB'),**K)
    m=Image.new('L',(960*2,1305*2));ImageDraw.Draw(m).polygon([(p+180,q+520) for p,q in KATA],fill=255)
    m=nd.gaussian_filter(put(m,z=z/2,cx=cx*2,cy=cy*2,x=x,y=y)/255,1);g=b.mean(-1);sen=np.clip((nd.gaussian_filter(g,18)-g-12)/70,0,1)
    oy=(Y-y)/z+cy;kesu=1-np.clip((oy-560)/25,0,1);kao=np.clip((388-oy)/12,0,1)*np.clip((78-np.abs((X-x)/z+cx-476))/8,0,1)
    a=koku(b,1.35,.8)*np.array((1.02,.9,.72))*kurasa(.75)
    a=a*(1-.55*nd.gaussian_filter(m,14)*(1-m))[...,None]
    fuchi=np.clip(m-nd.gaussian_filter(m,3),0,1)*2.2+nd.gaussian_filter(np.clip(m-nd.gaussian_filter(m,4),0,1),5)*2
    s=hoshi()+(sen*kesu*(.35+.65*kao))[...,None]*np.array((255,190,110.))+fuchi[...,None]*np.array((60,150,255.))
    return a*(1-m[...,None])+s*m[...,None]
def me(z=1.38,x=560,y=352,ana=(795,350),r=(62,56)):
    g=put(hiroge(op('me').convert('L'),250,(30,30,950,620)),z,520-30+250,436-30+250,x,y);a=iro(nobasu(sharp(g,.6),.12,.95,1.1),(2,8,16),(12,56,72),(70,150,160),(214,238,226))*kurasa(.75)*(1-.75*np.clip((Y-500)/130,0,1))[...,None]      # 折り返した下の目は暗くして隠す
    d=np.hypot((X-ana[0])/r[0],(Y-ana[1])/r[1])+nd.gaussian_filter(R.normal(size=X.shape),9)*.5
    m=np.clip((1-d)*16,0,1);w=nd.gaussian_filter(m,16)*(1-m);f=np.clip(m-nd.gaussian_filter(m,3),0,1)+np.clip(nd.gaussian_filter(m,3)-m,0,1)
    a=a*(1-.5*w[...,None])+w[...,None]*np.array((420,90,20.))+f[...,None]*np.array((300,150,50.));return a*(1-m[...,None])+m[...,None]*np.array((2,0,2.))
def semi():
    a=iro(np.clip(1-np.hypot((X-640)/900,(Y-360)/560),0,1),(2,8,8),(10,40,36),(26,84,72));im=op('semi17')
    P=[(i*292-40+(j%2)*146+R.integers(-14,14),j*176+30+R.integers(-12,12),R.uniform(.28,.31),R.integers(-14,14)) for j in range(5) for i in range(6)]
    for x,y,z,k in P:
        c,m=kiri('semi17',.2,.7,z=z,cx=640,cy=440,x=x,y=y,kaku=int(k));a=nose(a,iro(nobasu(sharp(c.mean(-1),1.),.02,.8,.7),(8,52,46),(40,140,118),(160,226,186)),m,.7,None,8)
    c,m=kiri('semi17',.2,.7,z=1.02,cx=640,cy=440,x=640,y=392)
    return nose(a,np.clip(koku(c,1.5,.85)*np.array((1.35,.82,.4))+np.array((26,4,0)),0,255),m,.9,(255,120,20),20)*kurasa(.5)
def yozora(z=.66,x=640,y=150):
    g=put(op('yozora').convert('RGB'),1.36,630,430,640,250);a=koku(g,1.3,1.1)*np.array((.42,.6,1.05));h=np.clip((sharp(g.mean(-1),.8)-205)/40,0,1);a+=(h*60+nd.gaussian_filter(h,5)*170)[...,None]*np.array((1.,.95,.7))
    K=dict(z=z,cx=735,cy=640,x=x,y=y);b=put(hiroge(op('tabibito_e').convert('RGB'),400),**{**K,'cx':1135,'cy':1040});G=b.mean(-1)
    k=np.clip((Y-330)/230,0,1)[...,None];kumo=iro(nobasu(G,.05,.9),(2,3,14),(20,34,84),(96,120,190));a=(a*(1-k)+kumo*1.25*k)*kurasa(.6);a+=np.exp(-((X-x)/230)**2-((Y-y-190)/230)**2)[...,None]*np.array((40,62,120))
    c,m=kiri('tabibito',.35,.8,**K);iwa=np.clip((62-nd.gaussian_filter(G,2))/22,0,1)*np.clip((Y-520)/40,0,1);m=np.maximum(m,iwa)
    return nose(a,np.clip(b*np.array((1.3,.95,.68)),0,255),m,.3,(255,170,70),12)
def sobo(z=.56,x=625,y=290):
    a=iro(np.clip(1-Y/760+.12*np.sin(X/90+Y/40),0,1),(1,8,22),(4,34,66),(16,92,130))
    K=dict(z=1.24,cx=520,cy=330,x=640,y=330,kaku=-4);c,m=kiri('shachi',.3,.7,**K);oy=(Y-330)/1.24+330;m=nd.binary_fill_holes(m>.5)*(oy<500);m=nd.gaussian_filter(m.astype(float),1)
    a=nose(a,iro(nobasu(sharp(c.mean(-1),.4),.12,.95),(1,10,24),(12,60,92),(190,232,240)),m,.6,(30,120,160),16)*kurasa(.6)
    c,m=kiri('rouba',.4,.85,z=z,cx=690,cy=450,x=x,y=y);m=m*np.clip(((X-x)/z+690-10)/150,0,1)
    return nose(a,np.clip(koku(c,1.3,.9)*np.array((1.12,.96,.8)),0,255),m,.75,(255,170,80),20)
def zou(z=.62,x=850,y=300):
    s=np.asarray(op('saibou').convert('L').crop((372,225,680,600)),float);s=np.tile(np.block([[s,s[:,::-1]],[s[::-1],s[::-1,::-1]]]),(2,2)).astype(np.uint8);s=Image.fromarray(s)
    b=put(s,1.9,600,560,640,360);a=iro(nobasu(nd.gaussian_filter(b,.8),.1,.95),(2,10,16),(6,40,50),(24,98,104))*kurasa(.75)*.8
    K=dict(z=z,cx=1498,cy=301,x=x,y=y);c,m=kiri('zou',.3,.7,**K);g=c.mean(-1);w=nd.gaussian_filter(put(s,1.15,600,560,640,360),.6)/255
    ox=(X-x)/z+1498;kao=np.clip((ox-1170)/140,0,1);L=nobasu(sharp(g,.6),.06,.62,.85)
    L=np.clip(L*(1-(1-kao)*.45)+(1-kao)*.5*w*(.35+L),0,1)
    return nose(a,iro(L,(30,6,2),(170,58,8),(255,158,40),(255,234,170)),m,.85,(255,130,30),20)
def P():
    I=t.ichigyou
    return {5:('No5_空っぽの人体',lambda:I(fin(karada()),'空っぽの人体')),6:('No6_目の穴',lambda:I(fin(me()),('誰も気づかない','目の穴'))),
      7:('No7_17年ゼミ',lambda:I(fin(semi()),'17年ゼミ',ue='素数を選んだ虫')),8:('No8_暗い夜空の謎',lambda:I(fin(yozora()),'暗い夜空の謎')),
      9:('No9_祖母の謎',lambda:I(fin(sobo()),('産み終えても生きる','祖母の謎'))),10:('No10_ゾウとがん',lambda:I(fin(zou()),('巨体のパラドックス','ゾウとがん'),meishi=('がん',)))}
if __name__=='__main__':
    q=P();N=[int(v) for v in sys.argv[3:]] or list(q)
    for i in N: kata.build([(q[i][0],q[i][1]())],f'{O}/{i}',f'dai{i}b_' if i in (5,8) else f'dai{i}_')   # b = 1行の字の形を直した版
