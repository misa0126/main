import importlib.util,random
from math import cos,sin,radians
from pathlib import Path
sp=importlib.util.spec_from_file_location("kj",Path(__file__).with_name("kujaku_v1_figs.py"));kj=importlib.util.module_from_spec(sp);sp.loader.exec_module(kj)
os_,P,L,CI,EL,g,R,T,INK,K2=kj.os_,kj.P,kj.L,kj.CI,kj.EL,kj.g,kj.R,kj.T,kj.INK,kj.K2
spot,head,legs,hen,fan=kj.spot,kj.head,kj.legs,kj.hen,kj.fan
BODY,GREEN,LIME,BROWN,CREAM=kj.BODY,kj.GREEN,kj.LIME,kj.BROWN,kj.CREAM
G=["#1F7F5C","#2F9E6B","#48B274","#2A8C74"]
def train(L_,ghost=False):
    """飾り羽: 1本ずつ描いて重ねる"""
    r=random.Random(4);x0,y0=112,86;s="";e=x0+L_
    s+=P(f"M{x0-6} 66Q{x0+L_*.42:.0f} 74 {e-6:.0f} 116Q{e+10:.0f} 136 {e-8:.0f} 148Q{x0+L_*.45:.0f} 150 {x0-4} 108Z",G[0],K2)
    fs=[];n=max(2,int(L_/27))
    for j in range(n):
        t=.3+.7*(j+1)/n if n>3 else .5+.5*(j+1)/n
        top,bot=72+44*t,112+32*t
        rows=3 if L_>100 else 2
        for q in range(rows):
            x=x0+L_*t-14-(L_/n)*(.33*q)
            fs.append((x,top+9+(bot-top-14)*q/(rows-1)+r.uniform(-1.5,1.5),j*3+q))
    fs.sort(key=lambda f:-f[0])
    for x,y,i in fs:
        s+=L(f"M{x0} {y0+r.randint(-8,8)}Q{x0+(x-x0)*.5:.0f} {y-14:.0f} {x:.0f} {y:.0f}",G[i%4],5)
        s+=L(f"M{x-30:.0f} {y-7:.0f}L{x-6:.0f} {y-1:.0f}",LIME,1.6)+spot(x,y,7.5,70)
    return f'<g opacity=".28">{s}</g>' if ghost else s
def body(extra=""):
    s=legs(92,108)+P("M48 44Q50 92 74 108Q108 122 134 98Q142 78 112 64Q84 60 74 36Z",BODY,K2)+P("M54 62Q60 92 82 104Q100 110 112 106Q84 96 70 62Z","#4D86EA","")
    s+=P("M84 74Q112 62 140 84Q128 104 98 100Q84 92 84 74Z",CREAM,K2)+L("M96 80Q112 75 130 84M94 88Q112 84 126 91M100 95Q110 92 118 95",BROWN,3)
    return s+P("M48 48Q46 26 60 22Q74 24 74 44Z",BODY,"")+head(60,26,BODY)+extra
def pea(L_,ghost=False,tail=False):
    s=train(L_,ghost) if L_ else ""
    if tail: s+="".join(g(120,92,P("M0 -9L60 -7Q68 0 60 7L0 9Z","#B8743A",K2)+L("M6 0H58","#7A4A22",2.5),1,a) for a in (-14,16,0))
    W=max(200,L_+128)
    return s+body(),W
def F(L_,**k):
    s,W=pea(L_,**k);return (f"20 -22 {W-10} 182",s)
def fallen():
    s,_=pea(0,tail=True)
    fe=lambda x,y,a:g(x,y,L("M0 0Q40 -6 78 0",G[1],5)+"".join(L(f"M{20+i*9} -2l10 -9M{20+i*9} -2l10 8",LIME,2) for i in range(5))+spot(84,0,10,80),1,a)
    return ("20 -22 270 188",s+fe(168,150,-8)+fe(190,128,12)+fe(150,146,6))
def gen(rows):
    """代ごとの数: rows=[(数,薄さ)…]"""
    return rows
def flock(kind,n,op=1,k=.5):
    if kind=="hen": b,w=hen()[1],190
    else: b,w=pea(150)[0],285
    return "".join(f'<g opacity="{op}">'+g(i*w*k,0,b,k)+'</g>' for i in range(n)),n*w*k
