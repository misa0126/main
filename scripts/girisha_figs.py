"""No.181 ギリシャの神々の自作の絵(2027年1月1日)。
PYTHONPATH=. python scripts/girisha_figs.py scripts/naze_girisha_kami_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。神も人も丸い顔だけで、神は頭の飾りと持ち物で見分ける。
名前は区切り表の文字と矢印で付ける。地図の海岸線は Natural Earth(girisha_map.json)"""
import importlib.util
import json
import math
from pathlib import Path

sp = importlib.util.spec_from_file_location("heikei_b", Path(__file__).with_name("heikei_b_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, INK, K, LL, hito = n.os_, n.INK, n.K, n.LL, n.kao
V = {}
YE, RE, BL, SEA, DSEA = "#FFE45C", "#FF8082", "#7FD4F5", "#3E8FC4", "#27567F"
HADA = "#FFE3C8"


def me(kao):
    """顔の表情: futsu 怒る=oko 笑う=wara 困る=koma 眠れない=nemu"""
    eye = f'<circle cx="-14" cy="4" r="4.5" fill="{INK}"/><circle cx="14" cy="4" r="4.5" fill="{INK}"/>'
    ho = '<ellipse cx="-25" cy="15" rx="6" ry="4" fill="#FFB7A8"/><ellipse cx="25" cy="15" rx="6" ry="4" fill="#FFB7A8"/>'
    if kao == "oko":
        return eye + f'<path d="M-25 -11L-7 -4M25 -11L7 -4M-8 22q8 -8 16 0" fill="none" {K}/>' + ho
    if kao == "wara":
        return f'<path d="M-21 5q7 -9 14 0M7 5q7 -9 14 0" fill="none" {K}/><path d="M-11 14H11Q9 28 0 28T-11 14Z" fill="#B5433C" {K}/>' + ho
    if kao == "koma":
        return eye + f'<path d="M-24 -6L-8 -11M24 -6L8 -11M-8 22q8 -7 16 0" fill="none" {K}/><path d="M33 -16q-9 13 0 16t0 -16Z" fill="#7FD4F5" stroke="{INK}" stroke-width="2"/>' + ho
    if kao == "nemu":
        return f'<path d="M-22 2H-6M6 2H22" fill="none" {K}/><path d="M-20 12q6 4 12 0M8 12q6 4 12 0" fill="none" stroke="#9A6FB0" stroke-width="4" stroke-linecap="round"/><path d="M-25 -12L-7 -5M25 -12L7 -5M-8 25q8 -7 16 0" fill="none" {K}/>'
    return eye + f'<path d="M-9 18q9 8 18 0" fill="none" {K}/>' + ho


def kami(x, y, w, kao="futsu", k=1.0):
    """zeus hera posei ares aph heph bore herm apo tsuki(狩りの女神)"""
    face = f'<ellipse cx="0" cy="4" rx="38" ry="40" fill="{HADA}" {K}/>'
    back, top = "", ""
    beard = lambda c: f'<path d="M-37 8Q-22 16 0 15T37 8Q40 46 20 52Q10 66 0 58Q-10 66 -20 52Q-40 46 -37 8Z" fill="{c}" {K}/><ellipse cx="0" cy="23" rx="15" ry="10" fill="{HADA}"/>'
    hair = lambda c: f'<path d="M-40 6Q-46 -44 0 -44T40 6Q34 -18 0 -20T-40 6Z" fill="{c}" {K}/>'
    long = lambda c: f'<path d="M-46 50Q-60 -48 0 -48T46 50Z" fill="{c}" {K}/>'
    if w == "zeus":
        top = beard("#F4F5FA") + hair("#F4F5FA") + f'<path d="M-36 -24Q0 -42 36 -24" fill="none" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M-36 -24Q0 -42 36 -24" fill="none" stroke="#FFC93C" stroke-width="7" stroke-linecap="round"/>' + f'<path d="M66 -42L48 2H62L52 42L86 -10H70L82 -42Z" fill="{YE}" {K}/>'
    elif w == "hera":
        back, top = long("#7A4A2E"), f'<path d="M-39 2Q-38 -36 0 -36T39 2Q24 -14 0 -18T-39 2Z" fill="#7A4A2E" {K}/><path d="M-28 -34L-32 -64L-14 -48L0 -70L14 -48L32 -64L28 -34Q0 -44 -28 -34Z" fill="#FFC93C" {K}/>'
    elif w == "posei":
        top = beard("#5FB7D9") + hair("#5FB7D9") + LL("M66 56V-44M48 -44V-22Q48 -8 66 -8T84 -22V-44", "#FFC93C", 6)
    elif w == "ares":
        top = f'<path d="M-42 20V-6Q-42 -46 0 -46T42 -6V20L26 12V-8Q0 -18 -26 -8V12Z" fill="#B9BEC9" {K}/><path d="M-14 -44Q-20 -76 24 -72Q56 -66 50 -24Q40 -50 14 -46Z" fill="#E4574F" {K}/>'
    elif w == "aph":
        back, top = long("#F5C451"), f'<path d="M-39 2Q-38 -36 0 -36T39 2Q20 -8 8 -24Q-8 -8 -39 2Z" fill="#F5C451" {K}/><circle cx="-26" cy="-32" r="14" fill="#F27BA5" {K}/><path d="M-33 -32q7 -8 12 -1q-1 8 -8 5" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    elif w == "heph":
        top = beard("#8A5232") + f'<path d="M-40 -6Q-40 -46 4 -48T40 -6Q0 -24 -40 -6Z" fill="#C9743E" {K}/>' + LL("M66 54V-14", "#B9773F", 8) + f'<rect x="46" y="-38" width="42" height="26" rx="4" fill="#AEB4C2" {K}/>'
    elif w == "bore":
        back = f'<path d="M-44 40L-62 22L-50 12L-68 -8L-50 -14L-54 -40L-30 -38L-20 -62L0 -46L20 -62L30 -38L54 -40L50 -14L68 -8L50 12L62 22L44 40Z" fill="#CFEFFB" {K}/>'
        top = f'<path d="M-37 8Q-20 18 0 15T37 8Q38 40 22 44L12 62L0 48L-12 62L-22 44Q-38 40 -37 8Z" fill="#CFEFFB" {K}/><ellipse cx="0" cy="23" rx="15" ry="10" fill="{HADA}"/>'
    elif w == "herm":
        top = f'<path d="M-44 -10Q-40 -48 0 -48T44 -10Q0 -26 -44 -10Z" fill="#8FC46B" {K}/><path d="M-36 -28Q-70 -34 -74 -60Q-46 -60 -28 -40ZM36 -28Q70 -34 74 -60Q46 -60 28 -40Z" fill="#fff" {K}/>'
    elif w == "apo":
        back = "".join(f'<path d="M-7 -52L0 -72L7 -52Z" fill="#FFC93C" {K} transform="rotate({a})"/>' for a in range(-90, 91, 30))
        top = hair("#E9A13B")
    elif w == "tsuki":
        back, top = long("#4F8F77"), f'<path d="M-39 2Q-38 -36 0 -36T39 2Q24 -14 0 -18T-39 2Z" fill="#4F8F77" {K}/><path d="M-18 -66A24 24 0 1 0 18 -66A20 16 0 0 1 -18 -66Z" fill="#FFF3B0" {K}/>'
    elif w == "ou":  # ペルシャの王
        top = beard("#3A3340") + hair("#3A3340") + f'<path d="M-34 -28V-62H34V-28Q0 -40 -34 -28Z" fill="#FFC93C" {K}/><path d="M-34 -48H34" {K}/>'
    elif w == "rou":  # 老いた王
        top = beard("#E3E5EC") + hair("#E3E5EC") + f'<path d="M-28 -34L-32 -58L-14 -46L0 -62L14 -46L32 -58L28 -34Q0 -44 -28 -34Z" fill="#FFC93C" {K}/>'
    elif w == "iraq":
        top = beard("#3E3450") + f'<path d="M-40 -6Q-42 -36 -26 -44Q-50 -52 -52 -72Q-34 -58 0 -62Q34 -58 52 -72Q50 -52 26 -44Q42 -36 40 -6Q0 -24 -40 -6Z" fill="#E0A63F" {K}/>'
    elif w in ("otoko", "waka"):
        top = hair("#5B3B28" if w == "otoko" else "#2F3340")
    elif w in ("onna", "hime"):
        c = "#8C4A3A" if w == "onna" else "#4B3A33"
        back, top = long(c), f'<path d="M-39 2Q-38 -36 0 -36T39 2Q20 -8 6 -24Q-10 -6 -39 2Z" fill="{c}" {K}/>' + (f'<path d="M-30 -32Q0 -46 30 -32" fill="none" stroke="#FFC93C" stroke-width="7" stroke-linecap="round"/>' if w == "hime" else "")
    return f'<g transform="translate({x} {y}) scale({k})">{back}{face}{top}{me(kao)}</g>'


VB = {"zeus": "-50 -60 142 130", "posei": "-50 -60 142 130", "heph": "-50 -62 142 132", "bore": "-74 -70 148 140", "ares": "-50 -82 110 136", "hera": "-60 -78 120 136",
      "herm": "-80 -66 160 116", "apo": "-78 -78 156 130", "tsuki": "-60 -92 120 148", "ou": "-50 -70 100 136", "rou": "-50 -70 100 136", "iraq": "-60 -80 120 146"}
for w in ("zeus", "hera", "posei", "ares", "aph", "heph", "bore", "herm", "apo", "tsuki", "ou", "rou", "otoko", "waka", "onna", "hime", "iraq"):
    for e in ("futsu", "oko", "wara", "koma"):
        V[f"{w}_{e}"] = (VB.get(w, "-58 -54 116 110"), kami(0, 0, w, e))

KUMO = lambda x, y, k=1.0, c="#fff": f'<g transform="translate({x} {y}) scale({k})"><path d="M-90 30Q-120 28 -112 2Q-104 -20 -78 -14Q-70 -46 -34 -42Q-10 -66 22 -46Q56 -54 68 -20Q104 -24 108 6Q108 30 82 30Z" fill="{c}" {K}/></g>'


def nami(w, y, h, amp, c, c2, L=80, off=0):
    """横いっぱいの波。amp が大きいほど荒れる"""
    def p(y0, o):
        d, x, s = f"M{-L+o} {y0}", -L + o, 1
        while x < w + L:
            d += f"q{L/4} {-amp} {L/2} 0t{L/2} 0"
            x += L
        return d + f"V{h+20}H{-L}Z"
    return f'<path d="{p(y, off)}" fill="{c}" {K}/><path d="{p(y + (h - y) * .42, off + L / 2.6)}" fill="{c2}"/>'


def waku(w, h, s, sora):
    """角を丸めた窓の中に絵を入れる"""
    i = f"c{abs(hash((w, h, len(s)))) % 99999}"
    return (f"0 0 {w} {h}", f'<defs><clipPath id="{i}"><rect x="3" y="3" width="{w-6}" height="{h-6}" rx="14"/></clipPath></defs><g clip-path="url(#{i})"><rect width="{w}" height="{h}" fill="{sora}"/>{s}</g>'
            f'<rect x="3" y="3" width="{w-6}" height="{h-6}" rx="14" fill="none" stroke="#fff" stroke-width="5"/>')


def fune(x, y, k=1.0, rot=0, ho="#F7EBD0", naki=False):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({k})">' + LL("M0 8V-84", "#9A6238", 6) + f'<path d="M6 -80Q52 -62 48 -14H6ZM-6 -80Q-44 -62 -40 -14H-6Z" fill="{ho}" {K}/>'
            f'<path d="M-74 -12Q-58 34 0 34T78 -18L66 -6H-60Z" fill="#B5703C" {K}/><path d="M-56 10H62" stroke="{INK}" stroke-width="3"/></g>')


def shinden(x, y, k=1.0, rot=0, c="#F6EFDD"):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M-70 0H70V12H-70Z" fill="{c}" {K}/>' + "".join(f'<rect x="{a}" y="-62" width="17" height="62" fill="{c}" {K}/>' for a in (-60, -34, -8, 18, 43))
            + f'<path d="M-74 -62H74L0 -100Z" fill="{c}" {K}/></g>')


