"""投稿済みの2本(聖人になったブッダ・宗教の食タブー)のサムネの作り直し2回目。色つきの古い絵を、元の色のまま使う。
PYTHONPATH=. python scripts/thumb_toukou2_5.py <出力> <素材>
素材: maesta=シモーネ・マルティーニの壁画「荘厳の聖母」(1315年) shaka_e=18世紀チベットの釈迦の仏画(3倍に拡大) tengoku=ドレの神曲・天国篇の天使の輪 niku=ピーテル・クラースのハムの静物画(1625年)の切り抜き
聖人ブッダ = キリスト教の聖人と天使が囲むまん中の席に、お釈迦さまが座っている / 食のタブー = 天使の輪のまん中で光る、ただの肉"""
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from scripts.thumb_daichou_4 import put,iro,nobasu,kurasa,kiri,nose,sharp,fin,op,O,X,Y,t,kata
def koku(c,s=1.3,p=1.,k=.4):
    """色をこくして、線をくっきりさせる"""
    G=c.mean(-1,keepdims=True);c=c+(sharp(G[...,0],k)-G[...,0])[...,None];return np.clip(255*np.clip((G+(c-G)*s)/255,0,1)**p,0,255)
def buddha(z=.5,y=122,bz=1.72,bx=510,by=305):
    a=koku(put(op('maesta').convert('RGB'),bz,bx,by,640,130),1.45,1.15)*kurasa(.7)*np.array((.86,.8,.9))
    im=op('shaka_e').convert('RGB');q=Image.new('L',im.size);d=ImageDraw.Draw(q)      # 後光・台座の形(絵の座標)
    d.ellipse((330,62,778,482),fill=255);d.ellipse((128,175,998,1240),fill=255)
    m=nd.gaussian_filter(np.asarray(q,float),2);K=dict(z=z,cx=556,cy=272,x=640,y=y)
    return nose(a,koku(put(im,**K),1.2,.82),put(Image.fromarray(m.astype(np.uint8)),**K)/255,.9,(255,190,80),26)
def niku(z=.33,y=345):
    g=put(op('tengoku').convert('L'),.87,735,815,640,y)
    a=iro(nobasu(sharp(g,.4),.06,.95,1.05),(4,4,18),(28,34,96),(70,86,160),(190,196,240))*kurasa(.85)*.68
    h=np.exp(-(np.hypot((X-640)/330,(Y-y)/210))**2)[...,None];a=a*(1-.55*h)+np.array((255,170,60.))*h*.75
    c,m=kiri('niku',.45,.85,z=z,cx=960,cy=640,x=640,y=y)
    c=koku(c,1.45,.85)*np.array((1.08,.92,.86));return nose(a,np.clip(c,0,255),m,.75,(255,200,90),18)
if __name__=='__main__':
    kata.build([('聖人ブッダ',t.ichigyou(fin(buddha()),'聖人ブッダ',shita='キリスト教にいた仏')),
                ('食のタブー',t.ichigyou(fin(niku()),('神が禁じた肉','食のタブー')))],O,'toukouB')
