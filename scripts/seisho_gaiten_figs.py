"""No.187 聖書に入れてもらえなかった本の自作の絵。heikei_b_figs.py の道具(線の太さ・顔)を使う。
PYTHONPATH=. python scripts/seisho_gaiten_figs.py scripts/naze_seisho_gaiten_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。人は顔だけ。名前は区切り表の文字と矢印で付ける
色: 黄の本=聖書の4冊、赤い本=外された本、水色=集まりで読むこと"""
import importlib.util
import math
from pathlib import Path

sp = importlib.util.spec_from_file_location("heikei_b", Path(__file__).with_name("heikei_b_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, INK, K, LL, kao, BL, YE, PK = n.os_, n.INK, n.K, n.LL, n.kao, n.BL, n.YE, n.PK
V = {}
RED, WOOD = "#D9605F", "#B9773F"


def hon(x, y, c=YE, k=1.0, r=0, kazari=True):
    """閉じた本。x,y は真ん中。60×80"""
    s = (f'<path d="M-30 -40H24q6 0 6 6V40H-24q-6 0 -6 -6Z" fill="{c}" {K}/><path d="M-24 40q-6 -2 -6 -7t6 -7H30V40Z" fill="#FFF8E6" {K}/><path d="M-19 -40V26" {K} stroke-opacity=".45"/>'
         + ('<path d="M6 -24V12M-6 -12H18" stroke="#23262E" stroke-width="6" stroke-linecap="round" opacity=".7"/>' if kazari else ""))
    return f'<g transform="translate({x} {y}) rotate({r}) scale({k})">{s}</g>'


def hiraki(x, y, k=1.0, c=RED):
    """開いた本。幅120"""
    s = (f'<path d="M-64 -30H64V40H-64Z" fill="{c}" {K}/><path d="M0 -26Q-30 -44 -58 -34V30Q-30 20 0 36Q30 20 58 30V-34Q30 -44 0 -26Z" fill="#FFF8E6" {K}/><path d="M0 -26V36" {K}/>'
         + "".join(f'<path d="M{a} {b}h34" stroke="#9A8F7A" stroke-width="4" stroke-linecap="round"/>' for a in (-48, 14) for b in (-18, -4, 10)))
    return f'<g transform="translate({x} {y}) scale({k})">{s}</g>'


def honoo(x, y, k=1.0):
    return f'<g transform="translate({x} {y}) scale({k})"><path d="M0 -70Q10 -40 30 -22T34 26Q20 44 0 44T-34 26Q-44 0 -24 -22Q-20 -6 -10 -8Q-18 -40 0 -70Z" fill="#FF8A3C" {K}/><path d="M2 -24Q18 0 16 18T0 38T-16 18Q-14 4 -6 2Q-6 -12 2 -24Z" fill="{YE}"/></g>'


def tsubo(x, y, k=1.0, body="#C9784A"):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-34 -84H34L28 -62Q70 -40 66 10T28 84H-28Q-66 60 -66 10T-28 -62Z" fill="{body}" {K}/>'
            f'<path d="M-44 -98H44q6 14 -6 16H-38q-12 -2 -6 -16Z" fill="#E0A072" {K}/><path d="M-62 -6Q0 14 62 -6" fill="none" stroke="#8C4D2B" stroke-width="5"/></g>')


def tsubo_naka(x, y, k=1.0):
    """中が見えるつぼ"""
    return tsubo(x, y, k) + f'<g transform="translate({x} {y}) scale({k})"><path d="M-46 -20H46Q56 20 40 46T18 72H-18Q-34 62 -46 42T-46 -20Z" fill="#5A3220" {K}/></g>' + "".join(
        hon(x + a * k, y + b * k, RED, .5 * k, r, False) for a, b, r in ((-24, 8, -8), (4, 6, 5), (30, 10, 12), (-10, 46, 90), (18, 48, 84)))


def ie(x, y, k=1.0, c="#B5533C"):
    return f'<g transform="translate({x} {y}) scale({k})"><path d="M-32 -6H32V40H-32Z" fill="#F3E3C3" {K}/><path d="M-42 -4L0 -42L42 -4Z" fill="{c}" {K}/><path d="M-10 40V14H10V40Z" fill="{WOOD}" {K}/></g>'


def shirushi(t, c="#FFE45C"):
    return f'<path d="{t}" fill="none" stroke="{c}" stroke-width="5"/>'


V["seisho"] = ("-100 -125 200 250", f'<path d="M-80 -108H66q14 0 14 14V108H-66q-14 0 -14 -14Z" fill="#7A3B2E" {K}/><path d="M-66 108q-14 -4 -14 -18t14 -18H80V108Z" fill="#FFF3D6" {K}/><path d="M-58 82H78M-62 94H78" stroke="#C9B88E" stroke-width="3"/><path d="M-56 -108V70" {K} opacity=".5"/><path d="M10 -78V34M-24 -42H44" stroke="{YE}" stroke-width="13" stroke-linecap="round"/><path d="M-40 -92H64V56H-40Z" fill="none" stroke="{YE}" stroke-width="4"/>')
C4 = ("#FFE45C", "#FFD24A", "#FFE98A", "#FFC73C")
V["hon4"] = ("0 0 560 110", "".join(hon(70 + i * 140, 55, C4[i], 1.15) for i in range(4)))
V["hon4k"] = ("0 0 320 110", "".join(hon(44 + i * 77, 55, C4[i], 1.1) for i in range(4)))
V["hon1"] = ("-45 -52 90 104", hon(0, 0, YE, 1.1))
V["hon_aka"] = ("-45 -52 90 104", hon(0, 0, RED, 1.1, 0, False))
V["hon_soto"] = ("0 0 380 170", "".join(hon(x, y, c, 1, r, False) for x, y, r, c in ((56, 96, -14, RED), (134, 66, 9, "#C7727E"), (212, 104, -6, "#B65A74"), (286, 62, 13, RED), (336, 112, -10, "#C98A7A"))))

# 岩山のふもと。土の中のつぼ
ROCK = f'<path d="M420 128L470 40L520 62L560 14L640 46V130Z" fill="#C99A66" {K}/><path d="M486 82l16 20M560 50l-10 34M596 66l12 30" stroke="#8F6A40" stroke-width="5" stroke-linecap="round"/>'


def chisou(body, up=""):
    return (f'<rect x="2" y="2" width="636" height="316" rx="12" fill="#BFE6F5"/>{ROCK}<path d="M2 126Q160 116 320 126T638 126V306q0 12 -12 12H14q-12 0 -12 -12Z" fill="#D2A667"/><path d="M2 176Q200 166 380 180T638 174V306q0 12 -12 12H14q-12 0 -12 -12Z" fill="#B58045"/><path d="M2 252Q240 240 420 256T638 250V306q0 12 -12 12H14q-12 0 -12 -12Z" fill="#8F5F33"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.6}" fill="#7A5230"/>' for x, y, r in ((60, 214, 12), (130, 282, 10), (420, 216, 11), (540, 222, 14), (590, 284, 9), (206, 196, 8), (480, 290, 12)))
            + up + body + '<rect x="2" y="2" width="636" height="316" rx="12" fill="none" stroke="#fff" stroke-width="4"/>')