def ie(x, y, k=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><rect x="-26" y="-34" width="52" height="34" fill="#F3E3C3" {K}/><path d="M-34 -34H34L0 -62Z" fill="#D9694A" {K}/><rect x="-7" y="-20" width="14" height="20" fill="#7A4A2E"/></g>'


# ゼウスが妻のヘラを雲から吊るす。足には鉄の台が2つ
kana = lambda x, y: f'<path d="M{x-40} {y}H{x+40}L{x+18} {y+16}V{y+28}L{x+32} {y+42}H{x-32}L{x-18} {y+28}V{y+16}Z" fill="#8D95A6" {K}/>'
V["tsurusu"] = waku(640, 420, KUMO(170, 84, 1.5) + kami(150, 78, "zeus", "oko", 1.15) + LL("M262 92Q380 60 436 104", "#FFC93C", 7)
                    + f'<path d="M436 196L376 316H496Z" fill="#E88FB0" {K}/>' + LL("M408 316V362M464 316V362", "#FFC93C", 6) + kana(384, 360) + kana(488, 360) + kami(436, 158, "hera", "koma", 1.12), "#8FCBEA")

# 網にかかったアレスとアフロディテ
ami = lambda x0, y0, x1, y1, d=30: "".join(f'<path d="M{x} {y0}L{x+(y1-y0)} {y1}M{x} {y0}L{x-(y1-y0)} {y1}"/>' for x in range(int(x0 - (y1 - y0)), int(x1 + (y1 - y0)), d))
V["ami"] = ("0 0 620 330", f'<path d="M40 320V120Q40 92 70 92H100V320ZM520 320V92H550Q580 92 580 120V320Z" fill="#9A6238" {K}/><rect x="70" y="220" width="480" height="76" rx="18" fill="#F2DDB0" {K}/>'
            + kami(232, 172, "ares", "koma", 1.5) + kami(392, 180, "aph", "koma", 1.5)
            + f'<defs><clipPath id="am"><path d="M310 22Q470 40 540 226Q520 282 310 284T80 226Q150 40 310 22Z"/></clipPath></defs><g clip-path="url(#am)" stroke="{INK}" stroke-width="6" opacity=".4">{ami(60,10,560,300,58)}</g><g clip-path="url(#am)" stroke="#FFE45C" stroke-width="2.6">{ami(60,10,560,300,58)}</g>'
            + LL("M310 22Q470 40 540 226Q520 282 310 284T80 226Q150 40 310 22Z", "#FFE45C", 4) + LL("M310 22V4", "#FFE45C", 5))

# 天から投げ落とされて、丸一日落ち続ける
V["ochiru"] = waku(700, 380, nami(700, 318, 380, 10, SEA, DSEA) + f'<path d="M470 330Q500 268 570 272T672 330Z" fill="#7CB36A" {K}/>' + KUMO(130, 74, 1.05) + kami(116, 70, "zeus", "oko", .8)
                   + f'<path d="M232 84Q430 92 520 232" fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="4 18" stroke-linecap="round"/><g transform="rotate(38 400 140)">{kami(400, 140, "heph", "koma", .85)}</g>'
                   + f'<circle cx="634" cy="66" r="30" fill="#FF9D4D" {K}/>', "#F2B98A")

# 北風が敵の船を沈める
kaze = "".join(LL(d, "#fff", 7) for d in ("M196 96Q280 70 350 96T470 84q34 -10 26 -32t-34 -4", "M200 134Q300 118 420 140T610 124", "M190 172Q260 170 330 184q38 12 24 34t-36 4"))
V["arashi"] = waku(760, 400, nami(760, 262, 400, 58, DSEA, "#1B3F60", 150) + KUMO(110, 110, 1.25, "#8E9AAE") + kami(112, 110, "bore", "oko", 1.15) + kaze
                   + fune(390, 272, .85, -32, RE) + fune(560, 250, .95, 28, RE) + fune(690, 292, .7, -48, RE) + f'<g opacity=".96">{nami(760, 322, 400, 44, "#2B6391", "#1B3F60", 130, 30)}</g>', "#5B6F86")

# 海の性格と神の性格: 静かな海・荒れた海(同じ大きさ)
V["umi1"] = waku(560, 400, f'<circle cx="470" cy="70" r="34" fill="{YE}" {K}/>' + nami(560, 214, 400, 8, SEA, "#327BAA", 90) + fune(190, 200, 1.0), "#BFE6F5")
V["umi2"] = waku(560, 400, KUMO(140, 62, .9, "#76829A") + KUMO(420, 56, 1.0, "#76829A") + f'<path d="M300 84L276 140H298L282 190L330 126H308L324 84Z" fill="{YE}" {K}/>' + nami(560, 216, 400, 70, DSEA, "#1B3F60", 180) + fune(190, 200, 1.0, -34)
                 + nami(560, 262, 400, 52, "#2B6391", "#1B3F60", 160, 50), "#4A5A70")
# 海の中に神の顔が見えてくる
V["umi3"] = waku(560, 400, KUMO(140, 62, .9, "#76829A") + KUMO(420, 56, 1.0, "#76829A") + f'<path d="M300 84L276 140H298L282 190L330 126H308L324 84Z" fill="{YE}" {K}/>' + nami(560, 216, 400, 70, DSEA, "#1B3F60", 180) + fune(190, 200, 1.0, -34)
                 + nami(560, 262, 400, 52, "#2B6391", "#1B3F60", 160, 50) + kami(400, 296, "posei", "oko", 1.15), "#4A5A70")

# ヘリケ: 海辺の町 → 地震と津波で海の底へ
def heli(shizumu):
    if not shizumu:
        s = nami(720, 286, 380, 8, SEA, "#327BAA", 90) + f'<path d="M-10 236H440Q500 240 520 300L560 400H-10Z" fill="#C9A26B" {K}/>' + shinden(150, 224, 1.1) + ie(300, 236, 1.0) + ie(372, 238, .9) + ie(436, 242, .8)
        return waku(720, 380, f'<path d="M-10 240L90 120L190 200L300 90L430 240Z" fill="#9DB98A" opacity=".8"/>' + s, "#BFE6F5")
    s = f'<path d="M-10 318Q200 300 440 322L560 400H-10Z" fill="#7C6A55" {K}/>' + shinden(150, 318, 1.1, -7) + ie(300, 322, 1.0, 12) + ie(372, 326, .9, -16) + ie(440, 334, .8, 9)
    return waku(720, 380, s + f'<g opacity=".45">{nami(720, 120, 380, 30, SEA, DSEA, 130)}</g>' + LL("M-20 120" + "q32 -30 65 0t65 0" * 6, "#fff", 4), "#8294A8")


V["heli1"], V["heli2"] = heli(0), heli(1)

# 海を300回むちで打つ。足かせも投げこむ
kase = lambda x, y: f'<g transform="translate({x} {y})"><ellipse cx="-34" cy="0" rx="22" ry="18" fill="none" stroke="{INK}" stroke-width="15"/><ellipse cx="-34" cy="0" rx="22" ry="18" fill="none" stroke="#C7CCD8" stroke-width="8"/><ellipse cx="40" cy="8" rx="22" ry="18" fill="none" stroke="{INK}" stroke-width="15"/><ellipse cx="40" cy="8" rx="22" ry="18" fill="none" stroke="#C7CCD8" stroke-width="8"/>' + LL("M-11 2Q4 14 18 6", "#C7CCD8", 6) + '</g>'
V["muchi"] = waku(720, 390, f'<path d="M-10 210H196Q224 300 250 400H-10Z" fill="#C9A26B" {K}/>' + nami(720, 250, 390, 34, SEA, DSEA, 130, 20) + f'<path d="M-10 210H176Q200 260 214 400H-10Z" fill="#C9A26B" {K}/>'
                  + kami(104, 150, "ou", "oko", 1.35) + LL("M176 176L236 138", "#7A4A2E", 12) + LL("M236 138Q330 20 430 92T540 246", "#E9C08A", 6)
                  + "".join(LL(d, YE, 6) for d in ("M540 226L528 196", "M566 232L584 204", "M514 236L486 220")), "#F3D9A8")
V["muchi2"] = (V["muchi"][0], V["muchi"][1].replace("</g><rect", kase(350, 316) + "</g><rect", 1)) if "</g><rect" in V["muchi"][1] else V["muchi"]
V["kase"] = ("-68 -28 142 64", kase(0, 0))


def pc(x, y, k=1.0, mode="tomaru"):
    g = {"tomaru": f'<circle cx="0" cy="-64" r="30" fill="none" stroke="#fff" stroke-width="9" stroke-dasharray="128 60" stroke-linecap="round"/>',
         "kao": f'<g transform="translate(0 -66) scale(1.35)">{me("oko")}</g>', "ok": f'<g transform="translate(0 -66) scale(1.35)">{me("wara")}</g>'}[mode]
    c = {"tomaru": "#3E5B8C", "kao": "#FFB3A8", "ok": "#BFE6F5"}[mode]
    return f'<g transform="translate({x} {y}) scale({k})"><rect x="-104" y="-134" width="208" height="140" rx="12" fill="#AEB4C2" {K}/><rect x="-92" y="-122" width="184" height="116" rx="4" fill="{c}" {K}/>{g}<path d="M-132 30L-108 6H108L132 30Q132 42 118 42H-118Q-132 42 -132 30Z" fill="#D5D9E3" {K}/><path d="M-90 18H90" stroke="{INK}" stroke-width="4"/></g>'


PV = "-140 -142 280 192"
for m in ("tomaru", "kao", "ok"):
    V["pc_" + m] = (PV, pc(0, 0, 1, m))
# 最後: パソコンへのお供え物
V["sonae"] = ("0 0 620 300", pc(310, 158, 1.05, "kao") + f'<path d="M30 232H590V262H30Z" fill="#B9773F" {K}/>' + "".join(
    f'<path d="M{x-44} 196H{x+44}Q{x+38} 222 {x+12} 222V232H{x-12}V222Q{x-38} 222 {x-44} 196Z" fill="#F4F5FA" {K}/>' for x in (92, 528))
              + "".join(f'<circle cx="{x}" cy="{y}" r="19" fill="#F29A3E" {K}/>' for x, y in ((74, 180), (110, 180), (92, 152))) + "".join(f'<circle cx="{x}" cy="{y}" r="19" fill="#fff" {K}/>' for x, y in ((510, 180), (546, 180), (528, 152))))

V["sara"] = ("36 126 112 112", f'<path d="M48 196H136Q130 222 104 222V232H80V222Q54 222 48 196Z" fill="#F4F5FA" {K}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="19" fill="#F29A3E" {K}/>' for x, y in ((74, 180), (110, 180), (92, 152))))

