"""台帳No.16〜20のサムネ。文字は台帳のサムネ案のまま、背景は決まった型(本物の昔の絵を組み合わせて、答えをたとえる)。
PYTHONPATH=. python scripts/thumb_daichou_16_20.py <出力> <素材> [番号 …]
素材: nodo=昔の解剖図(のどの断面) kawakamasu=ブロッホの魚の図(1783年) seibo=サッソフェラート「聖母子」 ari=フック『顕微鏡図譜』のアリ(1665年)
      yokogao=ボッティチェリの女性の横顔 chikyugi=18世紀の地球儀の版画。_e が付かない物は rembg の切り抜き"""
import sys
import numpy as np
from scripts.thumb_daichou_4 import put,iro,nobasu,kurasa,kiri,nose,sharp,fin,op,O,X,Y,t,kata,nd,Image,ImageDraw
from scripts.thumb_daichou_5_10 import hiroge
from scripts.thumb_toukou2_5 import koku
AKA=[[(635,760),(645,720),(680,680),(740,645),(800,632),(850,645),(890,690),(905,770),(915,790),(910,820),(900,850),(960,870),(1030,890),(1060,940),(1075,1010),(1060,1070),(1010,1110),(980,1140),(900,1170),(860,1168),(810,1145),(780,1120),(755,1105),(700,1130),(660,1165),(610,1210),(575,1212),(515,1205),(510,1195),(600,1140),(640,1120),(690,1090),(660,1085),(665,1050),(690,1020),(715,1010),(715,975),(735,935),(720,905),(695,860),(665,825),(640,790)],
  [(745,1290),(800,1275),(850,1290),(875,1330),(880,1400),(850,1420),(810,1440),(780,1490),(700,1520),(650,1550),(590,1572),(530,1570),(470,1500),(465,1480),(490,1400),(520,1350),(580,1345),(620,1440),(700,1380),(730,1310)]]
def nodo(z=.56,x=700,y=345):
    a=iro(np.clip(.35-.3*(Y/720)+.12*np.sin(X/90+np.sin(Y/60)*1.5)*np.sin(Y/45+X/300),0,1),(2,14,26),(6,52,74),(20,110,130))*kurasa(.8)
    c,m=kiri('nodo',.35,.75,z=z,cx=640,cy=620,x=x,y=y);m=nd.gaussian_filter(nd.binary_fill_holes(m>.5).astype(float),1)
    a=nose(a,iro(nobasu(sharp(c.mean(-1),.6),.05,.95),(6,20,30),(30,96,112),(120,190,190),(226,244,232)),m,.7,(60,190,200),16)
    c,m=kiri('kawakamasu',.3,.7,z=.29,cx=1790,cy=290,x=762,y=338)
    return nose(a,np.clip(koku(c,1.4,1.2)*np.array((1.35,.95,.55))+8,0,255),m,.8,(255,140,40),14)
def kioku(z=.37,x=650,y=366,cx=790,cy=760):
    K=dict(z=z,cx=cx,cy=cy,x=x,y=y);b=put(op('seibo_e').convert('RGB'),z,cx,cy,x,y,fill=(14,10,8))
    a=iro(np.clip(1.05-np.hypot((X-x)/620,(Y-y+20)/420),0,1),(14,7,4),(84,46,18),(176,116,52))
    c,m=kiri('seibo',.3,.7,**K);w=m[...,None]*np.clip((X-395)/90,0,1)[...,None]
    a=a*(1-w)+np.clip(koku(b,1.2,1.0)*np.array((1.02,.96,.86)),0,255)*w*(.35+.65*kurasa(.7))
    p=Image.new('L',(1300,1612));d=ImageDraw.Draw(p)
    for q in AKA:d.polygon(q,fill=255)
    m=put(p.convert('RGB'),z,cx,cy,x,y,fill=(0,0,0)).mean(-1)/255;m=np.clip((nd.gaussian_filter(m,1.6)-.3)/.4,0,1)
    n=nd.gaussian_filter(np.random.default_rng(5).normal(size=X.shape),.8)*9
    g=nd.gaussian_filter(m,22)[...,None]*np.array((255,236,200.))*.55
    return np.clip(a+g*(1-m[...,None]),0,255)*(1-m[...,None])+(np.array((250,246,236.))+n[...,None]-10*(1-nd.gaussian_filter(m,8))[...,None])*m[...,None]
