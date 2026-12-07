# 「中世の人は、本当に地球が平らだと思っていたのか」の自作の図(5枚)を作るスクリプト。使い方: python scripts/flat_earth_myth_figs.py <出力フォルダ>
from PIL import Image, ImageDraw, ImageFont
import sys
OUT=sys.argv[1]
F="/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"
import glob
F=(glob.glob("/usr/share/fonts/**/ipag.ttf",recursive=True)+glob.glob("/usr/share/fonts/**/ipag*.ttf",recursive=True))[0]
W,H=1600,1000
BG=(18,28,48); CARD=(30,44,72); WHITE=(245,245,245); YEL=(255,214,80); RED=(240,96,80); BLUE=(110,180,255); GRAY=(170,180,200)
def font(s): return ImageFont.truetype(F,s)
def txt(d,xy,s,size,fill=WHITE,anchor="la",bold=True):
    d.text(xy,s,font=font(size),fill=fill,anchor=anchor,stroke_width=(2 if bold else 0),stroke_fill=fill)
def base(title):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    txt(d,(W//2,70),title,62,YEL,"mm")
    d.line([(160,120),(W-160,120)],fill=YEL,width=4)
    return im,d
def arrow(d,x1,y1,x2,y2,c=YEL,w=8):
    d.line([(x1,y1),(x2,y2)],fill=c,width=w)
    import math
    a=math.atan2(y2-y1,x2-x1); L=28
    p=[(x2,y2),(x2-L*math.cos(a-0.45),y2-L*math.sin(a-0.45)),(x2-L*math.cos(a+0.45),y2-L*math.sin(a+0.45))]
    d.polygon(p,fill=c)

# A: distance
im,d=base("カナリア諸島から日本までの距離")
x0=200; full=1200
rows=[("コロンブスの見積もり",2400,"約2400海里（約4500キロ）",RED),("実際の距離",10600,"約1万600海里（約1万9600キロ）",BLUE)]
y=260
for name,v,lab,c in rows:
    txt(d,(x0,y),name,52)
    w=int(full*v/10600)
    d.rounded_rectangle([x0,y+80,x0+w,y+190],radius=14,fill=c)
    txt(d,(x0+w+20 if w<600 else x0+20,y+135),lab,46,WHITE,"lm")
    y+=300
d.rounded_rectangle([360,850,1240,950],radius=20,fill=CARD,outline=YEL,width=4)
txt(d,(W//2,900),"見積もりは実際の4分の1以下",56,YEL,"mm")
im.save(f"{OUT}/A_距離.png")

# B: timeline
im,d=base("「平らな地球」の話が広まった流れ")
items=[("1828年","アーヴィング","『コロンブスの生涯と航海の歴史』","サラマンカの名場面"),
       ("1834年","ルトロンヌ","『両世界評論』の論文","教父を「平ら」寄りに描く"),
       ("1874年","ドレイパー","『宗教と科学の闘争史』","教会の教えとして描く"),
       ("1896年","ホワイト","『科学と神学の戦いの歴史』","歴史の事実として描く")]
y=190
for i,(yr,who,book,note) in enumerate(items):
    d.rounded_rectangle([180,y,1420,y+150],radius=18,fill=CARD,outline=(YEL if i==0 else GRAY),width=4)
    txt(d,(220,y+75),yr,54,YEL,"lm")
    txt(d,(470,y+48),who,50,WHITE,"lm")
    txt(d,(470,y+112),book,38,GRAY,"lm",bold=False)
    txt(d,(1390,y+75),note,38,WHITE,"rm",bold=False)
    if i<3: arrow(d,800,y+152,800,y+192)
    y+=200
im.save(f"{OUT}/B_流れ.png")

# C: objections
im,d=base("アーヴィングの本に書かれた「反対の理由」")
items=["赤道のあたりは暑すぎて、船で越えられない","地球の南半分には、人が住めない","航海には、3年もかかる"]
y=220
for i,s in enumerate(items):
    d.rounded_rectangle([160,y,1440,y+150],radius=18,fill=CARD)
    d.ellipse([195,y+30,285,y+120],fill=YEL)
    txt(d,(240,y+75),str(i+1),56,BG,"mm")
    txt(d,(360,y+75),s,52,WHITE,"lm")
    y+=190
txt(d,(W//2,880),"理由は「地球の形」ではなかった",60,YEL,"mm")
im.save(f"{OUT}/C_反対の理由.png")

# D: Russell vs Hayton
im,d=base("ラッセルとヘイトンの見方")
cx=[190,820]; cw=590
for j,(name,c) in enumerate([("ラッセル",RED),("ヘイトン",BLUE)]):
    d.rounded_rectangle([cx[j],160,cx[j]+cw,260],radius=16,fill=c)
    txt(d,(cx[j]+cw//2,210),name,58,WHITE,"mm")
rows=[("アーヴィングの名場面が","出発点になった"),("アーヴィングの本には","丸いと知る人も出てくる")],[("「科学と宗教の戦い」の本が","神話を広めた"),("書き手から書き手へ渡るうちに","少しずつ話が平らになった")]
y=290
for r in rows:
    for j in range(2):
        d.rounded_rectangle([cx[j],y,cx[j]+cw,y+200],radius=16,fill=CARD)
        txt(d,(cx[j]+cw//2,y+70),r[j][0],40,WHITE,"mm",bold=False)
        txt(d,(cx[j]+cw//2,y+135),r[j][1],46,WHITE,"mm")
    y+=230
d.rounded_rectangle([200,770,1400,940],radius=18,fill=(60,52,20),outline=YEL,width=4)
txt(d,(W//2,820),"同じ点",40,YEL,"mm")
txt(d,(W//2,885),"アーヴィング → ホワイトの流れが神話を育てた",48,WHITE,"mm")
im.save(f"{OUT}/D_比較.png")

# E: illusory truth schematic
im,d=base("くり返しの実験の結果（イメージ図）")
gx0,gy0,gx1,gy1=300,220,1300,800
d.line([(gx0,gy0),(gx0,gy1),(gx1,gy1)],fill=GRAY,width=5)
txt(d,(gx0-30,gy0+20),"本当らしい",40,GRAY,"rm",bold=False)
txt(d,(gx0-30,gy1-20),"そう思わない",40,GRAY,"rm",bold=False)
xs=[450,800,1150]
for i,x in enumerate(xs): txt(d,(x,gy1+50),f"{i+1}回目",44,WHITE,"mm")
up=[600,450,300]; flat=[600,590,600]
d.line(list(zip(xs,up)),fill=RED,width=10)
d.line(list(zip(xs,flat)),fill=BLUE,width=10)
for x,y1,y2 in zip(xs,up,flat):
    d.ellipse([x-16,y1-16,x+16,y1+16],fill=RED); d.ellipse([x-16,y2-16,x+16,y2+16],fill=BLUE)
txt(d,(1180,280),"くり返し出てきた文",42,RED,"lm")
txt(d,(1180,330),"（嘘の文でも上がる）",34,RED,"lm",bold=False)
txt(d,(1180,640),"1回しか出ない文",42,BLUE,"lm")
txt(d,(W//2,930),"中身に関係なく、くり返すほど「本当らしい」と感じた",46,YEL,"mm")
im.save(f"{OUT}/E_実験.png")
print("ok")
