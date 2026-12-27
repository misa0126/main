"""台帳No.1(オス)のサムネの作り直し。PYTHONPATH=. python scripts/naze_osu_5_thumb.py <出力> <素材>
素材: kujaku_moto=1823年の百科事典の、羽を広げたクジャクの版画(2倍に拡大) bikoubutsu=ヘッケルの放散虫の図版
絵の意味: 目に見えない小さな敵が一面にいる中で、たくさんの型の羽を広げて立つオス(オスがいるから、子どもの型が毎回変わって敵からにげられる)"""
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from scripts.thumb_daichou_4 import put,iro,nobasu,kurasa,nose,sharp,fin,op,O,t,kata
HANE=[(0,0),(926,0),(926,560),(845,600),(835,640),(772,655),(752,690),(795,745),(730,790),(700,858),(636,850),(630,1000),(300,1000),(300,900),(200,900),(135,820),(150,770),(165,700),(105,682),(82,655),(100,625),(50,600),(0,560)]
def osu(z=1.3,x=640,y=276,cx=480,cy=505):
    b=put(op('bikoubutsu').convert('L'),.68,951,1350,640,360)
    a=iro(nobasu(sharp(b,.4),.06,.8,.9),(14,0,8),(96,6,30),(196,26,52),(255,170,150))*kurasa(.6)
    im=op('kujaku_moto').convert('RGB');K=dict(z=z/2,cx=cx*2,cy=cy*2,x=x,y=y)
    c=put(im,**K)
    g=np.asarray(im,float);s=(g.min(-1)<205);s[:176]&=np.abs(np.arange(s.shape[1])-920)[None]<170;s[:164]=0   # 白い紙と「PAVO.」の字を落とす
    s=nd.binary_closing(s,iterations=3);l,k=nd.label(s);s=l==1+np.argmax(nd.sum(s,l,range(1,k+1)));s=nd.binary_fill_holes(s)
    q=Image.new('L',im.size);ImageDraw.Draw(q).polygon([(2*u,2*v) for u,v in HANE],fill=255)
    m=np.clip(put(Image.fromarray((s*nd.gaussian_filter(np.asarray(q,float),16)).astype(np.uint8)),**K)/255,0,1)
    G=c.mean(-1,keepdims=True);c=c+(sharp(G[...,0],.5)-G[...,0])[...,None]
    c=np.clip(255*(np.clip((G+(c-G)*1.45)/255,0,1)**.78)*np.array((.8,.98,1.02))*kurasa(.75,.95)*.95,0,255)
    return nose(a,c,m,.85,(50,150,120),18)
if __name__=='__main__': kata.build([('No1_オス',t.ichigyou(fin(osu()),'オス',ue='子を産まない性別',y=560))],O,'osu')