# 三角と丸の映画
V["eiga"] = waku(640, 360, f'<path d="M330 60H600V310H330V220M330 150V60" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M170 90L262 250H78Z" fill="#4A5160" {K}/><path d="M392 196L424 252H360Z" fill="#4A5160" {K}/><circle cx="486" cy="150" r="22" fill="#4A5160" {K}/>', "#F4F5FA")
V["eiga2"] = waku(640, 360, f'<path d="M330 60H600V310H330V220M330 150V60" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M170 60L278 250H62Z" fill="{RE}" {K}/><g transform="translate(170 186) scale(1.25)">{me("oko")}</g><path d="M400 180L444 256H356Z" fill="#BFE6F5" {K}/><g transform="translate(400 230) scale(.62)">{me("koma")}</g><circle cx="500" cy="150" r="32" fill="#FFF0A8" {K}/><g transform="translate(500 146) scale(.75)">{me("koma")}</g>'
                 + "".join(LL(d, RE, 6) for d in ("M286 130L312 112", "M296 170H326")), "#F4F5FA")

# 読める物と読めない物
V["denki"] = ("0 0 400 190", f'<rect x="12" y="44" width="92" height="116" rx="12" fill="#F4F5FA" {K}/><rect x="40" y="66" width="36" height="72" rx="8" fill="#AEB4C2" {K}/><rect x="44" y="70" width="28" height="32" rx="5" fill="#fff" {K}/>' + LL("M122 102H246M222 80L248 102L222 124", BL, 8)
              + f'<path d="M334 12Q392 14 392 68Q392 98 364 118V138H304V118Q276 98 276 68Q276 14 334 12Z" fill="{YE}" {K}/><path d="M308 138H360V158Q360 178 334 178T308 158Z" fill="#AEB4C2" {K}/>')
