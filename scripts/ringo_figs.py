"""No.120 禁断の果実の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/ringo_figs.py scripts/naze_ringo_scenes.txt <作業フォルダ>
決まり: 同じ線の太さ・同じ色。薄赤=リンゴ、緑=イチジク(実は赤むらさき)、紫=ブドウ、黄=言葉。棒人間・影は使わない。人は顔だけ。
地図の形は scripts/ringo_map.json(Natural Earth を world-atlas 50m から取り出した物)"""
import importlib.util
import json
from pathlib import Path


def load(name, f):
    sp = importlib.util.spec_from_file_location(name, Path(__file__).with_name(f))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


hb, ze = load("heikei_b", "heikei_b_figs.py"), load("zukai_e", "zukai_e.py")
os_, INK, K, LL, kao, ic = hb.os_, hb.INK, hb.K, hb.LL, hb.kao, ze.ic
MAP = json.load(open(Path(__file__).with_name("ringo_map.json")))
YE, PK, BL, RED, GN, LG, WOOD, CREAM = "#FFE45C", "#FF8082", "#7FD4F5", "#E5484D", "#5BAF6A", "#8FD18B", "#9A6238", "#FFF3D9"
V = {}


def P(d, c, e=""):
    return f'<path d="{d}" fill="{c}" {K} {e}/>'


def F(d, c, e=""):
    return f'<path d="{d}" fill="{c}" {e}/>'


def L(d, c=INK, w=4, e=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'


def C(x, y, r, c, line=True):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {K if line else ""}/>'


def g(s, x, y, k=1, rot=0):
    """100×100 の絵の真ん中を (x, y) に置く"""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k}) translate(-50 -50)">{s}</g>'


LEAF = lambda x, y, k=1, r=0, c=GN: f'<g transform="translate({x} {y}) rotate({r}) scale({k})">' + P("M0 0Q14 -24 44 -20Q36 8 0 0Z", c) + L("M6 -3L30 -14", INK, 3) + "</g>"