KUWA = LL("M176 20L252 104", "#C98A4B", 9) + f'<path d="M232 108L270 78L296 122L262 140Z" fill="#9AA3B2" {K}/>'
V["tsuchi"] = ("0 0 640 320", chisou(f'<path d="M222 120L256 190H392L352 118Z" fill="#6B4526" {K}/>' + tsubo(318, 222, .86), KUWA + kao(140, 72, "ko", .95)))
SHU = f'<path d="M30 126V70H150V126Z" fill="#F0DDB4" {K}/><path d="M66 70V38Q90 8 114 38V70Z" fill="#F0DDB4" {K}/><path d="M90 20V-2M80 6H100" {K}/><path d="M78 126V98Q90 84 102 98V126Z" fill="{WOOD}" {K}/><path d="M46 88v16M134 88v16" {K}/>'
V["tsuchi2"] = ("0 0 640 320", chisou(tsubo_naka(318, 222, .9), f'<g transform="translate(30 4)">{SHU}</g>'))

# かまど
V["kamado"] = ("0 0 420 300", f'<path d="M30 290V150Q30 40 150 40H200Q320 40 320 150V290Z" fill="#B98E63" {K}/><path d="M104 290V200Q104 140 175 140T246 200V290Z" fill="#3A2620" {K}/>' + honoo(175, 236, 1.15)
               + "".join(f'<path d="M{x} {y}h34M{x-2} {y+26}h34" stroke="#8F6A48" stroke-width="5"/>' for x, y in ((56, 96), (270, 110), (264, 190))) + f'<path d="M110 40Q112 6 175 6T240 40Z" fill="#6E7685" {K}/>'
               + "".join(LL(f"M{330+i*16} 286L{346+i*13} {226+i%3*10}", "#E6C45C", 6) for i in range(5)) + hon(370, 212, RED, .8, -18, False) + hon(214, 196, RED, .5, 30, False))