def ari():
    g=np.zeros((720,1280,3))+np.array((26,14,6.));g=iro(np.clip(.5-np.hypot((X-640)/1100,(Y-360)/600),0,1),(20,8,2),(120,58,14),(220,130,40))
    e=op('ari');rng=np.random.default_rng(4)
    def oku(a,x,y,z,k,iro4,hik=None):
        q=e.rotate(k,expand=True,resample=3);q=q.resize((int(q.width*z),int(q.height*z)),3)
        c=Image.new('RGBA',(1280,720));c.paste(q,(int(x-q.width/2),int(y-q.height/2)));v=np.asarray(c,float);m=v[...,3]/255
        return nose(a,iro(nobasu(v[...,:3].mean(-1),.08,.62),*iro4),m,.7,hik or (255,170,70),10)
    A=((18,7,3),(96,40,10),(206,112,36),(255,206,120))
    for x,y,k in ((60,90,8),(330,70,-6),(610,95,10),(890,65,-8),(1170,95,5),(200,650,-8),(1010,655,7),(1260,600,-6),(-20,620,6)):g=oku(g,x,y,.27,k,A)
    return oku(g,610,596,.33,176,((4,18,34),(20,84,130),(90,180,220),(230,250,255)),(90,200,255))
FX,FY=1130,600
def han(z=.385,x=640,y=350):
    r=np.random.default_rng(8);a=iro(np.clip(.25+.25*np.sin(X/260+1)*np.cos(Y/170),0,1),(4,2,16),(34,12,60),(90,40,120))
    s=np.zeros_like(X,float);s[r.integers(0,720,900),r.integers(0,1280,900)]=r.uniform(60,255,900);a=a+(nd.gaussian_filter(s,.8)*5)[...,None]
    im=op('yokogao')
    def kao(m,x0):
        q=m.resize((int(m.width*z),int(m.height*z)),3);c=Image.new('RGBA',(1280,720));c.paste(q,(int(x0),int(y-FY*z)));v=np.asarray(c,float);return v[...,:3],v[...,3]/255
    c,m=kao(im,x-26-FX*z);a=nose(a,np.clip(koku(c,1.3,1.35),0,255),m,.7,(255,190,90),14)
    c,m=kao(im.transpose(0),x+26-(im.width-FX)*z);k=255-c.mean(-1)                                        # 色を逆さにした、鏡の中の自分
    f=np.clip((X-x-150)/230,0,1);n=nd.zoom(r.random((144,256)),5,order=0)[:720,:1280];n2=nd.gaussian_filter(r.normal(size=X.shape),9);n2=(n2-n2.min())/np.ptp(n2)
    m=m*((n*.6+n2*.4)>f)
    a=nose(a,iro(nobasu(k,.05,.95),(10,10,60),(20,90,200),(90,210,255),(240,255,255)),m,.3,(70,170,255),14)
    d=np.zeros_like(X,float)                                                                              # 星くずになって散る
    for _ in range(420):
        t0=r.random()**.7;px=int(x+170+t0*430);py=int(y-20-t0*90+r.normal()*(60+130*t0));w=r.integers(1,6)
        if 0<=py<714 and px<1274:d[py:py+w,px:px+w]=r.uniform(.4,1)
    return np.clip(a+(d+nd.gaussian_filter(d,5)*1.3)[...,None]*np.array((110,210,255.)),0,255)
def gyaku(z=.36,x=640,y=350):
    a=iro(np.clip(.5+.5*np.sin(np.hypot(X-640,(Y-360)*1.15)/15),0,1)*np.exp(-(np.hypot(X-640,Y-360)/620)**2),(40,6,8),(120,18,16),(190,44,26))*kurasa(.75)
    e=op('chikyugi').rotate(180+8,expand=True,resample=3);q=e.resize((int(e.width*z),int(e.height*z)),3)
    c=Image.new('RGBA',(1280,720));c.paste(q,(int(x-q.width/2),int(y-q.height*.64)));v=np.asarray(c,float);m=v[...,3]/255
    m=nd.gaussian_filter(nd.binary_fill_holes(m>.45).astype(float),.8)
    return nose(a,np.clip(koku(v[...,:3],1.5,1.05),0,255),m,.8,(120,220,255),18)
def P():
    I=t.ichigyou
    return {16:('No16_のどの設計ミス',lambda:I(fin(nodo()),('のどの','設計ミス'),meishi=('のど',))),17:('No17_最初の記憶',lambda:I(fin(kioku()),('3歳より前は空白','最初の記憶'))),
      18:('No18_働かないアリ',lambda:I(fin(ari()),'働かないアリ')),19:('No19_反物質',lambda:I(fin(han()),('宇宙から消えた片割れ','反物質'))),
      20:('No20_地磁気逆転',lambda:I(fin(gyaku()),('北と南が入れ替わる','地磁気逆転')))}
if __name__=='__main__':
    q=P();N=[int(v) for v in sys.argv[3:]] or list(q)
    for i in N: kata.build([(q[i][0],q[i][1]())],f'{O}/{i}',f'dai{i}_')