# ---- 果物(100×100) ----
APPLE = P("M50 26Q62 14 80 20Q98 30 94 56Q88 90 64 94Q56 96 50 92Q44 96 36 94Q12 90 6 56Q2 30 20 20Q38 14 50 26Z", RED) + F("M18 36Q24 26 34 28Q24 36 22 52Q14 48 18 36Z", "#FFB3A8") + L("M50 28Q50 12 56 4", WOOD, 7) + LEAF(54, 16, .9)
FIG = P("M50 6Q58 6 58 20Q62 34 78 48Q94 64 86 80Q76 96 50 96Q24 96 14 80Q6 64 22 48Q38 34 42 20Q42 6 50 6Z", "#8C4A7E") + F("M30 52Q40 42 44 32Q44 48 36 62Q30 70 26 66Q24 58 30 52Z", "#C98BB8") + L("M50 30V60M62 38Q70 54 68 72", "#6B3460", 4) + P("M42 8H58L56 18H44Z", LG) + C(50, 92, 5, "#F3C6A0")
_g = ((30, 34), (50, 32), (70, 34), (40, 50), (60, 50), (30, 50), (70, 50), (36, 66), (64, 66), (50, 66), (44, 80), (57, 80), (50, 92))
GRAPE = L("M50 24V6", WOOD, 7) + "".join(C(x, y, 11, "#8E63C7") + C(x - 3, y - 4, 3, "#D9C2F5", False) for x, y in _g) + P("M50 16Q30 -2 14 12Q22 18 18 28Q36 32 50 16Z", GN) + P("M50 16Q70 -2 86 12Q78 18 82 28Q64 32 50 16Z", LG)
CITRON = P("M50 8Q58 10 62 20Q86 28 88 54Q88 82 62 90L50 98L38 90Q12 82 12 54Q14 28 38 20Q42 10 50 8Z", "#FFD93B") + "".join(C(x, y, 5, "#E8B51F", False) for x, y in ((30, 44), (46, 34), (66, 40), (76, 56), (54, 54), (34, 62), (60, 72), (44, 78), (24, 56))) + F("M24 42Q30 32 38 32Q30 42 28 52Z", "#FFF6B8") + LEAF(50, 12, .9)
BANANA = P("M28 6L38 4Q40 14 40 20Q46 62 94 70Q98 80 88 84Q34 98 20 46Q16 28 28 16Z", "#FFD93B") + L("M32 22Q36 66 84 78", "#D9A72E", 4) + F("M28 6L38 4L39 13L28 15Z", "#6B4A2B") + F("M94 70Q98 80 88 84L84 76Z", "#6B4A2B")
ZAKURO = P("M36 20L32 4L44 12L50 2L56 12L68 4L64 20Q92 28 92 58Q90 94 50 96Q10 94 8 58Q8 28 36 20Z", "#D9483B") + P("M50 36Q72 40 74 60Q68 80 50 84Q32 80 26 60Q28 40 50 36Z", "#FFE0C2") + "".join(C(x, y, 7, "#C2203A") for x, y in ((40, 52), (54, 48), (64, 58), (46, 64), (58, 70), (36, 64)))
OLIVE = L("M10 20Q50 2 92 18", "#7B6A3A", 6) + "".join(LEAF(x, y, .8, r, "#7FA36B") for x, y, r in ((30, 14, -20), (62, 10, -10), (78, 16, 40))) + "".join(P(f"M{x} {y-24}Q{x+20} {y-22} {x+20} {y}Q{x+18} {y+26} {x} {y+26}Q{x-18} {y+26} {x-20} {y}Q{x-20} {y-22} {x} {y-24}Z", "#93A85C") + F(f"M{x-10} {y-8}Q{x-6} {y-18} {x} {y-16}Q{x-8} {y-4} {x-8} {y+8}Z", "#DDE8B4") for x, y in ((30, 52), (70, 62)))
NASHI = P("M50 16Q66 18 66 38Q86 50 86 72Q82 96 50 96Q18 96 14 72Q14 50 34 38Q34 18 50 16Z", "#C9D65A") + F("M28 62Q32 52 40 48Q36 62 34 76Q26 74 28 62Z", "#F2F7B5") + L("M50 18Q50 8 56 2", WOOD, 7) + LEAF(54, 12, .8)
WHEAT = L("M50 100V30", "#C98F2E", 6) + "".join(P(f"M50 {y}Q{50+s*6} {y-20} {50+s*26} {y-22}Q{50+s*28} {y-4} 50 {y}Z", "#F2B93B") for y in (76, 58, 40) for s in (-1, 1)) + P("M50 26Q36 14 50 -2Q64 14 50 26Z", "#F2B93B")
MI = P("M50 18Q88 20 90 56Q88 94 50 96Q12 94 10 56Q12 20 50 18Z", "#E9EBF1") + L("M50 20Q50 10 56 4", WOOD, 7) + LEAF(54, 14, .9) + f'<text x="50" y="76" font-size="50" font-weight="900" font-family="Noto Sans JP,sans-serif" text-anchor="middle" fill="{INK}">？</text>'
for k, s in dict(ringo=APPLE, fig=FIG, grape=GRAPE, citron=CITRON, banana=BANANA, zakuro=ZAKURO, olive=OLIVE, nashi=NASHI, wheat=WHEAT, mi=MI).items():
    V[k] = ("-6 -14 116 116", s)

# ---- 木 ----
def tree(w=420, c=GN, c2=LG, trunk=WOOD):
    """420×470 の木(葉のかたまり+幹)"""
    s = P("M186 290Q196 400 160 464H264Q226 400 236 290Z", trunk) + P("M214 300L120 236L130 226L214 262L300 220L308 232L232 300Z", trunk)
    s += P("M210 12Q282 6 306 58Q374 60 384 124Q424 164 394 220Q384 282 318 284Q268 322 210 300Q152 322 102 284Q36 282 26 220Q-4 164 36 124Q46 60 114 58Q138 6 210 12Z", c)
    return s + F("M90 110Q110 72 156 78Q120 104 112 150Q76 150 90 110ZM250 60Q296 64 312 104Q280 92 244 98ZM300 170Q350 170 360 214Q326 200 292 210Z", c2, 'opacity=".55"')


