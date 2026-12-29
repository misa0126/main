"""台帳No.11〜15のサムネ。文字は台帳のサムネ案のまま、背景は決まった型(本物の昔の絵を組み合わせて、答えをたとえる)。
PYTHONPATH=. python scripts/thumb_daichou_11_15.py <出力> <素材> [番号 …]
素材: adam=ミケランジェロ「アダムの創造」 nou=昔の脳の図 dokuro=頭蓋骨の版画 chizu=1626年の世界地図 zutsuu=クルックシャンク「頭痛」(1819年)
      kujaku14b=円山応挙の孔雀 tora=江戸の虎の絵 shibusawa=渋沢栄一の写真 ishi=ヤップ島の石のお金 satsu=明治の十円札の裏の模様。_e が付かない物は rembg の切り抜き
11 = 神さまのかわりに、脳がアダムの手を動かす / 12 = 地球の中から頭蓋骨がうかぶ / 13 = 頭痛の小鬼を追いはらう、光る砂糖玉
14 = 長い羽を背負ったクジャクと、後ろからねらう虎 / 15 = 石のお金にほられた渋沢栄一(紙も石も、みんなが信じるからお金になる)"""
import sys
import numpy as np
from scripts.thumb_daichou_4 import put,iro,nobasu,kurasa,kiri,nose,sharp,fin,op,O,X,Y,t,kata,nd,Image,ImageDraw
from scripts.thumb_daichou_5_10 import hiroge
from scripts.thumb_toukou2_5 import koku
def hikari(x,y,r):return np.exp(-np.hypot(X-x,Y-y)/r)[...,None]
def ishi_jiyuu(z=.55,tx=650,ty=325):
    K=dict(z=z,cx=981,cy=540,x=tx,y=ty);b=put(hiroge(op('adam_e').convert('RGB'),700),z,1681,1240,tx,ty)
    a=iro(nobasu(sharp(b.mean(-1),.8),.12,.95),(2,6,24),(14,40,96),(70,120,190))*kurasa(.7)*.8
    c,m=kiri('adam',.45,.85,**K);m=m*np.clip((tx+4-X)/6,0,1)
    a=nose(a,np.clip(koku(c,1.3,.95)*np.array((1.02,.98,.95)),0,255),m,.7,(90,150,255),12)
    c,m=kiri('nou',.3,.7,z=.345,cx=640,cy=480,x=858,y=338);m=nd.gaussian_filter(nd.binary_fill_holes(nd.binary_closing(m>.4,iterations=6)).astype(float),1)
    a=a+hikari(858,338,150)*np.array((230,70,20.))
    a=nose(a,iro(nobasu(sharp(c.mean(-1),.8),.15,.9,.9),(50,4,6),(200,52,30),(255,150,70),(255,240,200)),m,.5,(255,110,40),10)
    return a+hikari(tx+20,ty-2,16)*np.array((255,220,150.))*1.3
def sanso():
    b=put(hiroge(op('chizu').convert('RGB'),500),1.02,1108+500,603+500,640,352);g=nobasu(sharp(b.mean(-1),.6),.08,.92)
    a=iro(g,(8,2,18),(48,16,78),(120,70,160))*kurasa(.85)*.7
    d=np.hypot(X-640,Y-352);m=np.clip((358-d)/3,0,1)
    c,s=kiri('dokuro',.3,.7,z=.62,cx=505,cy=575,x=640,y=350);L=nobasu(sharp(c.mean(-1),.7),.1,.95)*s
    kage=np.clip(1.15-(d/365)**3,0,1)
    v=np.clip(g*(.42*(1-s)+s*(.25+.55*L))+s*L*.42,0,1)*kage
    c=iro(v,(2,14,6),(18,92,34),(120,205,50),(240,255,180))
    return nose(a,c,m,.6,(110,230,60),26)
