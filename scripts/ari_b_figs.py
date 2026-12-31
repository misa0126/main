"""No.18 働かないアリの自作の絵(2026年12月31日に描き直した分)。naze_hatarakanai_ari_figs.py に足す。
PYTHONPATH=. python scripts/ari_b_figs.py scripts/naze_hatarakanai_ari_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影は使わない。同じアリを何匹も並べない(数は円グラフ・棒・線で見せる)"""
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("ari", Path(__file__).with_name("naze_hatarakanai_ari_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, V, INK, g, ant, R, L = n.os_, dict(n.F), n.INK, n.g, n.ant, n.R, n.L
BL, YE, PK, O = "#7FE0FF", "#FFE45C", "#FF8082", "#FFB347"
K = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round"'
LL = lambda d, c, w=9: L(d, INK, w + 8) + L(d, c, w)
AX = LL("M24 14V250H600M582 236L600 250L582 264", "#fff", 5)


def nami1():
    """全員が動く巣: 動けるアリの数がいっせいに0へ落ちる"""
    return ("6 0 616 276", AX + LL("M30 50H250Q310 52 340 150T400 246", BL) + LL("M424 204L468 246M468 204L424 246", PK, 12))


def nami2():
    """ばらばらの巣: 働き者が減ると、予備が増える"""
    b = "M30 50H120Q190 50 230 130T340 190T440 110T580 60"
    y = "M30 226H120Q190 224 230 150T340 70T440 160T580 214"
    return ("6 0 616 276", AX + LL(b, BL) + LL(y, YE))


def kake():
    """もうけの線。高いけれど一度で0になる線と、低いけれど止まらない線"""
    return ("6 0 616 276", AX + LL("M30 70L110 50L190 66L270 44L350 60L392 246", BL) + LL("M30 128L120 112L210 126L300 108L390 124L480 106L580 118", YE) + LL("M414 206L454 244M454 206L414 244", PK, 11))


def san7():
    """3割のアリが、7割の仕事をする"""
    s = f'<path d="M20 74L198 74L436 186H20Z" fill="{BL}" opacity=".32"/>'
    s += R(20, 20, 594, 54, "#8A93A0", 4, K) + R(20, 20, 178, 54, BL, 4, K) + R(20, 186, 594, 54, "#8A93A0", 4, K) + R(20, 186, 416, 54, O, 4, K)
    return ("14 14 606 232", s)


def seesaw():
    """働き者が休む(下がる)と、怠け者が働く(上がる)"""
    s = f'<path d="M300 150L346 236H254Z" fill="#5B6474" {K}/>' + LL("M60 186L540 104", "#C98A4B", 14)
    return ("20 0 560 244", s + g(66, 72, ant(BL, "rest"), 1.35) + g(396, 12, ant(YE, "ok", "food"), 1.35))


def ope(free):
    """手術室4部屋の1日の予定。free なら1部屋空いている"""
    s = ""
    for i, row in enumerate((((0, 150), (158, 110), (276, 164), (448, 132)), ((0, 98), (106, 190), (304, 120), (432, 148)), ((0, 180), (188, 130), (326, 90), (424, 156)), ((0, 130), (138, 160), (306, 134), (448, 132)))):
        y = 10 + i * 58
        s += R(10, y, 584, 46, "#26384F", 4, 'stroke="#fff" stroke-width="3"')
        if free and i == 3:
            s += R(214, y + 5, 120, 36, PK, 3, K)
            continue
        for x, w in row:
            s += R(12 + x, y + 5, w - 2, 36, "#7FB4DC", 3, K)
    if not free:
        s += R(640, 97, 110, 40, PK, 3, K) + LL("M604 92L640 142M640 92L604 142", PK, 9)
    return ("4 4 " + ("596" if free else "754") + " 228", s)


V.update({"nami1": nami1(), "nami2": nami2(), "kake": kake(), "san7": san7(), "seesaw": seesaw(), "ope0": ope(0), "ope1": ope(1)})
if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