V["ki"] = ("0 0 420 472", tree())
V["ringoki"] = ("0 0 420 472", tree() + "".join(g(APPLE, x, y, .6) for x, y in ((90, 180), (160, 110), (262, 90), (330, 170), (214, 200), (280, 250), (130, 250))))
V["waruki"] = ("0 0 420 472", tree(c="#7C5AA6", c2="#A98AD0", trunk="#5E4630") + L("M128 128L176 150M294 128L246 150", "#FFE45C", 12) + C(156, 176, 15, YE) + C(266, 176, 15, YE) + L("M140 236Q176 204 210 236Q246 268 282 232", "#FFE45C", 12))


def hebi(d, hx, hy, r=0):
    """幹に巻いたヘビ"""
    return L(d, INK, 26) + L(d, "#F2A23A", 18) + f'<g transform="translate({hx} {hy}) rotate({r})">' + P("M-18 -14Q10 -24 28 -6Q32 6 18 14Q-4 20 -18 12Z", "#F2A23A") + C(8, -4, 4, INK, False) + L("M28 4L42 8M36 6L42 0", RED, 3) + "</g>"


V["sono"] = ("0 0 760 472", F("M4 400Q190 350 380 396T756 392V458Q756 470 744 470H16Q4 470 4 458Z", "#6FBF73", K) + g(tree(w=420), 0, 0, 1).replace("translate(0 0) rotate(0) scale(1) translate(-50 -50)", "translate(170 0)")
             + "".join(f'<g transform="translate({x} 190) scale(.5)">{tree(c="#4E9C66")}</g>' for x in (0, 548))
             + "".join(g(MI, x, y, .5) for x, y in ((262, 180), (332, 110), (432, 92), (500, 176), (386, 206)))
             + "".join(g(s, x, y, .3) for s, x, y in ((CITRON, 60, 250), (GRAPE, 130, 268), (ZAKURO, 606, 250), (NASHI, 690, 262)))
             + hebi("M346 440Q420 430 424 400Q410 380 360 384Q334 372 352 350Q420 344 424 322", 440, 312, -8))
# 果物だけ並ぶ(名札の下に置く小さい集まり)


# ---- イチジクの葉と、はずかしがる2人 ----
FLEAF = P("M50 98Q46 84 48 74Q26 92 10 78Q22 68 24 58Q2 56 4 38Q20 42 32 34Q20 20 30 8Q42 12 50 24Q58 12 70 8Q80 20 68 34Q80 42 96 38Q98 56 76 58Q78 68 90 78Q74 92 52 74Q54 84 54 98Z", GN) + L("M50 74V30M50 62L24 46M50 62L76 46M50 74L26 76M50 74L74 76", "#2F7A45", 4)
V["ha"] = ("0 0 480 420", P("M20 420Q24 236 120 222Q216 236 220 420Z", "#F0CDA8") + P("M260 420Q264 236 360 222Q456 236 460 420Z", "#FFE3C8") + kao(120, 130, "jiji", 2.0).replace("#E9EBF1", "#5A4030") + kao(360, 130, "haha", 2.0) + g(FLEAF, 120, 340, 1.55) + g(FLEAF, 360, 340, 1.55, 8))
V["fleaf"] = ("0 0 100 100", FLEAF)

# ---- 地図 ----
W, H, M = MAP["tabi"]["W"], MAP["tabi"]["H"], MAP["tabi"]["c"]
LINE = 'stroke="#fff" stroke-width="2.5" stroke-linejoin="round"'


def chizu(m, w, h, col, cid):
    s = f'<clipPath id="{cid}"><rect x="2" y="2" width="{w-4}" height="{h-4}" rx="18"/></clipPath><g clip-path="url(#{cid})"><rect width="{w}" height="{h}" fill="#3E7FB0"/>'
    s += "".join(f'<path d="{d}" fill="{col.get(n, "#8E9AA8")}" {LINE}/>' for n, d in sorted(m.items(), key=lambda t: t[0] in col))
    return s + f'</g><rect x="2" y="2" width="{w-4}" height="{h-4}" rx="18" fill="none" stroke="#fff" stroke-width="4"/>'


st = MAP["st"]
route = [st[k] for k in ("hervaux", "amiens", "denis", "vezelay", "vigne", "beaucaire", "ita")]
V["tabi"] = (f"0 0 {W} {H}", chizu(M, W, H, {"France": "#F3D9A0", "Italy": "#CBB98E"}, "ca") + L("M" + "L".join(f"{x} {y}" for x, y in route), INK, 12) + L("M" + "L".join(f"{x} {y}" for x, y in route), YE, 7, 'stroke-dasharray="1 15"')
             + "".join(C(x, y, 13, "#fff") for x, y in route[:-1]))