# 半分くらい重なる2つの輪
V["kasanari"] = ("0 0 460 250", f'<circle cx="165" cy="125" r="115" fill="{YE}" fill-opacity=".62" stroke="{YE}" stroke-width="6"/><circle cx="295" cy="125" r="115" fill="{RED}" fill-opacity=".62" stroke="{PK}" stroke-width="6"/>' + hon(100, 125, YE, .9) + hon(360, 125, RED, .9, 0, False))
V["tsubo"] = ("-80 -108 160 200", tsubo_naka(0, 0, 1))
V["chikyu"] = ("-105 -105 210 210", f'<circle r="98" fill="#4FA3D9" {K}/><path d="M-70 -60Q-30 -90 0 -70T-20 -24Q-46 -10 -50 20T-84 10Q-92 -30 -70 -60ZM20 -40Q56 -70 78 -40T84 30Q60 70 36 50T30 0T20 -40ZM-30 50Q0 40 6 66T-20 90Q-44 74 -30 50Z" fill="#7FC47F" {K}/>' + hon(0, 2, YE, .95))

# 祭壇。上に本物、下ににせもの
V["saidan"] = ("0 0 520 300", f'<path d="M70 130H450V156H70Z" fill="#E9D8AE" {K}/><path d="M100 156H420V290H100Z" fill="#D8C08A" {K}/><path d="M130 156H390V186L372 204L350 186L326 204L304 186L282 204L260 186L238 204L216 186L194 204L172 186L150 204L130 186Z" fill="#F7F1E2" {K}/>'
               + "".join(hon(150 + i * 73, 84, C4[i], 1.05) for i in range(4)) + "".join(hon(x, 252, RED, .8, r, False) for x, r in ((56, -24), (150, 90), (232, -14), (318, 84), (386, 10), (468, 28))))

# 4本の柱の教会と4つの風
KAZE = lambda x, y, r: f'<g transform="translate({x} {y}) rotate({r})">' + LL("M-52 -12H10q20 0 20 -16t-16 -14t-14 12", BL, 7) + LL("M-60 8H36", BL, 7) + LL("M-46 28H14q16 0 16 13t-14 11", BL, 7) + "</g>"
V["hashira"] = ("0 0 640 320", f'<path d="M170 110L320 26L470 110Z" fill="#F3E3C3" {K}/><path d="M178 110H462V134H178Z" fill="#E4CE9B" {K}/><path d="M166 274H474V298H166Z" fill="#E4CE9B" {K}/>'
                + "".join(f'<path d="M{x-20} 134H{x+20}V274H{x-20}Z" fill="{YE}" {K}/><path d="M{x-7} 146V262M{x+7} 146V262" stroke="#C9A23A" stroke-width="4"/>' for x in (212, 284, 356, 428))
                + KAZE(78, 80, 20) + KAZE(78, 246, -20) + f'<g transform="translate(640 0) scale(-1 1)">{KAZE(78, 80, 20)}{KAZE(78, 246, -20)}</g>')
V["cake"] = ("-90 -84 180 160", f'<ellipse cx="0" cy="58" rx="84" ry="14" fill="#E9EBF1" {K}/><path d="M-62 -8H62V52Q0 66 -62 52Z" fill="#FFF3D6" {K}/><path d="M-62 -8Q0 -24 62 -8V12q-12 16 -22 0q-12 16 -20 0q-12 16 -20 0q-12 16 -20 0q-12 16 -20 0q-8 12 -22 0Z" fill="#FFB3BE" {K}/>' + "".join(f'<path d="M{x-12} -18Q{x-10} -42 {x} -42T{x+12} -18Q{x} -10 {x-12} -18Z" fill="#E8404A" {K}/>' for x in (-34, 0, 34)))
V["mise"] = ("0 0 240 200", f'<path d="M24 70H216V190H24Z" fill="#F3E3C3" {K}/><path d="M10 34H230L240 78H0Z" fill="#FFB3BE" {K}/><path d="M58 34L48 78M106 34L102 78M154 34L158 78M200 34L212 78" stroke="#E8707F" stroke-width="12"/><path d="M44 104H138V160H44Z" fill="#BFE6F5" {K}/><path d="M158 104H198V190H158Z" fill="{WOOD}" {K}/><svg x="58" y="106" width="62" height="54" viewBox="-90 -84 180 160">{V["cake"][1]}</svg>')

