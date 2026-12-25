"""竜の回の自作の絵(ヘビに部品がついて竜になる絵・イモリ・虹・骨など)と世界地図。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_ryu_figs.py scripts/naze_ryu_scenes.txt <作業フォルダ> [Natural Earth を置くフォルダ]
色: 緑=ヘビの体、オレンジ=骨・ほかの動物の部品、水色=水と雨、黄=脳・答え"""
import importlib.util, random
from pathlib import Path

spec = importlib.util.spec_from_file_location("os_", Path(__file__).with_name("naze_osu_figs.py"))
os_ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(os_)
W, g, INK = os_.W, os_.g, os_.INK
G, G2, O, B, Y, RD, GY, BONE = "#6CCB5F", "#3F9A45", "#FFB347", "#5CC8F2", "#FFE45C", "#FF6B6B", "#B9BEC7", "#F4E8CC"
BODY = "M42 40Q66 28 78 56Q90 96 116 84Q138 72 132 50Q134 26 158 32Q180 40 178 66"


def tube(p, c, w):
    return f'<path d="{p}" stroke="#fff" stroke-width="{w+5}" fill="none" stroke-linecap="round"/><path d="{p}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'


def head(c, mane=False, horn=False, lion=False):
    s = ""
    if mane:
        s += f'<path d="M52 12L70 18L62 26L76 34L62 40L70 52L52 52Z" fill="{O}" {W}/>'
    if horn:
        h = '<path d="M38 18Q42 4 56 0M44 10L36 2M30 18Q28 4 18 0M27 9L34 0" stroke="{}" stroke-width="{}" fill="none" stroke-linecap="round"/>'
        s += h.format("#fff", 9) + h.format("#B9763A", 5)
    s += f'<path d="M4 38Q4 26 18 22Q26 12 42 15Q60 18 58 36Q56 54 38 54H16Q4 52 4 38Z" fill="{c}" {W}/>'
    s += f'<circle cx="34" cy="29" r="6.5" fill="#fff"/><circle cx="32" cy="29.500" r="3.6" fill="{INK}"/><circle cx="10" cy="34" r="1.8" fill="{INK}"/>'
    return s + f'<path d="M6 43Q20 48 36 43" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'


def ryu(scale=False, wing=False, leg=False, horn=False, mane=False, c=G, feather=False, c2=G2):
    s = ""
    if wing:
        s += f'<path d="M108 74Q98 18 66 2Q104 -10 124 8Q148 0 164 12Q142 22 138 40Q134 60 124 78Z" fill="{O}" {W}/><path d="M112 70Q112 30 124 8M118 72Q126 34 164 12" stroke="#fff" stroke-width="2.2" fill="none"/>'
    if feather:
        for x, y, r in ((60, 32, -30), (76, 44, 10), (84, 66, 20), (98, 84, 60), (120, 82, 130), (136, 62, 150), (134, 38, 190), (152, 28, 260), (172, 40, 300)):
            s += g(x, y, f'<path d="M0 0Q-9 -14 0 -28Q9 -14 0 0Z" fill="{B if x%8 else RD}" stroke="#fff" stroke-width="1.8"/>', 1, r)
    if leg:
        L = lambda x, y: f'<path d="M{x} {y}V{y+20}M{x} {y+20}L{x-9} {y+27}M{x} {y+20}L{x} {y+29}M{x} {y+20}L{x+9} {y+27}"'
        for x, y in ((80, 70), (118, 90), (150, 40)):
            s += L(x, y) + ' stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round"/>' + L(x, y) + f' stroke="{O}" stroke-width="6.5" fill="none" stroke-linecap="round"/>'
    s += tube(BODY, c, 20)
    if scale:
        s += f'<path d="{BODY}" stroke="{c2}" stroke-width="12" fill="none" stroke-dasharray="3 7"/>'
    return s + head(c, mane, horn)


VB = "-4 -14 196 136"


def imori(u=False):
    c = "#A9705A"
    s = "".join(tube(p, c, 7) for p in ("M34 30L22 14M34 40L22 58", "M70 30L82 14M70 42L82 58"))
    s += tube("M80 36Q104 26 118 44", c, 9) + f'<ellipse cx="54" cy="36" rx="32" ry="15" fill="{c}" {W}/><ellipse cx="20" cy="36" rx="17" ry="13" fill="{c}" {W}/>'
    if u:
        s += "".join(f'<path d="M{x} {y}l5 -5l5 5l-5 5Z" fill="{G}" stroke="{G2}" stroke-width="1"/>' for x in range(30, 78, 10) for y in (28, 36, 44)) + "".join(f'<path d="M{x} {y}l4 -4l4 4l-4 4Z" fill="{G}" stroke="{G2}" stroke-width="1"/>' for x, y in ((86, 34), (95, 33), (104, 36)))
    return s + f'<circle cx="13" cy="31" r="2.6" fill="{INK}"/><circle cx="13" cy="41" r="2.6" fill="{INK}"/>'