V["yometai"] = ("0 0 400 190", fune(70, 112, .8) + LL("M140 92Q190 92 214 60L262 30M240 26L266 28L256 52M140 102Q190 104 214 128L262 158M238 162L266 160L256 136", RE, 7) + fune(330, 62, .5, 0) + fune(330, 168, .5, -150))

# 人の気持ちを読む力: 頭の中のハート
V["kokoro"] = ("0 0 300 300", f'<path d="M246 142Q250 40 148 34Q44 34 40 136Q40 190 78 220V288H192V246H222Q240 244 236 220L232 190L260 180Q256 160 246 142Z" fill="{HADA}" {K}/><path d="M146 196Q84 154 84 118Q84 88 112 88Q134 88 146 110Q158 88 180 88Q208 88 208 118Q208 154 146 196Z" fill="{RE}" {K}/>')

# 牛の描く神さま
ushi = lambda x, y, k=1.0, e="": f'<g transform="translate({x} {y}) scale({k})">{e}<path d="M-44 -30Q-74 -38 -70 -64Q-44 -62 -32 -46ZM44 -30Q74 -38 70 -64Q44 -62 32 -46Z" fill="#F7EBD0" {K}/><path d="M-46 -24L-74 -12Q-66 8 -42 0ZM46 -24L74 -12Q66 8 42 0Z" fill="#8A5A3C" {K}/><path d="M-46 -20Q-44 -52 0 -52T46 -20Q48 20 32 34H-32Q-48 20 -46 -20Z" fill="#fff" {K}/><path d="M-46 -20Q-44 -50 -8 -52Q4 -20 -20 2Q-44 10 -46 -20Z" fill="#8A5A3C"/><path d="M-46 -20Q-44 -52 0 -52T46 -20Q48 20 32 34H-32Q-48 20 -46 -20Z" fill="none" {K}/><ellipse cx="0" cy="36" rx="38" ry="24" fill="#F6B9B0" {K}/><circle cx="-13" cy="34" r="5" fill="{INK}"/><circle cx="13" cy="34" r="5" fill="{INK}"/><circle cx="-20" cy="-8" r="5" fill="{INK}"/><circle cx="20" cy="-8" r="5" fill="{INK}"/></g>'
wa = f'<ellipse cx="0" cy="-74" rx="40" ry="11" fill="none" stroke="{INK}" stroke-width="13"/><ellipse cx="0" cy="-74" rx="40" ry="11" fill="none" stroke="{YE}" stroke-width="7"/>'
V["ushi"] = ("0 0 640 330", LL("M376 316L432 30M600 316L544 30M488 30V12", "#9A6238", 9) + f'<rect x="368" y="28" width="240" height="220" fill="#FFF8E4" {K}/>' + ushi(488, 156, 1.0, wa) + ushi(130, 150, 1.4) + f'<path d="M190 238Q250 262 300 196L326 214Q276 300 176 282Z" fill="#fff" {K}/>' + LL("M296 218L372 142", "#B9773F", 7) + f'<path d="M360 152L390 124L380 166Z" fill="{RE}" {K}/>')
# 国ごとの神の顔
iro = lambda c, h, m: f'<ellipse cx="0" cy="4" rx="38" ry="40" fill="{c}" {K}/><path d="M-40 6Q-46 -44 0 -44T40 6Q34 -18 0 -20T-40 6Z" fill="{h}" {K}/><circle cx="-14" cy="6" r="7.5" fill="#fff" {K}/><circle cx="14" cy="6" r="7.5" fill="#fff" {K}/><circle cx="-14" cy="6" r="4" fill="{m}"/><circle cx="14" cy="6" r="4" fill="{m}"/><path d="M-9 24q9 7 18 0" fill="none" {K}/>'
V["kao_kuro"] = ("-50 -90 100 142", wa + iro("#8A5A3C", "#2B2422", "#2B2422"))
V["kao_ao"] = ("-50 -90 100 142", wa + iro("#FBE0CC", "#D9793F", "#2E8BD0"))

