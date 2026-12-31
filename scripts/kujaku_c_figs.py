"""No.14 クジャクの羽の自作の絵。kujaku_b_figs.py に、2章からの簡単な絵を足す。
決まり: シーソーくらいの作り込み(簡単な形2〜3個で、見てすぐ分かる)。同じ絵を並べて画面を埋めない"""
import importlib.util
from pathlib import Path
sp=importlib.util.spec_from_file_location("kb",Path(__file__).with_name("kujaku_b_figs.py"));k=importlib.util.module_from_spec(sp);sp.loader.exec_module(k)
os_,P,L,CI,EL,g,R,T,INK,K2=k.os_,k.P,k.L,k.CI,k.EL,k.g,k.R,k.T,k.INK,k.K2
V={n:v for n,v in k.os_.FIG.items()};V.update(k.FIG)
def b(n): return V[n][1]
def wid(n): return ("-60 -8 190 170",L("M-46 74H118","#A9713F",9)+k.kj.widow(n))
def hako(naka=""):
    """開けた贈り物の箱"""
    s=P("M20 70H180V160H20Z","#3A2A33",K2)+naka
    s+=P("M12 84H188V176H12Z","#D8576B",K2)+R(88,84,24,92,"#F6D36B",0,K2)
    s+=g(196,40,R(-10,0,150,26,"#E46A7D",3,K2)+R(54,0,24,26,"#F6D36B",0,K2),1,62)
    return ("0 -30 280 212",s)
def kaidan(n,stop=False):
    """羽の段と好みの段を交互に上る"""
    s="";C=("#4FB7E6","#F49AC2")
    for i in range(n):
        x,h=i*108,46+i*44
        s+=R(x,250-h,108,h,C[i%2],0,K2)
    i=n-1;x,y=i*108,250-46-i*44
    L_=70+n*34
    s+=g(x+104,y-108,'<g transform="scale(-1 1)">'+k.pea(L_)[0]+'</g>',.72)
    if stop: s+=L("M612 44V250","#C9D2DE",9)+g(612,10,P("M-32 -13L-13 -32H13L32 -13V13L13 32H-13L-32 13Z","#E2404E",K2)+R(-20,-6,40,12,"#fff",2,""))+""
    return ("-6 -100 680 356",s)
def kutsu(kome=False):
    """ゴールテープと靴。片方は米袋つき"""
    s=L("M300 -40V130","#fff",7)+"".join(R(286,-40+j*28,14,14,"#22252E",0,"")+R(300,-26+j*28,14,14,"#22252E",0,"") for j in range(6))
    s+=P("M110 60Q106 20 130 18L166 22Q176 44 206 56Q262 64 276 92V108H108Z","#E2574C" if not kome else "#3F8BDB",K2)+R(104,104,176,16,"#fff",7,K2)+L("M168 42l22 -12M184 52l20 -12M202 60l16 -12","#fff",6)
    s+=L("M20 50H86M0 78H84M30 104H86","#CFE6F5",6)
    if kome: s+=g(80,-92,b("kome"),.8)
    return ("-4 -100 330 236",s)
def denchi(before,cost,c):
    """体力の電池。cost の分だけ羽に使う"""
    s=R(0,0,250,100,"#232833",16,'stroke="#fff" stroke-width="8"')+R(254,30,18,40,"#fff",5,"")
    for i in range(before): 
        used=i>=before-cost
        s+=R(14+i*46,14,38,72,"#4A5262" if used else c,6,'stroke="#4FB7E6" stroke-width="5" stroke-dasharray="8 6"' if used else "")
    return ("-6 -6 288 112",s)
def hakari(z):
    """ヒナと体重計"""
    s=g(62-60*z,134-118*z,b("chick"),z*1.0)
    s+=P("M0 118H140L150 150H-10Z","#C9D2DE",K2)+R(-16,148,172,22,"#8A95A6",6,K2)
    return ("-24 -20 190 196",s)
def nefuda():
    s=g(0,0,b("feather"),1)+L("M50 110Q84 120 108 134",'#fff',4)+P("M104 128L132 112H262V190H132L104 172Z","#F7E3B0",K2)+CI(122,150,7,"#3A2E26","")
    return ("-6 -6 274 266",s+T(200,162,"約3％",32,"#3A2E26"))