def hebi():
    return tube("M20 20Q44 10 48 34T78 40T112 26", G, 13) + f'<ellipse cx="17" cy="20" rx="14" ry="10" fill="{G}" {W}/><circle cx="12" cy="17" r="2.5" fill="{INK}"/>' + f'<path d="M20 20Q44 10 48 34T78 40T112 26" stroke="{G2}" stroke-width="7" fill="none" stroke-dasharray="3 6" stroke-dashoffset="-14"/>'


def grid(one, many):
    s = ""
    for i in range(9):
        x, y = i % 3 * 142, i // 3 * 86
        s += f'<rect x="{x}" y="{y}" width="134" height="78" rx="6" fill="{"#FFF6C9" if i == 5 else "#EDEFF2"}" stroke="{Y if i == 5 else "#fff"}" stroke-width="{5 if i == 5 else 2}"/>' + g(x + 7, y + 5, one() if i == 5 else many())
    return ("-4 -4 428 262", s)


def cells():
    cols = [G] * 37 + [O] * 26 + ["#8E97A6"] * 28
    return ("-3 -3 332 174", "".join(f'<circle cx="{i%13*25+12}" cy="{i//13*24+12}" r="10" fill="{c}" stroke="#fff" stroke-width="2"/>' for i, c in enumerate(cols)))


def me(r):
    return ("0 0 120 76", f'<path d="M4 38Q60 -18 116 38Q60 94 4 38Z" fill="#fff" stroke="{INK}" stroke-width="3"/><circle cx="60" cy="38" r="25" fill="#8A5A3C"/><circle cx="60" cy="38" r="{r}" fill="#17171C"/><circle cx="68" cy="29" r="4.5" fill="#fff"/>')


def noise(body, seen):
    rnd = random.Random(4)
    s = '<rect width="140" height="84" rx="6" fill="#C9CDD4" stroke="#fff" stroke-width="3"/>' + g(10, 12, f'<g opacity="{.8 if seen else .22}">{body}</g>')
    return ("-3 -3 146 90", s + "".join(f'<rect x="{rnd.random()*134:.0f}" y="{rnd.random()*78:.0f}" width="5" height="5" fill="{rnd.choice(["#17181C", "#fff", "#70757F"])}" opacity=".75"/>' for _ in range(300)))


neko = '<path d="M36 58Q30 26 44 22L42 6L54 14H66L78 6L76 22Q90 26 84 58Z" fill="#6E5A4A"/>'


def ago():
    """ゾウの下あご(洗濯板のような歯)"""
    s = f'<path d="M6 34Q2 58 26 68Q70 86 118 62Q146 48 150 10Q152 0 140 2Q128 6 124 24Q112 40 84 40Q40 38 26 28Q10 22 6 34Z" fill="{BONE}" stroke="#8B6E45" stroke-width="3"/>'
    s += f'<path d="M44 40Q46 20 58 20H104Q114 22 112 40Q80 48 44 40Z" fill="#D9BC8A" stroke="#8B6E45" stroke-width="2.5"/>'
    return ("0 -4 156 86", s + "".join(f'<path d="M{x} 21V41" stroke="#8B6E45" stroke-width="3"/>' for x in range(56, 110, 9)))


def niji(two=False):
    s = "".join(f'<path d="M{20+i*8} 110A{100-i*8} {92-i*8} 0 0 1 {220-i*8} 110" stroke="{c}" stroke-width="9" fill="none"/>' for i, c in enumerate(("#F26A6A", "#FFB347", "#FFE45C", "#6CCB5F", "#5CC8F2", "#A98BE0")))
    if two:
        h = f'<path d="M-24 -6Q-24 -22 0 -22Q24 -22 24 -6Q24 18 0 26Q-24 18 -24 -6Z" fill="{G}" {W}/><circle cx="-10" cy="-4" r="4" fill="{INK}"/><circle cx="10" cy="-4" r="4" fill="{INK}"/><path d="M-7 13Q0 17 7 13" stroke="{INK}" stroke-width="2.5" fill="none"/>'
        s += g(40, 116, h) + g(200, 116, h)
    s += f'<path d="M-10 142Q15 134 40 142T90 142T140 142T190 142T250 142V160H-10Z" fill="{B}" stroke="#fff" stroke-width="2"/>' if two else ""
    return ("-12 8 264 154" if two else "10 8 220 106", s)


def kage():
    return ("0 0 130 110", f'<path d="M12 104Q-4 62 24 48Q20 16 54 14Q90 -2 102 32Q132 48 118 104Q100 96 90 106Q78 94 66 106Q52 94 40 106Q28 96 12 104Z" fill="#7D6BC2" stroke="{RD}" stroke-width="3" stroke-dasharray="7 6"/><text x="65" y="82" font-family="Noto Sans CJK JP" font-weight="900" font-size="58" text-anchor="middle" fill="#fff">？</text>')