# 火の神と水の神 → 火と水
V["hi"] = ("0 0 150 200", f'<path d="M76 8Q84 54 118 78Q146 104 138 142Q128 192 74 192T10 138Q8 104 38 80Q36 104 52 108Q46 54 76 8Z" fill="#FF7A45" {K}/><path d="M76 98Q82 122 100 136Q108 176 74 178T48 138Q66 128 76 98Z" fill="{YE}"/>')
V["mizu"] = ("0 0 150 200", f'<path d="M75 8Q140 92 140 130Q140 192 75 192T10 130Q10 92 75 8Z" fill="#5FB7E8" {K}/><path d="M38 128Q38 160 66 168" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/>')

# 2つのかめ
def kame(x, y, c, tama, k=1.0):
    dots = "".join(f'<circle cx="{a}" cy="{b}" r="13" fill="{tama}" {K}/>' for a, b in ((-36, -128), (-10, -138), (18, -132), (40, -124), (4, -118)))
    return f'<g transform="translate({x} {y}) scale({k})">{dots}<path d="M-52 -122H52L44 -96Q86 -66 74 -18Q64 26 32 36H-32Q-64 26 -74 -18Q-86 -66 -44 -96Z" fill="{c}" {K}/><path d="M-74 -44H74M-77 -26H77" stroke="{INK}" stroke-width="4"/><path d="M-62 -122H62V-108H-62Z" fill="{c}" {K}/></g>'