def hyo(): 
    """答案3枚。どれも9点"""
    p=lambda x,y,a:g(x,y,R(0,0,96,124,"#FBFAF4",3,K2)+T(48,62,"9点",36,"#D8343F")+L("M16 84H80M16 100H64","#B9BEC9",5),1,a)
    return ("-20 -14 290 160",p(4,10,-7)+p(74,0,0)+p(148,-2,7))
def ame_ie():
    s=P("M0 90L90 14L180 90Z","#C9574A",K2)+R(18,90,144,92,"#F3E3C2",0,K2)+R(72,112,42,70,"#8F5B34",2,K2)+CI(106,150,4,"#F2C94C","")
    s+=L("M214 104V168Q214 180 204 178",INK,6)+P("M164 108Q168 62 214 58Q260 62 264 108Q248 98 230 106Q214 98 198 106Q180 98 164 108Z","#4FA3E0",K2)
    s+=L("M196 10l-8 24M232 0l-8 24M268 16l-8 24M288 60l-8 24M286 112l-8 24","#8FD0F5",5)
    return ("-6 -6 306 196",s)
def sumaho(): return ("-6 -6 112 192",R(0,0,100,180,"#22262F",14,'stroke="#fff" stroke-width="5"')+R(10,20,80,132,"#EAF1F7",4,"")+R(20,46,60,34,"#62C46F",9,"")+T(50,71,"ごめん",17,"#fff")+CI(50,165,6,"#8A95A6",""))
def kaban(): return ("-6 -34 172 164",L("M46 34Q46 -24 80 -24Q114 -24 114 34","#6B3F22",9)+P("M6 26H154L160 124H0Z","#B4713C",K2)+P("M6 26H154L148 66Q80 88 12 66Z","#C98549",K2)+R(68,62,24,24,"#F2C94C",4,K2))
def hikari(n):
    """羽の細かい並びに光が入り、青緑だけがはね返る。n=3 で返る矢印まで"""
    s=R(0,150,520,96,"#33405C",10,'stroke="#fff" stroke-width="5"')+"".join(CI(28+i*51.5,172+j*26,8.5,"#B9C7DE","") for i in range(10) for j in range(3))
    A=lambda x1,y1,x2,y2,c:L(f"M{x1} {y1}L{x2} {y2}",INK,17)+L(f"M{x1} {y1}L{x2} {y2}",c,10)+k.kj.g(x2,y2,P("M14 0L-12 -15V15Z",c,K2),1,__import__("math").degrees(__import__("math").atan2(y2-y1,x2-x1)))
    if n>=2:
        for i,c in enumerate(("#FF8082","#FFFF80")): s+=A(40+i*90,6,146+i*90,212,c)
        s+=A(220,6,282,132,"#3FE0D0")
    if n>=3: s+=A(300,132,366,10,"#3FE0D0")
    return ("-6 -12 532 266",s)
def fan_seal():
    from math import cos,sin,radians
    vb,s=V["fan"];r2=""
    for r,n,q in ((92,7,10),(130,10,12),(166,13,13)):
        for i in range(n):
            a=8+164*i/(n-1);r2+=g(r*cos(radians(a)),-r*1.06*sin(radians(a)),R(-q-1,-q-1,2*q+2,2*q+2,"#F6F6F2",3,'stroke="#2B2B33" stroke-width="2"'),1,90-a)
    return (vb,s.replace(k.kj.fanbody(),"")+r2+k.kj.fanbody())
def _hanten(v):
    x,y,w,h=map(float,v[0].split());return (v[0],f'<g transform="translate({2*x+w} 0) scale(-1 1)">{v[1]}</g>')
V["hencamr"]=_hanten(V["hencam"])
V.update({"hikari1":hikari(1),"hikari2":hikari(2),"hikari3":hikari(3),"fan_seal":fan_seal(),"wid_s":wid(30),"wid_m":wid(84),"wid_l":wid(146),"hako":hako(),"hako_hina":hako(g(42,-18,b("chick"),.95)),
 "kaidan2":kaidan(2),"kaidan5":kaidan(5),"kaidan_stop":kaidan(5,True),"kutsu":kutsu(),"kutsu_kome":kutsu(True),
 "den_a":denchi(5,2,"#6FD07A"),"den_b":denchi(2,2,"#FF8082"),"hina_l":hakari(1),"hina_s":hakari(.62),"nefuda":nefuda(),"hyo":hyo(),"ie":ame_ie(),"sumaho":sumaho(),"kaban":kaban()})
if __name__=="__main__":
    os_.FIG=V;os_.RITTAI=False;os_.main()