# 減らす人・まとめる人・足す人
V["matome"] = ("0 0 340 130", "".join(hon(36 + i * 40, 40 + i % 2 * 46, C4[i], .62) for i in range(4)) + LL("M196 64H236M222 48L240 64L222 80", "#fff", 7) + hon(294, 64, "#FFC73C", 1.35))
V["tasu"] = ("0 0 340 130", "".join(hon(34 + i * 46, 64, C4[i], .72) for i in range(4)) + LL("M214 64H246M230 48V80", PK, 8) + hon(290, 50, RED, .8, 10, False) + hon(312, 84, "#C7727E", .8, -8, False))
V["saku"] = ("0 0 620 220", "".join(hon(163 + i * 98, 84, C4[i], 1.25) for i in range(4)) + "".join(f'<path d="M{x} 206V134L{x+15} 116L{x+30} 134V206Z" fill="#F3E3C3" {K}/>' for x in range(14, 590, 47))
             + '<path d="M8 160H612M8 188H612" stroke="#C98A4B" stroke-width="10" stroke-linecap="round"/>')

# 前に立って読む人と、聞く人たち
DAI = f'<path d="M-40 0H40L28 92H-28Z" fill="{WOOD}" {K}/>'
V["roudoku"] = ("0 0 720 300", f'<path d="M6 252H250V292H6Z" fill="#C7A06A" {K}/>' + kao(104, 76, "jiji", 1.15) + f'<path d="M44 160Q46 126 104 126T164 160V252H44Z" fill="#8FB7D9" {K}/>' + f'<g transform="translate(176 166)">{DAI}</g>' + hiraki(176, 138, .78, YE)
                + "".join(LL(d, BL, 8) for d in ("M250 70q20 30 0 60", "M276 50q34 50 0 100", "M302 30q48 70 0 140"))
                + "".join(f'<path d="M{x-44*k} 296Q{x-42*k} {y+44*k} {x} {y+44*k}T{x+44*k} 296Z" fill="{c}" {K}/>' + kao(x, y, w, k) for x, y, w, k, c in ((420, 150, "haha", .8, "#E6A57A"), (510, 142, "jiji", .8, "#A7C48A"), (600, 148, "yome", .8, "#D9A0B8"), (676, 156, "baba", .7, "#9DB4D6"), (372, 226, "ko", .76, "#F0C869"), (462, 224, "baba", .8, "#C4A6D8"), (556, 226, "ko", .76, "#8FC7C0"), (646, 226, "haha", .8, "#E0B56A"))))
# 本が写されて次の町へ
V["machi"] = ("0 0 760 210", "".join(ie(70 + i * 290, 92, .95) + ie(138 + i * 290, 108, 1.05, "#9C6B4A") + hon(104 + i * 290, 176, YE, .62) for i in range(3)) + "".join(LL(f"M{192+i*290} 110Q{238+i*290} 62 {286+i*290} 104M{266+i*290} 98L{288+i*290} 106L{290+i*290} 82", BL, 8) for i in range(2)))

# 雲まで頭が届く天使と、歩く十字架
def tenshi(x):
    return (f'<path d="M{x-26} 120Q{x-110} 90 {x-92} 210Q{x-50} 200 {x-24} 168ZM{x+26} 120Q{x+110} 90 {x+92} 210Q{x+50} 200 {x+24} 168Z" fill="#fff" {K}/><path d="M{x-28} 110H{x+28}L{x+52} 312H{x-52}Z" fill="#FFF3C4" {K}/><path d="M{x-10} 130L{x-16} 306M{x+12} 130L{x+18} 306" stroke="#DDBB66" stroke-width="4"/>' + kao(x, 74, "yome", .84) + f'<ellipse cx="{x}" cy="26" rx="34" ry="9" fill="none" stroke="{YE}" stroke-width="7"/>')
