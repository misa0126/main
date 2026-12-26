"""宗教の食タブー(投稿済み)のサムネ。PYTHONPATH=. python scripts/shukyo_shoku_tabu_5_thumb.py <出力> <素材>
素材: eden=ルーベンスとブリューゲル(父)「エデンの園と人間の堕落」(1615年ごろ。リンゴの木の所だけ) niku=ピーテル・クラースのハムの静物画(1625年)の切り抜き hebi=昔の博物図のガラガラヘビの切り抜き(2倍に拡大)
絵の意味: 楽園の「禁断の果実」の代わりに、蛇が肉を守っている"""
import numpy as np
from scipy import ndimage as nd
from scripts.thumb_daichou_4 import put,kurasa,kiri,nose,fin,op,O,t,kata
from scripts.thumb_toukou2_5 import koku
def eden(hz=1.0,hx=225,hy=428,nz=.31,nx=575,ny=352):
    a=koku(put(op('eden').convert('RGB'),2.6,250,140,640,360),1.1,1.25)*kurasa(.8)*np.array((.42,.62,.6))
    c,m=kiri('niku',.45,.85,z=nz,cx=960,cy=640,x=nx,y=ny)
    a=nose(a,np.clip(koku(c,1.5,.85)*np.array((1.12,.9,.82)),0,255),m,.75,(255,150,60),18)
    c,m=kiri('hebi',.3,.7,z=hz/2,cx=200,cy=840,x=hx,y=hy)
    m=np.maximum(m,nd.binary_fill_holes(nd.binary_closing(m>.4,iterations=6)).astype(float)*(np.mgrid[0:720,0:1280][1]<hx+90))      # 目と口の白い所
    return nose(a,np.clip(koku(c,1.8,1.05)*np.array((1.02,.96,.7)),0,255),m,.8,(120,110,20),12)      # 蛇は肉の前を通す
MOJI=[('禁じられた食べ物',('禁じられた','食べ物'))]      # ユーザーが決めた文字。前の案: 食べてはならない/禁断の肉・同じ肉なのに/食べたら罪・神が決めた/食の掟
if __name__=='__main__':
    e=fin(eden());kata.build([(n,t.ichigyou(e.copy(),m)) for n,m in MOJI],O,'kinjirareta')