V["fr"] = (f"0 0 {MAP['fr']['W']} {MAP['fr']['H']}", f'<path d="{MAP["fr"]["d"]}" fill="{BL}" {K}/>' + g(APPLE, 262, 190, 1.9))
k = MAP["kuni"]
V["kuni"] = (f"0 0 {k['W']} {k['H']}", chizu(k["c"], k["W"], k["H"], {"France": "#E8787A", "United Kingdom": "#E8787A", "Germany": "#E8787A", "Italy": "#5BAF6A"}, "cb"))


# ---- 本 ----
def hon(l="", r=""):
    s = P("M6 40Q90 14 200 44Q310 14 394 40V268Q310 244 200 272Q90 244 6 268Z", "#8A4B2E") + P("M20 32Q104 10 200 40V260Q104 232 20 256Z", "#FFF8E6") + P("M380 32Q296 10 200 40V260Q296 232 380 256Z", "#FFF8E6")
    return s + l + r


gyo = lambda x0, x1, ys, d: "".join(L(f"M{x0} {y}Q{(x0+x1)/2} {y-9} {x1} {y+d}", "#B8A98A", 5) for y in ys)
V["hon"] = ("0 0 400 280", hon(P("M40 56H88V104H40Z", "#C9483B") + L("M50 92L64 64L78 92M56 82H72", YE, 6) + gyo(104, 178, (64, 84, 104), 5) + gyo(42, 178, (128, 150, 172, 194, 216), 8), gyo(222, 360, (70, 92, 114, 136, 158, 180, 202, 222), -4)))
# 本文は木の実、横の絵はリンゴ
V["seisho"] = ("0 0 400 280", hon(gyo(42, 178, (64, 84, 104, 126, 148, 170, 192, 214), 8), P("M222 60Q290 42 360 54V230Q290 218 222 232Z", "#CDEBF7") + f'<g transform="translate(232 62) scale(.28 .33)">{tree()}</g>' + "".join(g(APPLE, x, y, .3) for x, y in ((262, 108), (290, 92), (318, 112), (284, 134), (310, 142)))))

# ---- 4世紀の石の棺 ----
def hori(x, who, k):
    s = kao(x, 92, who, k)
    return s + P(f"M{x-34} 196Q{x-32} 138 {x} 134Q{x+32} 138 {x+34} 196Z", "#F1E6D2")


_ST = "#D9CBB0"
V["kan"] = ("0 0 640 260", P("M8 40L40 6H600L632 40V58H8Z", "#E9DEC8") + P("M20 58H620V236H20Z", _ST) + P("M8 228H632V254H8Z", "#E9DEC8")
            + "".join(P(f"M{x} 58h22v170h-22Z", "#F1E6D2") + P(f"M{x-5} 56h32v14h-32Z", "#E9DEC8") for x in (36, 176, 442, 582))
            + f'<g transform="translate(232 62) scale(.42 .35)">{tree(c="#A9C08F", c2="#CBDAB6", trunk="#BFA985")}</g>' + "".join(g(FIG, x, y, .34) for x, y in ((268, 110), (300, 92), (338, 88), (370, 112), (318, 128)))
            + (hori(120, "jiji", .8) + hori(520, "haha", .8)).replace("#E9EBF1", "#F7EFE0").replace("#6B4430", "#CDB994").replace("#FFE3C8", "#F7EFE0"))

# ---- 悪のしるし・席・表彰台 ----
V["aku"] = ("0 0 200 200", P("M30 60Q20 10 54 4Q52 30 74 38H126Q148 30 146 4Q180 10 170 60Q196 90 186 132Q166 192 100 194Q34 192 14 132Q4 90 30 60Z", "#8E63C7") + L("M46 84L84 102M154 84L116 102", INK, 9) + C(70, 116, 11, YE) + C(130, 116, 11, YE) + P("M58 146Q100 168 142 146Q130 180 100 180T58 146Z", "#FFF8E6"))
V["dai"] = ("0 0 600 250", P("M10 120H200V246H10Z", "#8FD18B") + P("M400 120H590V246H400Z", "#B79BE0") + P("M196 40H404V246H196Z", "#FF9C9E") + "".join(f'<text x="{x}" y="{y}" font-size="{f}" font-weight="900" font-family="Noto Sans JP,sans-serif" text-anchor="middle" fill="{INK}">{t}</text>' for x, y, f, t in ((300, 170, 96, "1"),)))