def uchujin():
    """学生が描いたような、別の星の動物"""
    k = 'stroke="#3B3F55" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    s = '<rect width="130" height="140" rx="4" fill="#FFFDF4" stroke="#fff" stroke-width="3"/>'
    s += f'<ellipse cx="65" cy="62" rx="34" ry="30" {k}/><circle cx="52" cy="54" r="8" {k}/><circle cx="78" cy="54" r="8" {k}/><circle cx="52" cy="54" r="2.5" fill="#3B3F55"/><circle cx="78" cy="54" r="2.5" fill="#3B3F55"/>'
    s += f'<path d="M54 74Q65 82 76 74M50 35L40 14M80 35L90 14M32 62L14 50M98 62L116 50M44 86L36 122M56 91L54 124M74 91L76 124M86 86L94 122" {k}/><circle cx="40" cy="12" r="4" {k}/><circle cx="90" cy="12" r="4" {k}/>'
    return ("-3 -3 136 146", s)


def orochi():
    s = ""
    for x, y in ((10, 34), (34, 14), (60, 4), (88, 0), (118, 0), (146, 4), (172, 14), (196, 34)):
        s += tube(f"M103 100Q{(x+103)//2+(x-103)//3} 76 {x} {y+14}", G, 11) + f'<ellipse cx="{x}" cy="{y+10}" rx="12" ry="9" fill="{G}" {W}/><circle cx="{x-4}" cy="{y+8}" r="2.2" fill="{RD}"/><circle cx="{x+4}" cy="{y+8}" r="2.2" fill="{RD}"/>'
    return ("-6 -4 220 122", s + f'<path d="M58 112Q66 84 103 82Q140 84 148 112Z" fill="{G2}" {W}/>')


def yama(free=False):
    """水をせき止めるヴリトラ / 倒されて水が流れる"""
    s = f'<path d="M4 110L70 14L100 52L126 26L190 110Z" fill="#8B7355" {W}/><path d="M56 34L70 14L84 32Q76 40 70 34Q64 42 56 34Z" fill="#fff"/>'
    if free:
        s += f'<path d="M92 60Q100 84 78 96Q70 104 72 118H128Q130 100 112 92Q104 80 104 60Z" fill="{B}" stroke="#fff" stroke-width="2.5"/>'
    else:
        p = "M22 100Q90 118 164 96Q176 78 140 78Q88 88 48 76Q40 60 84 58Q104 60 124 54"
        s += tube(p, G, 13) + f'<ellipse cx="128" cy="52" rx="15" ry="10" fill="{G}" {W}/><circle cx="133" cy="49" r="2.6" fill="{RD}"/>'
    return ("0 6 196 116", s)


def kawa(kind):
    if kind == "river":
        return ("0 0 120 110", f'<rect width="120" height="110" rx="8" fill="#5E9A54" stroke="#fff" stroke-width="2.5"/><path d="M50 0Q20 24 58 40T64 78T48 110" stroke="{B}" stroke-width="17" fill="none"/>')
    return ("0 0 70 110", f'<path d="M42 2L8 60H32L22 108L62 42H38L52 2Z" fill="{Y}" {W}/>')


def parts():
    """ばらばらの部品: 角・翼・足"""
    return ""


os_.FIG = {
    "ryu0": ("-4 2 196 112", ryu()), "ryu1": ("-4 2 196 112", ryu(True)), "ryu2": (VB, ryu(True, True)), "ryu3": (VB, ryu(True, True, True)),
    "ryu_all": (VB, ryu(True, True, True, True, True)), "ryu_e": (VB, ryu(True, False, True, True, True)), "ryu_w": (VB, ryu(True, True, True, False, False, "#C75A5A", c2="#8E3232")),
    "ryu_h": (VB, ryu(True, horn=True)), "ryu_f": ("-4 -8 210 130", ryu(True, feather=True)), "mush": (VB, ryu(True, leg=True, horn=True, c="#D9B25F", c2="#A47A2C")),
    "ryu_d": (VB, ryu(horn=True, leg=True, c="#A9764A")),
    "hebi": ("0 2 126 56", hebi()), "imori": ("0 4 126 64", imori()), "imori_u": ("0 4 126 64", imori(True)),
    "grid_h": grid(hebi, imori), "grid_i": grid(imori, hebi), "cells": cells(), "me_s": me(9), "me_l": me(18),
    "noise_h": noise(hebi(), True), "noise_c": noise(neko, False), "ago": ago(), "niji": niji(), "niji2": niji(True), "kage": kage(), "uchujin": uchujin(),
    "orochi": orochi(), "yama": yama(), "yama_f": yama(True), "river": kawa("river"), "inazuma": kawa("x"),
    "kuwa": ("0 0 96 92", f'<path d="M10 86L70 16" stroke="#fff" stroke-width="12" stroke-linecap="round"/><path d="M10 86L70 16" stroke="#B07B45" stroke-width="7.5" stroke-linecap="round"/><path d="M60 10L74 6Q90 30 86 62L66 58Q72 34 60 10Z" fill="{GY}" {W}/>'),
}
os_.MAPS = {"map_w": lambda p, n: os_.region(p, n, 20, 14, 142, (), (), (
    ("バビロン", 44, 32), ("エジプト", 31, 27), ("インド", 79, 22), ("メキシコ", -99, 19), ("北米", -92, 42), ("日本", 137, 36), ("中国", 108, 34), ("豪", 134, -25), ("南ア", 25, -29)))}

if __name__ == "__main__":
    os_.main()
