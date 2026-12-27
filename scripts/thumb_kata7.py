"""文字の置き方4種類と、本物の昔の版画・薔薇窓を組み合わせた背景(ユーザーの希望。2026年12月26日「文字配置も色々だよね」「背景もセンスを感じる感じに」)。
PYTHONPATH=. python scripts/thumb_kata7.py <出力> <素材>   素材: 1_2.png=ドレのモーセ 6_3.png=シャルトルの薔薇窓 9_3.png=教会の中の油絵 daibutsu.png・buta.png=版画の鎌倉大仏と豚の切り抜き"""
import os,sys
import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
from material_collector import thumb_ichigyou as t,thumb_kata as kata
O,F=sys.argv[1],sys.argv[2]+'/';os.makedirs(O,exist_ok=True);W,H=1280,720;Y,X=np.mgrid[0:H,0:W].astype(float)
fin=lambda a,z=13:Image.fromarray(np.clip(t.zara(np.clip(a,0,255).astype(np.float32),z),0,255).astype(np.uint8)).convert('RGBA')
def put(im,z,cx,cy,x=640,y=360,flip=False,fill=0):
    """元の画像の(cx,cy)が画面の(x,y)に来るように z 倍で置く"""
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT);cx=im.width-cx
    if z<1: im=im.filter(ImageFilter.GaussianBlur(.35/z))
    return np.asarray(im.transform((W,H),Image.AFFINE,(1/z,0,cx-x/z,0,1/z,cy-y/z),Image.BICUBIC,fillcolor=fill),float)
def iro(g,*c):
    """明るさ0〜1を、色の並びに置きかえる"""
    q=np.linspace(0,1,len(c));return np.stack([np.interp(g,q,[k[i] for k in c]) for i in range(3)],-1)
def nobasu(g,lo,hi,p=1.): return np.clip((g/255-lo)/(hi-lo),0,1)**p
kurasa=lambda k=.75,r=1.:(1-k*np.clip(np.hypot((X-640)/(760*r),(Y-360)/(470*r))-.45,0,1))[...,None]
op=lambda n:Image.open(F+n)
db=op('daibutsu.png');dg=db.convert('RGB').convert('L');da=db.getchannel('A').point(lambda v:min(255,int(v*2.2)))
def hotoke(z,y,*c,x=640,sue=700):
    g=put(dg,z,435,300,x,y);m=put(da,z,435,300,x,y)/255
    m=nd.gaussian_filter(m,.8)*np.clip((y+(sue-300)*z-Y)/70,0,1)      # 台座は闇にとかす
    return iro(nobasu(g,.12,.92),*c),m[...,None]
# 1 上と下に大きく: 薔薇窓を後光にした仏
r=put(op('6_3.png').convert('RGB'),1.02,640,478,640,372)
L=r.mean(-1,keepdims=True);a=np.clip(L+(r-L)*1.25,0,255)*1.12*kurasa(.8)
h,m=hotoke(.86,330,(10,8,22),(120,72,30),(240,186,96),(255,240,200))
a=a*(1-.8*nd.gaussian_filter(m[...,0],22)[...,None]);A=a*(1-m)+h*m
# 2 真ん中に大きく1行: 大聖堂の奥にすわる大仏
K=dict(z=1.36,cx=778,cy=560,x=640,y=400);c=put(op('9_3.png').convert('L'),**K)
a=iro(nobasu(c,.08,.86,1.1),(12,2,6),(128,10,20),(236,64,38),(255,206,140))*kurasa(.7)
h,m=hotoke(.75,204,(6,3,6),(46,40,44),(170,162,152),(255,250,236),sue=880)
a=a*(1-.8*nd.gaussian_filter(m[...,0],16)[...,None]);B=a*(1-m)+h*m
# 3 真ん中に大きく、下に小さく: 神の決まりの石板をかかげるモーセ
mo=op('1_2.png').convert('L').crop((42,42,972,1206))
z=1.10;g=put(mo,z,465,0,640,0);w=mo.width*z/2
usiro=put(mo.crop((0,0,930,520)).filter(ImageFilter.GaussianBlur(26)).resize((1500,900)),1,750,450)
f=nd.gaussian_filter(np.clip((w-abs(X-640))/150,0,1),6);g=g*f+usiro*.8*(1-f)
C=iro(nobasu(g,.05,.9,1.05),(4,8,14),(16,62,74),(210,150,60),(255,236,180))*kurasa(.55,1.05)
# 4 真ん中に大きく1行(いちばん気になる言葉だけを大きく): 神の怒りの空の下の、赤い豚
pg=op('buta.png').crop((0,0,565,482));pg.paste((0,0,0,0),(528,0,565,243))   # 後ろの子豚は消す
pg=pg.rotate(11,Image.BICUBIC,center=(512,255))   # 顔を上げて、字の上に出す
pa=pg.getchannel('A').point(lambda v:min(255,int(v*2.4)))
a4=dict(z=2.75,cx=512,cy=255,x=1085,y=128)
m=np.clip((nd.gaussian_filter(put(pa,**a4),2.2)/255-.5)*4+.5,0,1)[...,None]
b=put(pg.convert('RGB').convert('L'),**a4);b=b+1.6*(b-nd.gaussian_filter(b,3))+.5*(b-nd.gaussian_filter(b,14))
naka=iro(nobasu(b,.1,.86,.85),(18,0,4),(150,8,16),(244,48,32),(255,214,170))
sora=nobasu(put(mo.crop((0,0,930,600)),1.42,465,262,flip=True),.05,1.)
soto=iro(sora,(6,8,12),(44,52,62),(120,130,138),(196,200,200))*kurasa(.7)*.8
m0=m[...,0];fu=(nd.gaussian_filter(m0,13)*1.0+nd.gaussian_filter(m0,3)*.5)[...,None]*(1-m)
D=soto*(1-m)*(1-.3*fu)+fu*np.array((255,120,80.))*.6+naka*m
kata.build([('1_上下に大きく',t.ichigyou(fin(A,9),('キリスト教の','聖人ブッダ'))),('2_真ん中にどん',t.ichigyou(fin(B),'聖人ブッダ')),
            ('3_大きく_下に小さく',t.ichigyou(fin(C),'食のタブー',shita='神が禁じた肉')),('4_神が禁じた肉',t.ichigyou(fin(D),'神が禁じた肉'))],O,'kata7')