def isu(more=""):
    return P("M70 20Q150 -14 230 20V190H70Z", "#D9483B") + P("M90 40Q150 14 210 40V180H90Z", "#F0706B") + P("M50 180H250V226H50Z", "#D9483B") + P("M58 226H84V330H58ZM216 226H242V330H216Z", WOOD) + P("M40 150Q40 134 56 134H72V190H40ZM260 150Q260 134 244 134H228V190H260Z", WOOD) + more


FACE = C(36, 56, 5, INK, False) + C(64, 56, 5, INK, False) + L("M40 70Q50 80 60 70", INK, 5)
V["isu"] = ("30 0 240 334", isu(f'<text x="150" y="146" font-size="120" font-weight="900" font-family="Noto Sans JP,sans-serif" text-anchor="middle" fill="{YE}" stroke="{INK}" stroke-width="5" paint-order="stroke">？</text>'))
V["isu2"] = ("30 0 240 334", isu(g(APPLE + FACE, 150, 116, 1.5)))

# ---- 600点の絵 ----
def gaku(x, y, w, h, s, c="#D9A72E"):
    return P(f"M{x} {y}h{w}v{h}h{-w}Z", c) + P(f"M{x+8} {y+8}h{w-16}v{h-16}h{-w+16}Z", "#CDEBF7") + f'<g transform="translate({x+w/2-21} {y+10}) scale(.1 {(h-20)/472:.3f})">{tree()}</g>' + g(s, x + 19, y + h - 21, .2) + g(s, x + w - 19, y + h - 21, .2)