KUMO = lambda x, y, k: f'<path transform="translate({x} {y}) scale({k})" d="M-90 20Q-110 -14 -66 -18Q-54 -50 -14 -40Q20 -60 44 -26Q92 -28 90 20Z" fill="#fff" fill-opacity=".93" {K}/>'
V["juji"] = ("0 0 640 330", '<rect x="2" y="2" width="636" height="326" rx="12" fill="#3E5C9A"/><path d="M2 300Q320 280 638 300V316q0 12 -12 12H14q-12 0 -12 -12Z" fill="#7DAE6B"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#FFF3C4"/>' for x, y in ((40, 90), (330, 40), (400, 110), (520, 46), (600, 120), (470, 160)))
             + tenshi(120) + tenshi(270) + KUMO(64, 150, .6) + KUMO(196, 160, .62) + KUMO(330, 148, .6)
             + f'<g transform="translate(500 0)"><path d="M-17 110H17V160H66V194H17V282H-17V194H-66V160H-17Z" fill="#C98A4B" {K}/></g>' + LL("M424 214H392M430 246H384", "#fff", 6) + '' + '<rect x="2" y="2" width="636" height="326" rx="12" fill="none" stroke="#fff" stroke-width="4"/>')

# 3段のふるい。だんだん本が止まっていく
def furui(aka, ki, ue=()):
    s = ""
    for i, c in enumerate((BL, "#9BD98A", "#FFB45C")):
        y = 84 + i * 88
        s += f'<path d="M36 {y}H324V{y+30}H36Z" fill="{WOOD}" {K}/><path d="M44 {y+30}H316" stroke="{c}" stroke-width="9" stroke-dasharray="14 9"/>'
    for i, xs in enumerate(aka):
        s += "".join(hon(x, 84 + i * 88 - 22, RED, .58, r, False) for x, r in xs)
    return s + "".join(hon(x, y, YE, .58) for x, y in ki) + "".join(hon(x, y, RED, .58, r, False) for x, y, r in ue)


A1, A2, A3 = [(92, -8), (150, 84), (262, 10)], [(110, 8), (238, -12)], [(250, 86)]
V["furui0"] = ("0 0 360 360", furui(((), (), ()), [(78, 50), (150, 46), (220, 50), (290, 46)], ((114, 30, -8), (186, 28, 8), (256, 30, -6))) + '<path d="M0 0H360V360H0Z" fill="none"/>')
V["furui1"] = ("0 0 360 360", furui((A1, (), ()), [(90, 150), (150, 146), (210, 150), (270, 146)]))
V["furui2"] = ("0 0 360 360", furui((A1, A2, ()), [(82, 238), (138, 234), (202, 238), (264, 234)]))
V["furui3"] = ("0 0 360 360", furui((A1, A2, A3), [(84, 330), (148, 330), (212, 330), (276, 330)]))

NOTE = lambda x, y, r, c, k=1.0: f'<g transform="translate({x} {y}) rotate({r}) scale({k})"><path d="M-42 -54H42V54H-42Z" fill="{c}" {K}/><path d="M-42 -40h-10M-42 -14h-10M-42 12h-10M-42 38h-10" {K}/><path d="M-26 -34H28V-8H-26Z" fill="#fff" {K}/><path d="M-10 32a18 18 0 1 1 20 0Z" fill="#fff" {K}/></g>'
V["recipe"] = ("0 0 400 150", NOTE(64, 76, -6, "#F2B35E") + NOTE(156, 78, 4, "#E88C7A") + NOTE(248, 76, -3, "#8CC1E0") + NOTE(340, 78, 6, "#A6CF8E"))

# 本文に名前がない
V["namae"] = ("-70 -52 140 104", hiraki(0, 0, 1.05, YE) + f'<path d="M-50 -30H-10V-16H-50Z" fill="none" stroke="#E8404A" stroke-width="4" stroke-dasharray="7 5"/>')

V["namae2"] = ("-70 -52 140 104", hiraki(0, 0, 1.05))
# 傷んで消えていく本
V["kuzure"] = ("0 0 320 110", "".join(f'<g opacity="{o}">{hon(44 + i * 77, 55, RED, 1.1, 0, False)}</g>' for i, o in enumerate((1, .62, .34, .14))))

