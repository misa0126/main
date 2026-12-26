"""宗教の食タブー(投稿済み)のサムネ。PYTHONPATH=. python scripts/shukyo_shoku_tabu_7_thumb.py <出力> <素材>
素材: tako=ドニ・ド・モンフォール「巨大なタコ」(1801年) usagi=デューラー「野うさぎ」(1502年)の切り抜き eden=ルーベンスとブリューゲル(父)「エデンの園」
絵の意味: 肉の絵をやめ、日本人がいちばん「え、なんで？」と思う タコ・ウサギ にする(台本の12〜15行。ひれとうろこがない物は禁止、陸ではウサギも)"""
import numpy as np
from scripts.thumb_daichou_4 import put,kurasa,kiri,nose,fin,op,O,t,kata,nd,sharp
from scripts.thumb_toukou2_5 import koku
def tako(z=2.02,x=640,y=352):
    b=put(op('tako').convert('RGB'),z,373,735,x,y)
    s=nd.gaussian_filter(b,(5,5,0));m=(s[...,0]-s[...,1]>24)&(s[...,1]-s[...,2]<14)      # 赤くて黄色くない所 = タコ(黄色い船は外す)
    m=nd.binary_opening(nd.binary_closing(m,iterations=9),iterations=4);l,k=nd.label(m);n=nd.sum(m,l,range(k+1));m=n[l]*m>2500
    m[330:]|=nd.binary_fill_holes(m)[330:]&(np.abs(np.mgrid[0:720,0:1280][1]-x)[330:]<170)
    aka=nd.gaussian_filter(m.astype(float),2)[...,None]      # タコだけ赤く明るく、海と船は青く暗く
    a=koku(b,.8,1.1)*np.array((.26,.46,.6))
    return (a*(1-aka)+np.clip(sharp(b[...,0],.5)[...,None]*np.array((1.12,.42,.3)),0,255)*aka)*kurasa(.7)
def usagi(z=.5,x=640,y=350):
    a=koku(put(op('eden').convert('RGB'),2.3,1000,330,640,360),1.1,1.2)*np.array((.3,.5,.56))*kurasa(.8)
    c,m=kiri('usagi',.3,.7,z=z,cx=1010,cy=960,x=x,y=y)
    return nose(a,np.clip(koku(c,1.5,.9)*np.array((1.18,.98,.78)),0,255),m,.75,(255,170,60),20)
if __name__=='__main__': kata.build([('A_タコ',t.ichigyou(fin(tako()),('神が禁じた','タコ'))),('B_ウサギ',t.ichigyou(fin(usagi()),('ウサギは','食べるな')))],O,'takousa')
