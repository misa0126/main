"""投稿済みの2本(聖人になったブッダ・宗教の食タブー)のサムネを、今の型(台帳の文字+本物の昔の絵の組み合わせ)で作り直したもの。
PYTHONPATH=. python scripts/thumb_toukou2_4.py <出力> <素材>
素材: shaka=ガンダーラの釈迦坐像の切り抜き bara=シャルトル大聖堂の薔薇窓 garasu=薔薇窓のガラスの色 buta=スウェーデンの古い図版の豚の切り抜き mose=ドレのモーセ(十戒の石板をくだく場面)
聖人ブッダ = 顔は仏のまま、衣だけがキリスト教のステンドグラス(物語の中身はそのまま、教えと名前だけ着がえた)
食のタブー = 神の怒りの空と稲妻(ドレの、モーセが十戒の石板をくだく場面)の前に、赤く光る豚"""
import os,sys
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from scripts.thumb_daichou_4 import put,iro,nobasu,kurasa,kiri,nose,sharp,fin,op,X,Y,O,t,kata
def buddha(z=.345,y=8):
    b=put(op('bara').convert('RGB'),1.12,642,468,640,130);L=b.mean(-1,keepdims=True)
    a=iro(nobasu(sharp(L[...,0],.4),.03,.8,.85),(2,4,20),(16,38,120),(50,104,214),(176,206,250))*kurasa(.7)*.95
    K=dict(z=z,cx=798,cy=70,x=640,y=y);c,m=kiri('shaka',.4,.8,**K);g=c.mean(-1)
    e=nobasu(sharp(g,.9),.16,.86,1.1)
    kao=iro(e,(30,12,4),(150,84,22),(240,178,74),(255,240,196))
    w=put(op('garasu').convert('RGB'),1.15,320,320,640,y+(800-70)*z);v=w.mean(-1)
    s=iro(nobasu(v,.04,.75,.8),(26,2,4),(168,18,16),(246,92,28),(255,206,96))       # 赤と金のガラス
    koromo=s*(.32+.95*e[...,None])+np.array((255,190,110.))*(e[...,None]**4)*.25
    yy=(Y-y)/z+70;xx=(X-640)/z+798
    eri=np.clip((yy-(690+np.minimum(np.abs(xx-798),300)**2*-.0014+0))/14,0,1)[...,None]    # えりから下が衣
    return nose(a,kao*(1-eri)+koromo*eri,m,.8,(255,150,60),20)
KATACHI=[(72,760),(68,715),(90,694),(130,694),(170,630),(208,560),(214,520),(196,440),(200,360),(225,325),(265,318),(305,345),(400,240),(480,165),(560,105),(680,58),(790,35),(900,40),(1050,78),(1200,125),(1350,155),(1480,155),(1600,120),(1800,30),(1800,930),(1500,1035),(1250,1050),(1130,1035),(1090,1120),(1040,1120),(960,1070),(900,1040),(830,950),(760,880),(660,830),(560,806),(470,808),(400,812),(300,822),(150,822),(95,800)]
def buta(z=.51,x=400,y=424):
    im=op('mose').convert('L')
    a=iro(nobasu(sharp(put(im,2.4,8,365,-2,350),.6),.04,.8,.85),(2,10,12),(10,52,52),(58,132,118),(200,232,200))*kurasa(.6)
    c,m=kiri('buta',.35,.8,z=z,cx=60,cy=740,x=x,y=y)
    q=Image.new('L',(1800,1485));ImageDraw.Draw(q).polygon(KATACHI,fill=255);m=m*0+nd.gaussian_filter(put(q,z=z,cx=60,cy=740,x=x,y=y)/255,1.2)   # 子豚・えさ箱・後ろの線を落とす
    return nose(a,iro(nobasu(sharp(c.mean(-1),.8),.12,.78,.72),(26,0,4),(160,10,16),(246,60,36),(255,216,170)),m,.8,(255,70,40),20)
if __name__=='__main__':
    P=[('聖人ブッダ',t.ichigyou(fin(buddha()),'聖人ブッダ',shita='キリスト教にいた仏')),
       ('食のタブー',t.ichigyou(fin(buta()),('神が禁じた肉','食のタブー')))]
    kata.build(P,O,'toukou')