# 本棚。上=認める、真ん中=意見が分かれる、下=外す
V["tana"] = ("0 0 520 340", f'<path d="M10 8H510V332H10Z" fill="#7A4E2C" {K}/>' + "".join(f'<path d="M26 {y}H494V{y+92}H26Z" fill="#4A2E1B"/><path d="M14 {y+92}H506V{y+104}H14Z" fill="{WOOD}" {K}/>' for y in (20, 126, 232 - 6))
             + "".join(hon(94 + i * 64, 76, C4[i], .84) for i in range(4)) + "".join(hon(x, 182, "#EFEFEF", .84, 0, False) for x in (94, 158, 222, 286)) + "".join(hon(x, 282, RED, .84, 0, False) for x in (94, 158, 222)))

# 役人に差し出す本と、隠す本
V["kakusu"] = ("0 0 640 300", f'<path d="M0 176H300V196H0Z" fill="{WOOD}" {K}/><path d="M70 196H230V288H70Z" fill="#3A2620" {K}/>' + "".join(hon(x, 246, YE, .8) for x in (112, 168)) + f'<path d="M64 196L40 130H206L230 176Z" fill="#D2A667" {K}/><circle cx="128" cy="152" r="7" fill="none" {K}/>'
               + kao(276, 110, "jiji", .9) + LL("M330 160H404M384 140L408 160L384 180", "#fff", 8) + hon(366, 110, RED, .72, 8, False) + f'<path d="M440 270H620L598 296H462Z" fill="#6E7685" {K}/>' + honoo(530, 222, 1.5) + hon(498, 178, RED, .6, -20, False) + hon(566, 184, RED, .6, 24, False))
V["moeru"] = ("-80 -100 160 180", honoo(-30, -6, 1.0) + honoo(34, -2, .95) + hon(0, 10, RED, 1.35, 0, False) + honoo(-22, 46, .55) + honoo(24, 46, .6))
V["yama50"] = ("0 0 360 170", "".join(hon(36 + i * 48, 120 - j * 42 + 8, "#FFD24A" if (i + j) % 2 else YE, .58, 0) for j in range(3) for i in range(7 - j)))

