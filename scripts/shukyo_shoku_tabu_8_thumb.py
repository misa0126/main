"""投稿中のサムネ「鎖をかけた肉・禁じられた食べ物」を、文字も構図も同じまま、昔の油絵の質感にする(これからのサムネの昔の絵とそろえるため)。
PYTHONPATH=. python scripts/shukyo_shoku_tabu_8_thumb.py <出力> <素材>   素材: meat=scripts/shukyo_shoku_tabu_4_bg.py で作る meat.png(同じ種で同じ絵になる)"""
import numpy as np
from scripts.thumb_daichou_4 import kurasa,fin,op,O,X,Y,t,kata,nd
def muki(g,s=5):
    """絵の流れに沿う向き(筆を動かす向き)"""
    gx,gy=nd.sobel(g,1),nd.sobel(g,0);a,b,c=(nd.gaussian_filter(v,s) for v in(gx*gx,gx*gy,gy*gy))
    return .5*np.arctan2(2*b,a-c)+np.pi/2
def nagasu(v,k,n):
    """向き k に沿って n 画素ずつ前後へのばす = 筆あと"""
    dx,dy=np.cos(k),np.sin(k);f=lambda u:sum(nd.map_coordinates(u,[Y+dy*i,X+dx*i],order=1,mode='nearest') for i in range(-n,n+1,2))/(n+1)
    return np.stack([f(v[...,i]) for i in range(3)],-1) if v.ndim==3 else f(v)
def aburae(a,r=5,n=8,atsui=30,moto=.28):
    """a を油絵にする: 細かい光を面にまとめる(桑原フィルタ)→ 筆あと → 絵の具の盛り上がり"""
    g=a.mean(-1);best=None;w=2*r+1
    for oy in(-r,r):
        for ox in(-r,r):
            q=lambda u:nd.shift(nd.uniform_filter(u,w),(oy,ox),order=0,mode='nearest')
            va=q(g*g)-q(g)**2;c=np.stack([q(a[...,i]) for i in range(3)],-1)
            if best is None: best,o=va,c
            else: k=va<best;best=np.where(k,va,best);o=np.where(k[...,None],c,o)
    o=(1-moto)*o+moto*a;k=muki(nd.gaussian_filter(g,1.5));o=nagasu(o,k,n)
    h=nagasu(nd.gaussian_filter(np.random.default_rng(3).normal(size=g.shape),.9),k,26);h/=h.std()      # 筆の毛のすじ
    h=h*.6+nd.gaussian_filter(o.mean(-1),1)/38
    e=np.clip(nd.gaussian_filter(nd.sobel(h,0)+nd.sobel(h,1),.6),-4,4)
    return o-e[...,None]*atsui/4*(.35+o.mean(-1,keepdims=True)/200)
def niku():
    a=np.asarray(op('meat').convert('RGB').resize((1280,720)),float).copy();a[470:662,452:800]=nd.gaussian_filter(nd.grey_closing(a,(31,31,1)),(6,6,0))[470:662,452:800]      # 皿の上の粒は消す
    g=a.mean(-1,keepdims=True)
    aka=nd.gaussian_filter(np.clip((a[...,0]-a[...,1]-30)/40,0,1),3);aka=np.clip(nd.gaussian_filter(nd.grey_closing(aka,9),2),0,1)[...,None]
    q=np.linspace(0,255,5);f=lambda c:np.stack([np.interp(g[...,0],q,k) for k in c],-1)
    d=np.sqrt(np.maximum(nd.gaussian_filter(g[...,0]**2,9)-nd.gaussian_filter(g[...,0],9)**2,0));d=np.clip((d-10)/22,0,1)[...,None]      # 細かい所 = 鎖・肉のすじ
    b=a*(1.12,.9,.76)*aka+f(((6,36,106,170,250),(4,26,82,146,238),(4,17,52,108,206)))*(1-aka)      # 灰色の所: 暗い所は茶色、皿は古い真ちゅう、鎖の光は銀
    return (aburae(b,2,3,26,.45)*d+aburae(b,6,9,17)*(1-d))*kurasa(.8)
if __name__=='__main__': kata.build([('禁じられた食べ物_油絵',t.ichigyou(fin(niku(),7),'禁じられた食べ物'))],O,'aburae')