V["kame1"] = ("-90 -156 180 200", kame(0, 0, "#7C6688", RE))
V["kame2"] = ("-90 -156 180 200", kame(0, 0, "#D9A04A", YE))
tama = lambda L: "".join(f'<circle cx="{20+i*34}" cy="18" r="14" fill="{c}" {K}/>' for i, c in enumerate(L))
V["tama_mix"] = ("0 0 156 36", tama((RE, YE, RE, YE)))
V["tama_warui"] = ("0 0 156 36", tama((RE, RE, RE, RE)))

V["heart"] = ("-4 -4 168 150", f'<path d="M80 138Q4 84 4 44Q4 6 40 6Q66 6 80 34Q94 6 120 6Q156 6 156 44Q156 84 80 138Z" fill="{RE}" {K}/>')
V["kaminari"] = ("-4 -4 150 170", KUMO(74, 48, .62) + f'<path d="M88 62L52 114H76L62 160L108 98H82L98 62Z" fill="{YE}" {K}/>')

# 城壁のある町(トロイア)
shiro = lambda c: f'<path d="M6 150V58H30V74H52V58H76V74H98V58H122V74H144V58H168V150Z" fill="{c}" {K}/><path d="M70 150V112Q87 92 104 112V150Z" fill="#5E3A1E" {K}/><path d="M87 58V16" {K}/><path d="M87 16L128 28L87 40Z" fill="{{f}}" {K}/>'
V["shiro"] = ("0 8 174 146", shiro("#E3C48F").format(f=RE))
V["machi"] = ("-82 -108 164 126", shinden(0, 0))
V["fune"] = ("-82 -92 166 132", fune(0, 0))
V["shizumu"] = ("-96 -100 192 150", fune(0, 0, .9, -34) + LL("M-92 34q23 -18 46 0t46 0t46 0t46 0", BL, 8))

