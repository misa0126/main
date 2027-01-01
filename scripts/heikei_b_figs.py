"""No.9 閉経の自作の絵(2027年1月1日に描き直した分)。naze_heikei_figs.py に足す。
PYTHONPATH=. python scripts/heikei_b_figs.py scripts/naze_heikei_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。人は顔だけ。名前は区切り表の文字と矢印で付ける"""
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("heikei", Path(__file__).with_name("naze_heikei_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, INK = n.os_, "#23262E"
V = dict(getattr(n, "F", None) or getattr(n, "V", None) or os_.FIG)
BL, YE, PK = "#7FD4F5", "#FFE45C", "#FF8082"
K = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
LL = lambda d, c, w=6, e="": (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
                              f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>')


def put(key, x, y, h):
    b = [float(v) for v in V[key][0].split()]
    return f'<svg x="{x}" y="{y}" width="{h*b[2]/b[3]:.1f}" height="{h}" viewBox="{V[key][0]}">{V[key][1]}</svg>'


def kao(x, y, who, k=1.0):
    """顔だけの人。baba=おばあさん haha=母親 yome=お嫁さん ko=子ども aka=赤ちゃん jiji=おじいさん"""
    hada = f'<ellipse cx="0" cy="4" rx="38" ry="40" fill="#FFE3C8" {K}/>'
    me = f'<circle cx="-14" cy="4" r="4.5" fill="{INK}"/><circle cx="14" cy="4" r="4.5" fill="{INK}"/><path d="M-9 20q9 8 18 0" fill="none" {K}/><ellipse cx="-24" cy="16" rx="6" ry="4" fill="#FFB7A8"/><ellipse cx="24" cy="16" rx="6" ry="4" fill="#FFB7A8"/>'
    if who == "baba":
        s = f'<circle cx="0" cy="-50" r="17" fill="#E9EBF1" {K}/>' + hada + f'<path d="M-40 4Q-44 -40 0 -40T40 4Q30 -20 0 -20T-40 4Z" fill="#E9EBF1" {K}/>' + me + f'<circle cx="-14" cy="4" r="11" fill="none" {K}/><circle cx="14" cy="4" r="11" fill="none" {K}/>'
    elif who in ("haha", "yome"):
        c = "#6B4430" if who == "haha" else "#33333F"
        s = f'<path d="M-44 44Q-56 -46 0 -46T44 44Z" fill="{c}" {K}/>' + hada + f'<path d="M-38 2Q-38 -36 0 -36T38 2Q20 -8 6 -24Q-10 -6 -38 2Z" fill="{c}" {K}/>' + me
    elif who == "jiji":
        s = hada + f'<path d="M-38 -2Q-36 -36 0 -36T38 -2Q28 -22 0 -24T-38 -2Z" fill="#E9EBF1" {K}/>' + me + f'<path d="M-26 20Q0 10 26 20Q24 50 0 52T-26 20Z" fill="#E9EBF1" {K}/>'
    elif who == "aka":
        s = f'<path d="M-46 8Q-46 -42 0 -42T46 8Q46 52 0 52T-46 8Z" fill="#BFE6F5" {K}/><ellipse cx="0" cy="8" rx="34" ry="34" fill="#FFE3C8" {K}/><path d="M0 -26q10 -2 6 8" fill="none" {K}/>' + me
    else:
        s = hada + f'<path d="M-38 -2Q-40 -42 0 -42T38 -2Q22 -14 16 -22Q-8 -12 -38 -2Z" fill="#4A3527" {K}/>' + me
    return f'<g transform="translate({x} {y}) scale({k})">{s}</g>'


for w in ("baba", "haha", "yome", "ko", "aka", "jiji"):
    V["k_" + w] = ("-60 -72 120 130", kao(0, 0, w))

# 地面の深い所のイモを、長い棒で掘る
V["imo"] = ("0 0 640 300", '<rect x="2" y="2" width="636" height="296" rx="12" fill="#BFE6F5"/><path d="M2 110H638V286q0 12 -12 12H14q-12 0 -12 -12Z" fill="#B9773F"/><path d="M2 170H638V286q0 12 -12 12H14q-12 0 -12 -12Z" fill="#8F5A30"/>'
            + '<path d="M2 116V104Q160 94 320 104T638 104V116Z" fill="#D9B65A"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="10" ry="6" fill="#A5683A"/>' for x, y in ((60, 200), (150, 150), (480, 160), (590, 210), (540, 262), (110, 260)))
            + f'<path d="M262 110L330 232L372 222L352 110Z" fill="#5E3A1E"/>' + LL("M268 22L346 218", "#C98A4B", 9)
            + "".join(f'<path d="M{x} {y}q10 -28 46 -22t40 30q-8 24 -44 20t-42 -28Z" fill="#D98C5F" {K}/><path d="M{x+24} {y-6}l8 2M{x+48} {y+6}l8 -2" {K} fill="none"/>' for x, y in ((318, 246), (420, 256), (196, 252)))
            + kao(206, 62, "baba", .72) + kao(470, 74, "ko", .6) + '<rect x="2" y="2" width="636" height="296" rx="12" fill="none" stroke="#fff" stroke-width="4"/>')


def pie(x, y, r, f, c=YE):
    import math
    a = 2 * math.pi * f
    p = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' if f >= 1 else f'<circle cx="{x}" cy="{y}" r="{r}" fill="#6B7282"/><path d="M{x} {y}V{y-r}A{r} {r} 0 0 1 {x+r*math.sin(a):.1f} {y-r*math.cos(a):.1f}Z" fill="{c}"/>'
    return p + f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" {K}/>'


# 自分の遺伝子が、子に半分・孫に4分の1
V["keizu"] = ("0 0 560 330", LL("M280 60V160M280 160L140 270M280 160L420 270", "#fff", 5) + pie(280, 52, 40, 1) + pie(280, 160, 40, .5) + pie(140, 276, 40, .25) + pie(420, 276, 40, .25)
              + kao(196, 56, "baba", .7) + kao(196, 162, "haha", .7) + kao(60, 280, "ko", .7) + kao(500, 280, "ko", .7))

# 自分の子1人と、孫2人がつり合うシーソー
V["seesaw"] = ("0 0 640 230", f'<path d="M320 158L372 224H268Z" fill="#5B6474" {K}/>' + LL("M50 152H590", "#C98A4B", 14) + kao(120, 92, "aka", .9) + kao(470, 92, "ko", .9) + kao(556, 92, "ko", .9))

# 4人が2歳、6人が70歳。平均の43歳にはだれもいない
V["heikin"] = ("0 0 680 200", LL("M30 150H660", "#fff", 5) + "".join(f'<circle cx="{48+i%2*30}" cy="{126-i//2*32}" r="14" fill="{PK}" {K}/>' for i in range(4))
               + "".join(f'<circle cx="{618+i%2*30}" cy="{126-i//2*32}" r="14" fill="{YE}" {K}/>' for i in range(6)) + f'<circle cx="410" cy="120" r="22" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="9 9"/>')

# 1つの鍋を2人の母親が引っぱり合う
V["nabe"] = ("0 0 640 250", put("pot", 196, 30, 210) + LL("M176 150H220M464 150H420", "#FFE3C8", 12) + kao(96, 96, "yome", 1.05) + kao(140, 190, "aka", .74) + kao(544, 96, "baba", 1.05) + kao(500, 190, "aka", .74))
V["nabe1"] = ("190 20 260 226", put("pot", 196, 30, 210))

# 10年長く生きるごとに、孫が2人ずつ増える階段
V["kaidan"] = ("0 0 620 300", "".join(f'<path d="M{20+i*200} {290-h}H{200+i*200}V290H{20+i*200}Z" fill="{c}" {K}/>' for i, (h, c) in enumerate(((60, "#FFF0A8"), (130, YE), (200, "#FFC93C"))))
               + kao(286, 126, "ko", .58) + kao(352, 126, "ko", .58) + "".join(kao(442 + i * 44, 60, "ko", .5) for i in range(4)))


def ie(x, y, *who):
    s = f'<path d="M{x} {y}H{x+150}V{y+110}H{x}Z" fill="#F3E3C3" {K}/><path d="M{x-16} {y+6}L{x+75} {y-62}L{x+166} {y+6}Z" fill="#B5533C" {K}/>'
    return s + "".join(kao(x + 75 + (i - (len(who) - 1) / 2) * 62, y + 62, w, .68 if w != "ko" else .58) for i, w in enumerate(who))


V["chikai"] = ("0 0 420 190", ie(22, 70, "baba") + ie(246, 70, "haha", "ko"))
V["tooi"] = ("0 0 620 190", ie(22, 70, "baba") + f'<path d="M200 184L290 50L336 112L366 78L436 184Z" fill="#5C9A6B" {K}/>' + ie(446, 70, "haha"))

# おばあさんが助ける → 孫が増える → 長生きが広まる、の輪
ya = lambda d, h: LL(d, YE, 8) + LL(h, YE, 8)
V["meguri"] = ("0 0 560 330", ya("M210 70Q120 90 108 168", "M88 148L107 172L128 150") + ya("M160 276Q280 330 394 276", "M366 266L398 273L386 302") + ya("M452 168Q440 90 352 70", "M378 52L348 69L372 92")
               + kao(280, 74, "baba", 1.0) + kao(74, 238, "ko", .85) + kao(140, 222, "ko", .7) + kao(470, 236, "jiji", .85) + kao(412, 222, "baba", .8))

# 助ける得と産み続ける損が、同じ向きに押す。産む → 助ける の切りかえ
V["kirikae"] = ("0 0 560 190", f'<rect x="60" y="86" width="440" height="90" rx="45" fill="#5B6474" {K}/><circle cx="455" cy="131" r="38" fill="{YE}" {K}/>' + LL("M130 56Q280 -6 416 50M386 22L420 53L376 66", YE, 7))

if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