def giyaku(z=.93,x=640,y=375,bx=640,by=430,r=30):
    b=put(hiroge(op('zutsuu_e').convert('RGB'),500),z,787+500,399+500,x,y);k=np.exp(-(np.hypot((X-x)/430,(Y-y+40)/270))**4)[...,None]
    c=koku(b,1.5,1.2);yoru=iro(nobasu(b.mean(-1),.08,.98),(3,5,20),(26,34,86),(100,110,170))*.75
    a=(yoru*(1-k)+np.clip(c*np.array((1.1,.95,.78))-6,0,255)*k)*kurasa(.6)
    d=np.hypot(X-bx,Y-by);n=nd.gaussian_filter(np.random.default_rng(3).normal(size=X.shape),1.2)*14
    h=np.sqrt(np.clip(1-(d/r)**2,0,1));l=np.clip(.9+.2*(h*.7-(X-bx)/r*.4-(Y-by)/r*.5),0,1)
    m=np.clip(r-d,0,1);a=a+(np.exp(-np.clip(d-r,0,None)/44)*(1-m))[...,None]*np.array((255,235,190.))*1.25
    return a*(1-m[...,None])+(np.array((255,250,240.))*l[...,None]+n[...,None])*m[...,None]
def kujaku(z=.8,x=240,y=205):
    b=put(op('tora_e').convert('L'),1.35,690,470,830,300,fill=90);a=iro(nobasu(nd.gaussian_filter(b,10),.1,.9),(24,1,6),(70,6,12),(120,16,18))*kurasa(.75)      # 後ろの岩はぼかす
    c,m=kiri('tora',.3,.75,z=.82,cx=714,cy=480,x=822,y=322);a=nose(a,iro(nobasu(sharp(c.mean(-1),.8),.15,.88),(20,3,4),(170,62,14),(246,150,50),(255,232,180)),m,.6,(200,50,20),18)*.88
    K=dict(z=z,cx=60,cy=20,x=x,y=y);c,m=kiri('kujaku14b',.25,.6,**K)
    G=c.mean(-1,keepdims=True);c=np.clip((G+(c-G)*1.7)*np.array((.85,1.35,1.3))*1.5-14,0,255)
    return nose(a,c,m,.9,(40,220,190),14)
def satsu(z=1.62):
    g=put(op('satsu_e').convert('L').crop((60,80,1140,700)),z,540,315,640,352);a=iro(nobasu(sharp(g,1.),.35,.85),(60,140,100),(16,66,50),(2,16,16))*kurasa(.8)
    c,m=kiri('ishi',.3,.7,z=.98,cx=670,cy=405,x=640,y=352)
    q=nd.gaussian_filter(c.mean(-1),1);h=Image.new('L',(1280,720));ImageDraw.Draw(h).line([(296,232),(324,250),(559,414),(790,369),(974,282),(1004,262)],fill=255,width=62,joint='curve')
    h=nd.gaussian_filter(np.asarray(h,float)/255,4);q=q*(1-h)+nd.shift(q,(-84,0),order=1,mode='nearest')*h;k0=nobasu(q,.1,.85)      # 展示用のひもを消す
    f,s=kiri('shibusawa',.3,.8,z=.46,cx=590,cy=560,x=640,y=350);g=f.mean(-1)
    s=nd.gaussian_filter(nd.binary_fill_holes(s>.5).astype(float),2)*np.clip((590-Y)/60,0,1)
    u=nd.gaussian_filter(g,1.);uki=np.clip((nd.shift(u,(2,2),order=1)-u)*-.012,-.3,.3)            # ほった形に見せる
    ishi=k0-nd.gaussian_filter(k0,9)
    L=k0*(1-s)+s*np.clip(nobasu(sharp(g,1.),.08,.9)*.88+.04+ishi*.9+uki,0,1)
    L=L*(1-.45*nd.gaussian_filter(s,10)*(1-s))
    return nose(a,iro(L,(34,14,4),(140,78,22),(228,164,70),(255,238,190)),m,.85,(255,190,80),20)
def P():
    I=t.ichigyou
    return {11:('No11_自由意志',lambda:I(fin(ishi_jiyuu()),('決めたつもりが後だった','自由意志'))),12:('No12_酸素',lambda:I(fin(sanso()),('地球を変えた猛毒','酸素'))),
      13:('No13_偽薬',lambda:I(fin(giyaku()),('砂糖玉で痛みが消える','偽薬'))),14:('No14_クジャクの羽',lambda:I(fin(kujaku()),('邪魔なほどモテる','クジャクの羽'))),
      15:('No15_一万円札',lambda:I(fin(satsu()),('材料費は約20円','一万円札')))}
if __name__=='__main__':
    q=P();N=[int(v) for v in sys.argv[3:]] or list(q)
    for i in N: kata.build([(q[i][0],q[i][1]())],f'{O}/{i}',f'dai{i}_')