_f = [FIG, GRAPE, APPLE, FIG, GRAPE, CITRON, APPLE, FIG, ZAKURO, GRAPE, APPLE, FIG, APPLE, GRAPE, FIG, APPLE, OLIVE, GRAPE, FIG, APPLE, GRAPE, FIG, APPLE, ZAKURO, FIG, GRAPE, APPLE, FIG]
V["e600"] = ("0 0 776 440", "".join(gaku(4 + i % 7 * 110, 4 + i // 7 * 110, 102, 102, s, ("#D9A72E", "#B5733A")[(i + i // 7) % 2]) for i, s in enumerate(_f)))

# ---- へた・くぼみ ----
MARU = "M50 20Q88 20 92 56Q90 94 50 96Q10 94 8 56Q12 20 50 20Z"
V["heta"] = ("-2 -12 104 112", P(MARU, "#E8787A") + L("M50 24V-6", YE, 10) + C(28, 46, 6, "#FFC7C2", False))
V["kubomi"] = ("-2 -12 104 112", P("M50 34Q58 16 78 20Q96 32 92 58Q88 94 50 96Q12 94 8 58Q4 32 22 20Q42 16 50 34Z", "#E8787A") + L("M30 18Q46 20 50 34Q54 20 70 18", YE, 7) + C(26, 50, 6, "#FFC7C2", False))

# ---- 人の顔(画面に合わせた持ち物) ----
V["kotoba"] = ("0 0 420 250", kao(70, 180, "jiji", 1.1) + kao(350, 180, "haha", 1.1) + P("M40 10H176Q196 10 196 30V74Q196 94 176 94H110L84 122L84 94H40Q20 94 20 74V30Q20 10 40 10Z", YE) + P("M244 10H380Q400 10 400 30V74Q400 94 380 94H342L336 122L310 94H244Q224 94 224 74V30Q224 10 244 10Z", BL) + "".join(L(f"M{x} 40H{x+120}M{x} 64H{x+80}", INK, 7) for x in (48, 252)))
V["ekaki"] = ("0 0 260 220", kao(104, 116, "ko", 1.9) + P("M28 64Q36 8 112 10Q190 14 184 58Q110 34 28 64Z", RED) + C(112, 10, 8, RED) + LL("M196 196L236 84", "#C98A4B", 9) + P("M228 90L250 82L246 46Q230 60 228 90Z", "#FFF8E6"))
V["sara"] = ("0 0 320 190", f'<ellipse cx="160" cy="126" rx="154" ry="56" fill="#fff" {K}/><ellipse cx="160" cy="120" rx="118" ry="38" fill="#E4EAF2"/>' + P("M70 96Q72 40 148 34Q240 30 254 84Q256 126 176 132Q84 138 70 96Z", "#9C4A32") + P("M70 84Q72 30 148 26Q240 22 254 74Q254 112 176 118Q84 122 70 84Z", "#C9684A") + L("M104 62L140 96M140 48L184 92M184 42L222 80", "#7A3420", 8) + P("M150 52Q178 44 188 62Q184 82 160 78Q144 68 150 52Z", "#FFF0C2"))
V["man"] = ("0 0 340 230", P("M20 190Q4 96 100 58Q136 34 170 30Q204 34 240 58Q336 96 320 190Q300 222 170 222T20 190Z", "#FFF3E0") + L("M170 34Q150 60 110 80M170 34Q190 60 230 80M170 34V76", "#D9BFA0", 6) + P("M112 222Q104 140 170 132Q236 140 228 222Z", "#E88C86") + "".join(C(x, y, 7, "#7DBB6C", False) for x, y in ((140, 176), (190, 164), (168, 202), (206, 200))) + C(160, 158, 6, "#FFD0C8", False) + C(182, 186, 6, "#FFD0C8", False))
V["kyaku"] = ("0 0 420 300", kao(90, 70, "jiji", 1.0) + kao(210, 64, "haha", 1.0) + kao(330, 70, "ko", 1.0) + kao(60, 190, "ko", 1.25) + kao(210, 196, "baba", 1.25) + kao(360, 190, "haha", 1.25) + P("M4 252H416V296H4Z", WOOD))
V["butai"] = ("0 0 460 320", P("M10 40H450V286H10Z", "#4F77B8") + f'<g transform="translate(150 78) scale(.38 .44)">{tree()}</g>' + "".join(g(MI, x, y, .28) for x, y in ((196, 140), (230, 116), (262, 148))) + kao(112, 178, "jiji", 1.1).replace("#E9EBF1", "#5A4030") + kao(348, 178, "haha", 1.1) + P("M10 30H450V74Q414 96 378 74Q340 96 304 74Q266 96 230 74Q194 96 156 74Q120 96 82 74Q46 96 10 74Z", RED) + P("M10 74Q50 170 18 286H10ZM450 74Q410 170 442 286H450Z", RED) + P("M4 276H456V314H4Z", "#C98A4B"))
V["ou"] = ("0 0 420 260", kao(210, 130, "jiji", 1.9) + f'<g transform="translate(146 2) scale(1.28 .72)">' + P("M8 84L4 26L30 48L50 12L70 48L96 26L92 84Z", YE) + "</g>" + kao(64, 176, "haha", 1.15) + kao(356, 176, "ko", 1.15))

# ---- 言葉の輪(果物ぜんぶ / リンゴだけ) ----
_w = ((FIG, 120, 92), (GRAPE, 236, 70), (APPLE, 300, 158), (CITRON, 368, 72), (ZAKURO, 484, 92), (NASHI, 184, 218), (OLIVE, 420, 222))


def wa(only=False):
    s = f'<ellipse cx="300" cy="150" rx="294" ry="144" fill="{YE}" fill-opacity=".22" stroke="{YE}" stroke-width="9" {"stroke-dasharray=" + chr(34) + "4 20" + chr(34) + " stroke-linecap=" + chr(34) + "round" + chr(34) if only else ""}/>'
    for f, x, y in _w:
        s += g(f, x, y, .98) if not only or f is APPLE else f'<g opacity=".38" filter="url(#gr)">{g(f, x, y, .98)}</g>'
    if only:
        s = '<filter id="gr"><feColorMatrix type="saturate" values="0"/></filter>' + s + f'<circle cx="300" cy="158" r="70" fill="none" stroke="{YE}" stroke-width="10"/>'
    return s


V["wa5"], V["wa1"] = ("0 0 600 300", wa()), ("0 0 600 300", wa(True))

# ---- 本と絵のシーソー(絵のほうが重い) ----
V["seesaw"] = ("0 0 640 330", P("M320 196L384 320H256Z", "#5B6474") + LL("M46 138L594 238", "#C98A4B", 15) + f'<g transform="translate(24 18) rotate(10 90 60) scale(.42)">{V["hon"][1]}</g>'
               + f'<g transform="translate(440 34) rotate(10 80 90)">' + P("M0 0H164V176H0Z", "#D9A72E") + P("M14 14H150V162H14Z", "#CDEBF7") + g(APPLE, 82, 88, 1.25) + "</g>")

# ---- のどぼとけ ----
V["nodo"] = ("0 0 330 420", P("M40 420Q56 330 46 262Q6 220 12 130Q24 12 150 8Q268 10 276 110Q282 130 312 168Q316 180 294 186Q300 204 290 212Q296 226 282 234Q284 268 250 270Q222 272 206 264Q204 290 222 306Q230 320 208 332Q204 372 236 420Z", "#FFDDBF") + P("M12 134Q8 8 150 8Q262 8 274 92Q220 96 196 70Q190 120 150 132Q146 200 104 206Q80 232 46 262Q8 220 12 134Z", "#4A3527") + C(238, 128, 8, INK, False) + L("M222 106Q240 96 256 106", INK, 7) + L("M262 234Q272 232 282 234", INK, 5) + P("M130 148Q112 142 110 164Q114 188 134 182", "#FFDDBF") + g(APPLE, 196, 312, .56))

# ---- さかな ----
DAIKON = P("M30 26Q50 18 70 26Q72 70 50 98Q28 70 30 26Z", "#fff") + P("M50 26Q24 12 26 -4Q42 0 50 20Q58 0 74 -4Q76 12 50 26Z", GN)
UO = P("M4 50Q30 12 70 44L96 24V76L70 56Q30 88 4 50Z", BL) + C(22, 46, 5, INK, False) + L("M40 36Q48 50 40 64M54 44V56", "#3E7FB0", 4)
NIKU = P("M14 50Q16 20 50 18Q88 18 88 50Q84 84 50 84Q18 84 14 50Z", "#D9785A") + P("M34 46Q40 34 54 40Q56 56 42 58Q32 56 34 46Z", "#FFF3E0")
SAKE = P("M34 4H66V22Q84 34 84 54V90Q84 98 74 98H26Q16 98 16 90V54Q16 34 34 22Z", "#F4F7FB") + L("M30 62H70", "#3E7FB0", 7) + L("M34 76H66", "#3E7FB0", 7)


def tsumami(only=False):
    s = ""
    for i, f in enumerate((SAKE, UO, NIKU, DAIKON, APPLE)):
        x = 74 + i * 140
        keep = not only or f in (UO,)
        s += (f'<ellipse cx="{x}" cy="128" rx="62" ry="17" fill="#E9EEF5" {K}/>' if i else "") + g(f, x, 76, 1.1)
        if not keep:
            s = s[:s.rfind('<ellipse' if i else '<g transform')] + '<g opacity=".38" filter="url(#gr)">' + s[s.rfind('<ellipse' if i else '<g transform'):] + "</g>"
    return ('<filter id="gr"><feColorMatrix type="saturate" values="0"/></filter>' if only else "") + s


V["tsumami"], V["tsumami1"] = ("0 0 700 150", tsumami()), ("0 0 700 150", tsumami(True))

# ---- おやつ ----
MANJU = P("M8 74Q6 26 50 22Q94 26 92 74Q84 86 50 86T8 74Z", "#B9773F") + F("M8 74Q20 64 50 64T92 74Q84 86 50 86T8 74Z", "#FFE9BF", K) + C(50, 38, 6, "#FFF3E0", False)
V["oyatsu"] = ("4 16 92 76", MANJU)
V["hako"] = ("0 0 400 250", P("M30 60H370V150H30Z", "#F7D9A8") + "".join(g(MANJU, 72 + i * 64, 84 + j * 42, .66) for j in range(3) for i in range(5)) + P("M14 176H386L366 244H34Z", RED) + P("M150 190H250V230H150Z", "#FFF8E6") + L("M166 204H234M176 217H224", "#B8A98A", 5) + P("M30 60L4 30H396L370 60Z", "#D9483B"))

if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