# 27の文書
V["b27"] = ("0 0 560 210", "".join(hon(36 + i % 9 * 61, 36 + i // 9 * 69, YE if i < 4 else "#F4F4F4", .7, 0, i < 4) for i in range(27)))
# 手紙の巻物
V["tegami"] = ("0 0 300 190", f'<path d="M36 22H264V168H36Z" fill="#F7E7BE" {K}/><path d="M22 10H278q12 12 0 24H22q-12 -12 0 -24ZM22 156H278q12 12 0 24H22q-12 -12 0 -24Z" fill="#E4C98A" {K}/>' + "".join(f'<path d="M{x} {y}h54" stroke="#8A6F3E" stroke-width="5" stroke-linecap="round"/>' for x in (54, 124, 194) for y in (54, 74, 94, 114, 134)))


def jougi(w, c, n):
    return f'<path d="M4 10H{w}V74H4Z" fill="{c}" {K}/>' + "".join(f'<path d="M{4+(w-4)*i/n:.1f} 10V{44 if i % 5 == 0 else 30}" {K} stroke-width="3"/>' for i in range(1, n))


V["jougi"] = ("0 0 608 84", jougi(600, YE, 27))
V["jougi22"] = ("0 0 608 84", f'<path d="M4 10H600V74H4Z" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 8"/>' + jougi(490, BL, 22))
V["jougi_e"] = ("0 0 720 84", jougi(600, "#9BD98A", 27) + f'<path d="M604 10H712V74H604Z" fill="#FFB45C" {K}/>')

# 会議の机を囲む人と、歌う子ども
V["kaigi"] = ("0 0 260 160", kao(56, 58, "jiji", .8) + kao(130, 46, "jiji", .8) + kao(204, 58, "jiji", .8) + f'<path d="M20 92H240L256 150H4Z" fill="{WOOD}" {K}/><path d="M94 104H164L170 132H88Z" fill="#FFF8E6" {K}/><path d="M104 114h50M102 123h54" stroke="#8A6F3E" stroke-width="4"/>')
ONPU = lambda x, y, c: LL(f"M{x} {y}V{y-38}q12 4 18 16", c, 5) + f'<ellipse cx="{x-7}" cy="{y}" rx="10" ry="8" fill="{c}" {K}/>'
V["uta"] = ("0 0 300 190", ONPU(60, 54, YE) + ONPU(150, 42, BL) + ONPU(238, 56, YE) + "".join(f'<path d="M{x-44} 186Q{x-40} 150 {x} 150T{x+44} 186Z" fill="{c}" {K}/>' + kao(x, 118, w, .92) + f'<ellipse cx="{x}" cy="137" rx="8" ry="7" fill="#C8574B" {K} stroke-width="3"/>' for x, w, c in ((56, "ko", "#33415E"), (150, "yome", "#33415E"), (244, "ko", "#33415E"))))

# 草むら → 道 → 地図
EKI = f'<g transform="translate(560 86)"><path d="M-62 -16H62V44H-62Z" fill="#F3E3C3" {K}/><path d="M-76 -14L-48 -50H48L76 -14Z" fill="#C8574B" {K}/><path d="M-14 44V8H14V44Z" fill="#5E7FA8" {K}/><path d="M-46 4h18v16h-18ZM28 4h18v16h-18Z" fill="#BFE6F5" {K}/><circle cx="0" cy="-30" r="12" fill="#fff" {K}/><path d="M0 -37V-30H6" {K} stroke-width="3"/></g>'
IE2 = ie(74, 222, 1.25, "#4F7CA8")
KUSA = lambda pts: "".join(f'<path d="M{x-9} {y}Q{x-9} {y-16} {x-15} {y-24}M{x} {y}V{y-30}M{x+9} {y}Q{x+9} {y-16} {x+15} {y-24}" fill="none" stroke="#2F7A3A" stroke-width="6" stroke-linecap="round"/>' for x, y in pts)
PT = [(x + (y // 40 % 2) * 26, y) for y in range(150, 320, 40) for x in range(150, 640, 56)]
MICHI = "M128 262Q240 268 320 212T528 138"


def nohara(michi=False, extra=""):
    pts = [p for p in PT if not (p[0] > 470 and p[1] < 160)]
    if michi:
        pts = [(x, y) for x, y in pts if min(abs(y - 14 - b) + abs(x - a) * .5 for a, b in ((128, 262), (190, 262), (240, 252), (290, 232), (330, 208), (380, 182), (440, 160), (500, 144))) > 34]
    return ('<rect x="2" y="2" width="676" height="316" rx="12" fill="#BFE6F5"/><path d="M2 110Q340 84 678 110V306q0 12 -12 12H14q-12 0 -12 -12Z" fill="#8CCB6E"/>'
            + (f'<path d="{MICHI}" fill="none" stroke="#9A7440" stroke-width="44" stroke-linecap="round"/><path d="{MICHI}" fill="none" stroke="#E3C48A" stroke-width="34" stroke-linecap="round"/>' if michi else "") + KUSA(pts) + EKI + IE2 + extra + '<rect x="2" y="2" width="676" height="316" rx="12" fill="none" stroke="#fff" stroke-width="4"/>')


V["kusa0"] = ("0 0 680 320", nohara())
V["kusa1"] = ("0 0 680 320", nohara(True))
HITO = kao(200, 246, "haha", .5) + kao(262, 232, "jiji", .5) + kao(322, 196, "ko", .48) + kao(382, 168, "yome", .5) + kao(440, 146, "baba", .48)
V["kusa2"] = ("0 0 680 320", nohara(True, HITO))
FEN = lambda d, xs: "".join(f'<path d="M{x-6} {y}V{y-34}L{x} {y-42}L{x+6} {y-34}V{y}Z" fill="#fff" {K} stroke-width="3"/>' for x, y in xs) + f'<path d="{d}" fill="none" stroke="#C98A4B" stroke-width="6"/>'
V["kusa3"] = ("0 0 680 320", nohara(True, FEN("M232 300Q300 284 352 250T500 192", ((232, 308), (266, 300), (300, 290), (332, 274), (364, 256), (398, 240), (434, 226), (470, 214), (504, 204))) + HITO))
V["chizu"] = ("0 0 420 260", f'<path d="M10 30L140 10L280 30L410 10V230L280 250L140 230L10 250Z" fill="#FFF8E6" {K}/><path d="M140 10V230M280 30V250" stroke="#D8C8A0" stroke-width="5"/><path d="M62 200Q160 206 220 150T346 80" fill="none" stroke="{RED}" stroke-width="11" stroke-dasharray="20 13" stroke-linecap="round"/>' + ie(62, 176, .62, "#4F7CA8") + f'<svg x="302" y="36" width="92" height="66" viewBox="480 30 160 105">{EKI}</svg>')

# 図のかわりの小さい絵
V["senbei"] = ("0 0 420 150", hon(60, 76, "#FF8FA3", 1.55, 0, False) + f'<path d="M40 52q20 -22 40 0q-20 14 -40 0Z" fill="#E8404A" {K}/>' + f'<circle cx="210" cy="82" r="52" fill="#D98A3D" {K}/><path d="M180 50Q212 32 244 52L236 112Q210 124 186 112Z" fill="#2C4A35" {K}/><circle cx="174" cy="88" r="4" fill="#fff"/><circle cx="246" cy="92" r="4" fill="#fff"/>'
               + f'<path d="M292 118H410V134H292Z" fill="#8FB7D9" {K}/><path d="M300 118q-4 -28 26 -28t26 28Z" fill="#fff" {K}/>' + kao(326, 78, "ko", .56) + f'<path d="M346 118Q352 76 380 80T408 118Z" fill="#F29BB0" {K}/>')


# ---- 地図(海岸線は Natural Earth) ----
def geo(ext, size, extra):
    import cartopy.io.shapereader as sh
    from shapely.geometry import box
    w, e, so, no = ext
    k = math.cos(math.radians((so + no) / 2))
    H = size * (no - so) / ((e - w) * k)
    px = lambda lo, la: (round((lo - w) / (e - w) * size, 1), round((no - la) / (no - so) * H, 1))
    s = f'<rect width="{size}" height="{H:.1f}" rx="10" fill="#2E6FA3"/>'
    for r in sh.Reader(sh.natural_earth("50m", "physical", "land")).geometries():
        i = r.intersection(box(w, so, e, no))
        for p in getattr(i, "geoms", [i]):
            if p.is_empty or p.geom_type != "Polygon":
                continue
            s += '<path fill-rule="evenodd" d="' + "".join("M" + "L".join("%s %s" % px(*c[:2]) for c in ring.coords) + "Z" for ring in [p.exterior, *p.interiors]) + f'" fill="#E6D6A4" stroke="{INK}" stroke-width="2"/>'
    return f"0 0 {size} {H:.0f}", s + extra(px) + f'<rect x="2" y="2" width="{size-4}" height="{H-4:.0f}" rx="10" fill="none" stroke="#fff" stroke-width="4"/>'


def pin(p, c="#E8404A", k=1.0):
    return f'<path transform="translate({p[0]} {p[1]}) scale({k})" d="M0 0Q-20 -24 -20 -38A20 20 0 1 1 20 -38Q20 -24 0 0Z" fill="{c}" {K}/><circle cx="{p[0]}" cy="{p[1]-38*k}" r="{7*k}" fill="#fff"/>'


def nile(px):
    return '<path d="M' + "L".join("%s %s" % px(*c) for c in ((32.9, 22), (32.6, 23), (32.9, 24.1), (32.5, 25.4), (32.7, 25.9), (32.2, 26.1), (31.5, 26.6), (30.9, 27.6), (30.8, 28.5), (31.2, 29.5), (31.25, 30.1), (30.4, 31.4))) + '" fill="none" stroke="#3E8CC7" stroke-width="8" stroke-linejoin="round"/>' + '<path d="M' + "L".join("%s %s" % px(*c) for c in ((31.25, 30.1), (31.8, 31.4))) + '" fill="none" stroke="#3E8CC7" stroke-width="6"/>'


MED = (-3, 42, 28, 48)
V["map_egypt"] = geo((27, 37, 23, 32.2), 420, lambda px: nile(px) + pin(px(32.24, 26.05)))
V["map_nicaea"] = geo((10, 42, 29, 46), 620, lambda px: pin(px(29.72, 40.43)) + pin(px(12.5, 41.9), "#fff", .7))
V["map_lyon"] = geo((-5, 20, 36, 52), 460, lambda px: pin(px(4.84, 45.76)))
V["map_rhossos"] = geo((24, 42, 30, 43), 480, lambda px: pin(px(35.9, 36.35)))
V["map_3"] = geo((5, 42, 27, 46), 620, lambda px: pin(px(12.5, 41.9), YE) + pin(px(29.9, 31.2), YE) + pin(px(36.2, 36.2), YE))

os_.FIG = V
os_.RITTAI = False

if __name__ == "__main__":
    os_.main()