# 病気のしるし
V["uma"] = ("0 0 170 190", f'<path d="M52 184Q66 130 50 104L22 118Q4 112 10 90L44 44L50 8L72 34Q128 40 146 108L156 184Z" fill="#A9693C" {K}/><path d="M72 34Q128 40 146 108L156 184H128Q132 92 72 34Z" fill="#4A3527" {K}/><circle cx="58" cy="62" r="5" fill="{INK}"/><path d="M14 100L34 96" {K} fill="none"/>')
V["awa"] = ("0 0 170 150", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EAF7FD" {K}/><path d="M{x-r*.5} {y-r*.2}q{r*.2} {-r*.4} {r*.5} {-r*.4}" fill="none" stroke="#7FD4F5" stroke-width="4" stroke-linecap="round"/>' for x, y, r in ((46, 92, 34), (104, 54, 40), (118, 116, 24), (38, 32, 18))))

# うるさくて眠れない神 → 洪水
hitotachi = lambda y, k: "".join(f'<g transform="translate({60+i*84} {y-(i%2)*14}) scale({k})">{kami(0,0,("otoko","onna","waka")[i%3],"wara")}</g>' for i in range(8))
V["urusai"] = waku(720, 390, f'<circle cx="640" cy="56" r="26" fill="#FFF3B0" {K}/>' + KUMO(360, 118, 1.5) + kami(360, 104, "iraq", "nemu", 1.05) + f'<path d="M-10 318H730V400H-10Z" fill="#C9A26B" {K}/>' + hitotachi(318, .74)
                   + "".join(LL(f"M{x} 244L{x+d} 206", YE, 6) for x, d in ((130, 24), (180, 16), (540, -16), (592, -24))), "#3E4F78")
V["kozui"] = waku(720, 390, f'<circle cx="640" cy="56" r="26" fill="#FFF3B0" {K}/>' + "".join(f'<path d="M{x} {y}l-10 30" stroke="{BL}" stroke-width="5" stroke-linecap="round"/>' for x, y in ((90, 60), (150, 150), (210, 40), (560, 150), (520, 60), (612, 120), (60, 180), (670, 190)))
                  + KUMO(360, 118, 1.5) + kami(360, 104, "iraq", "oko", 1.05) + ie(150, 290, 1.3, -14) + ie(560, 292, 1.3, 16) + nami(720, 256, 390, 40, SEA, DSEA, 150), "#3E4F78")

# 世界の似顔絵: 額に入った海の神
V["gaku"] = ("0 0 560 430", f'<rect x="4" y="4" width="552" height="422" rx="8" fill="#D9A04A" {K}/><rect x="16" y="16" width="528" height="398" fill="#FFC93C" {K}/><svg x="34" y="33" width="492" height="364" viewBox="0 0 560 400" preserveAspectRatio="none">{V["umi3"][1]}</svg>')

# ギリシャの地図
m = json.loads(Path(__file__).with_name("girisha_map.json").read_text())
pin = lambda x, y, c: f'<circle cx="{x*m[0]:.0f}" cy="{y*m[1]:.0f}" r="11" fill="{c}" {K}/>'
mp = lambda s: waku(m[0], m[1], f'<path d="{m[2]}" fill="#E6D3A1" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>' + s, SEA)
V["chizu"] = mp("")
V["chizu_umi"] = mp(pin(.462, .488, YE) + pin(.423, .303, RE))
V["chizu_helike"] = mp(pin(.299, .4515, RE) + pin(.462, .488, "#fff"))

if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
