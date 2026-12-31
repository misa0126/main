import importlib.util
from math import cos,sin,radians
from pathlib import Path
sp=importlib.util.spec_from_file_location("kb",Path(__file__).with_name("kujaku_b_figs.py"));k=importlib.util.module_from_spec(sp);sp.loader.exec_module(k)
os_,P,L,CI,EL,g,R,INK,K2=k.os_,k.P,k.L,k.CI,k.EL,k.g,k.R,k.INK,k.K2
fe=k.kj.feather
# --- 1. 坂を転がる雪玉
SL=lambda x: 120+ (x**1.55)*.0072   # 坂の高さ
def slope(stop):
    pts=[(x,SL(x)) for x in range(0,761,20)]
    top="M0 %.0f"%SL(0)+"".join(f"L{x} {y:.0f}" for x,y in pts)
    s=P(top+f"L980 {SL(760):.0f}V{SL(760)+70:.0f}H0Z","#5D7F9C",K2)
    s+=P(top+f"L980 {SL(760):.0f}V{SL(760)+22:.0f}Q850 {SL(760)+36:.0f} 740 {SL(740)+24:.0f}"+"".join(f"L{x} {SL(x)+20+5*sin(x/19):.0f}" for x in range(720,-1,-20))+"Z","#EAF3FA","")
    s+=L(top+f"L980 {SL(760):.0f}",INK,4)
    s+="".join(CI(x,SL(x)+44+a,3,"#8FB0C9","") for x,a in ((60,8),(170,14),(300,2),(410,20),(560,6),(640,24)))
    if stop:
        y=SL(760)
        s+="".join(P(f"M{x} {y+6}V{y-116+j}L{x+13} {y-130+j}L{x+26} {y-116+j}V{y+6}Z",c,K2) for x,j,c in ((880,4,"#B5743C"),(908,-3,"#C58348"),(936,6,"#AD6C36")))
        s+=R(870,y-92,102,15,"#8F5527",2,K2)+R(870,y-42,102,15,"#8F5527",2,K2)
    return s
def ball(x,r,a,h):
    y=SL(min(x,760))-r*.93
    s=CI(0,0,r,"#F7FBFF",K2)+P(f"M{-r*.8:.0f} {r*.55:.0f}A{r} {r} 0 0 0 {r*.97:.0f} {-r*.1:.0f}Q{r*.45:.0f} {r*.72:.0f} {-r*.8:.0f} {r*.55:.0f}Z","#C9DCEB","")
    s+=L(f"M{-r*.72:.0f} {-r*.25:.0f}Q{-r*.55:.0f} {-r*.68:.0f} {-r*.1:.0f} {-r*.78:.0f}M{-r*.6:.0f} {r*.12:.0f}q{r*.12:.0f} {r*.14:.0f} {r*.3:.0f} {r*.1:.0f}","#A9C4D8",3)
    f=fe(h);z=1.55*r/(h+8)
    s+=g(0,0,g(-50*z,-(h/2)*z,f[1],z),1,a)
    return g(x,y,s)
def yuki(stage):
    s=slope(stage>=3)
    B=[(70,30,-20,120),(330,58,25,190),(610,92,55,260)]
    if stage>=3: B=B[:2]+[(772,104,70,290)]
    for i,b in enumerate(B[:min(stage+1,3)]): s+=ball(*b)
    if stage>=1: s+=L("M118 52q44 4 84 30M126 76q28 4 58 24","#EAF3FA",5)
    if stage==2: s+=L("M420 92q38 14 66 42M414 122q24 12 44 34","#EAF3FA",5)
    if stage>=3: s+=L("M430 96q70 30 160 100M420 126q50 26 100 70","#EAF3FA",5)
    return ("-6 -4 992 424",s)
# --- 2. 体力の樽から、羽の鉢へ水をやる
def taru(level,before,ok):
    W="#58B8EE"
    y=lambda v:210-v*1.75
    s=P("M20 26Q2 118 20 214H150Q168 118 150 26Z","#9A6234",K2)
    s+=P("M34 34Q20 118 34 206H136Q150 118 136 34Z","#2A3140","")
    if level>0: s+=P(f"M{27} {y(level):.0f}Q{56} {y(level)-7:.0f} 85 {y(level):.0f}T143 {y(level):.0f}L136 206H34Z",W,"")+L(f"M27 {y(level):.0f}Q56 {y(level)-7:.0f} 85 {y(level):.0f}T143 {y(level):.0f}","#D6F1FF",4)
    else: s+=P("M34 200q50 -6 102 0v6H34Z",W,"")+L("M70 60l12 26l-10 20l14 28M100 96l-8 22l12 18","#5C6678",4)
    s+=f'<path d="M28 {y(before):.0f}H142" stroke="#FFFF80" stroke-width="4" stroke-dasharray="9 7"/>'
    s+="".join(R(8+j,yy,154-2*j,13,"#6E7787",3,K2) for yy,j in ((44,2),(180,2)))
    s+=P("M150 172H182V160H194V172H204Q214 172 214 184V194H200V188H150Z","#C9A23E",K2)+L("M176 158H212",INK,7)+L("M178 158H210","#E2C05A",4)
    s+=L("M207 196V228",W,7)
    # 鉢と羽
    f=fe(250);z=.86
    s+=g(250,-14,g(-46*z,0,f[1],z),1,6 if ok else 6)
    s+=P("M196 226H288L276 286H208Z","#C96F45",K2)+R(190,216,104,17,"#DB8257",4,K2)
    s+=L("M20 216v66M150 216v66M20 250h130","#6B4526",10)
    return ("-4 -22 304 312",s)
k.FIG.update({**{f"yuki{i}":yuki(i) for i in range(4)},"taru_a":taru(48,95,True),"taru_b":taru(0,47,False)})
if __name__=="__main__":
    os_.FIG=k.FIG;os_.RITTAI=False;os_.main()