def gens(kind,ns,k=.5):
    s,x="",0
    for j,(n,op) in enumerate(ns):
        b,w=flock(kind,n,op,k);s+=g(x,0,b);x+=w
        if j<len(ns)-1: s+=L(f"M{x+4} 46h30m-10 -9l10 9l-10 9","#fff",6);x+=46
    return (f"4 -14 {x+6} 96",s)
def letter():
    s=g(0,0,R(8,6,470,250,"#C9B68C",4,"")+R(0,0,470,250,"#F5E9CB",4,K2),1,0)
    s+=g(392,16,R(0,0,58,68,"#A8413A",2,'stroke="#fff" stroke-width="4" stroke-dasharray="5 4"')+CI(29,30,15,"#F0CFA0","")+P("M12 60Q29 38 46 60Z","#F0CFA0",""))+L("M330 30q14 -9 28 0t28 0M330 44q14 -9 28 0t28 0M330 58q14 -9 28 0t28 0","#5B5B66",3)
    s+=T(120,52,"1860年",34,"#5A4A3A")
    s+=T(235,132,"クジャクの羽を見るたびに",36,"#3A2E26")+T(235,186,"気分が悪くなる",36,"#B3262E")
    s+=L("M280 226q18 -20 26 -4t24 -6t24 4t30 -8t40 2","#5A4A3A",3)
    return ("-4 -4 486 264",s)
def seesaw():
    s=P("M300 96L268 168H332Z","#8E97A8",K2)+L("M286 168h28","#5B6474",5)
    pl=g(300,96,R(-250,-7,500,14,"#B98552",5,K2),1,10)
    s+=pl
    s+=g(74,-32,P("M20 60Q10 60 12 48L20 14Q22 6 30 6H70Q78 6 80 14L88 48Q90 60 80 60Z","#6B7384",K2)+L("M38 6Q38 -10 50 -10Q62 -10 62 6",INK,6),.92,10)
    s+="".join(g(398+i*58,26+i*10,hen()[1],.56,6) for i in range(3))
    return ("40 -52 550 226",s)
def oyako():
    c=lambda x:g(x,0,L("M-6 14V26M6 14V26","#D99A3A",3)+EL(0,0,18,15,"#F2D27A",K2)+CI(-14,-14,10,"#F2D27A",K2)+CI(-17,-16,2,INK,"")+P("M-23 -13l-9 3l9 3Z","#E08A2C",""))
    return ("0 -14 330 172",hen()[1]+c(210)+c(256)+c(302).replace("","") if 0 else hen()[1]+"".join(g(200+i*46,118,EL(0,0,18,15,"#F2D27A",K2)+CI(-14,-14,10,"#F2D27A",K2)+CI(-17,-16,2.2,INK,"")+P("M-23 -14l-9 3l9 3Z","#E08A2C","")+L("M-5 14V28M6 14V28","#D99A3A",3)) for i in range(3)))
def kome():
    s=P("M10 26Q4 80 12 128Q60 138 108 128Q116 80 110 26Q60 16 10 26Z","#E9D3A2",K2)+P("M20 26Q18 6 34 10Q60 18 86 10Q102 6 100 26Q60 34 20 26Z","#D8BC82",K2)+L("M16 27Q60 38 104 27","#B3262E",6)
    return ("-2 -2 124 142",s+CI(60,82,33,"#fff",'stroke="#B3262E" stroke-width="4"')+T(60,98,"米",44,"#B3262E"))
def hen_r(): vb,b=hen(); return ("-178 -14 170 172",g(0,0,f'<g transform="scale(-1 1)">{b}</g>'))
FIG={"long":F(330),"naka":F(330,ghost=True,tail=True),"kisetsu":F(150),"nuke":fallen(),"haeru":F(70),"hen":hen(),"henr":hen_r(),"fan":fan(),"gen_a":gens("hen",[(1,1),(2,1),(3,1)]),"gen_b":gens("pea",[(2,1),(1,.8),(1,.3)],.42),"letter":letter(),"seesaw":seesaw(),"oyako":oyako(),"feather":kj.feather(),"kome":kome(),}

sp2=importlib.util.spec_from_file_location("kn",Path(__file__).with_name("naze_kujaku_figs.py"));kn=importlib.util.module_from_spec(sp2);sp2.loader.exec_module(kn)
_f=next(v for v in vars(kn).values() if isinstance(v,dict) and "nest" in v and "chick" in v)
FIG["nest"]=_f["nest"];FIG["chick"]=_f["chick"]
if __name__=="__main__":
    os_.FIG=FIG;os_.RITTAI=False;os_.main()
