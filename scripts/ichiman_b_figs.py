"""No.15 1万円札の自作の絵(2026年12月31日に描き直した分)。naze_ichimanen_figs.py に足す。
PYTHONPATH=. python scripts/ichiman_b_figs.py scripts/naze_ichimanen_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み(簡単な形2〜3個で、見てすぐ分かる)。棒人間・影・同じ絵の行列は使わない。絵の中に小さな字を入れない"""
import importlib.util
from math import cos, sin, radians
from pathlib import Path

sp = importlib.util.spec_from_file_location("ni", Path(__file__).with_name("naze_ichimanen_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, P, L, CI, EL, g, R, T, INK, K2, ic = n.os_, n.P, n.L, n.CI, n.EL, n.g, n.R, n.T, n.INK, n.K2, n.ic
V = dict(n.F)
rot = lambda s, a, x=0, y=0: f'<g transform="rotate({a} {x} {y})">{s}</g>'
CREAM, GOLD, WOODC = "#EADFC0", "#F2C230", "#A9713F"


def umi(k):
    """島と海の断面。k=0: 帰り道のいかだ、1: 切り離した石が海の底、2: 家と石を点線で結ぶ"""
    s = '<defs><clipPath id="um"><rect x="0" y="0" width="620" height="330" rx="10"/></clipPath></defs><g clip-path="url(#um)">'
    s += R(0, 0, 620, 330, "#A9D8EE" if k != 1 else "#8FA3B5", 0, "") + P("M170 112H620V330H170Z", "#2B7FB0") + P("M170 200H620V330H170Z", "#1C5F8C")
    s += P("M0 96Q60 84 120 92Q176 100 200 134Q236 190 300 236Q400 288 620 290V330H0Z", "#C9AE7A", K2)
    s += L("M178 112q14 -9 28 0" + "t28 0" * 15, "#fff", 5)
    s += L("M36 92Q30 60 42 34", "#7A4E2B", 8) + "".join(P(f"M42 34Q{42+a} {30+b} {42+c} {40+d}Q{42+a*.6:.0f} {40+b*.4:.0f} 42 34Z", "#4FA35A", K2) for a, b, c, d in ((-26, -14, -34, 12), (26, -16, 36, 8), (4, -34, 24, -18)))
    s += ic("hut", 78, 14, 2.5)
    raft = R(-60, 0, 120, 15, WOODC, 5, K2) + R(-52, 13, 104, 9, "#8A5A34", 4, K2) + L("M44 0V-66", "#7A4E2B", 6) + P("M41 -64Q4 -42 38 -8Z", "#F4EBD2", K2)
    if k == 0:
        s += g(440, 94, raft + g(-54, -64, n.stone_body(), .4))
    else:
        s += g(440, 94, raft, 1, 0 if k == 2 else -9)
        s += g(424, 214, n.stone_body(), .46)
    if k == 1:
        s += P("M300 6L272 52H292L276 92L326 40H304L324 6Z", "#FFE45C", K2) + "".join(L(f"M{x} 8l-12 40", "#DCE6EE", 4) for x in (380, 430, 490, 540, 585))
    if k == 2:
        s += f'<path d="M160 66Q330 40 446 206" fill="none" stroke="{INK}" stroke-width="12"/><path d="M160 66Q330 40 446 206" fill="none" stroke="#FFE45C" stroke-width="7" stroke-dasharray="16 10"/>'
    return ("-4 -4 628 338", s + "</g>" + R(0, 0, 620, 330, "none", 10, 'stroke="#fff" stroke-width="5"'))


def tenbin():
    """天びん。古い1枚と新しい札の山がつり合う"""
    s = P("M288 40H312L322 226H278Z", "#8E97A8", K2) + R(232, 222, 136, 20, "#5B6474", 6, K2) + L("M96 44H504", INK, 20) + L("M96 44H504", "#C9A24B", 12) + CI(300, 44, 15, "#F2D27A", K2)
    for x in (110, 490):
        s += L(f"M{x} 46L{x-86} 178M{x} 46L{x+86} 178", "#E6EAF0", 3.5) + P(f"M{x-98} 176H{x+98}Q{x+70} 208 {x} 208Q{x-70} 208 {x-98} 176Z", "#C9A24B", K2)
    s += R(62, 134, 96, 42, "#8FC2A0", 3, 'stroke="#2F5B42" stroke-width="4"') + EL(110, 155, 15, 13, "#D9EBD6", 'stroke="#2F5B42" stroke-width="3"')
    for i in range(3):
        for j in range(9 - i * 2):
            s += R(404 + i * 58 + j % 2 * 2, 164 - j * 12, 52, 11, "#CDB8E6" if j % 2 else "#B99FDB", 2, 'stroke="#4B3A6B" stroke-width="2"')
    return ("0 20 600 228", s)


def hyozan():
    """氷山。水の上に見えているのは一部だけ"""
    s = '<defs><clipPath id="hy"><rect x="0" y="0" width="600" height="330" rx="10"/></clipPath></defs><g clip-path="url(#hy)">' + R(0, 0, 600, 330, "#8CC4E2", 0, "") + R(0, 82, 600, 250, "#1B5C8A", 0, "") + R(0, 200, 600, 130, "#154A72", 0, "")
    s += P("M196 82L232 128L176 170L214 238L262 296L330 314L396 276L432 214L404 158L426 112L372 82Z", "#7FB9D9", K2) + P("M196 82L232 128L176 170L252 176L300 120L290 82Z", "#97C9E4") + P("M262 296L300 220L404 158L432 214L396 276L330 314Z", "#6AA8CB")
    s += P("M242 82L262 44L286 52L304 20L334 58L352 82Z", "#fff", K2) + P("M304 20L334 58L352 82H312Z", "#D5E8F2")
    return ("-4 -4 608 338", s + L("M0 82q14 -8 28 0" + "t28 0" * 21, "#fff", 5) + "</g>" + R(0, 0, 600, 330, "none", 10, 'stroke="#fff" stroke-width="5"'))


CHOCO = lambda x, y, k=1: g(x, y, R(0, 0, 92, 60, "#7A4A2C", 5, K2) + L("M31 3V57M62 3V57M3 30H89", "#4F2D18", 4) + P("M0 34H92V60H0Z", "#C0392B", K2) + R(8, 42, 76, 8, "#F2D27A", 2, ""), k)
CAN = lambda x, y, k=1: g(x, y, R(0, 8, 70, 74, "#C9D2DE", 4, K2) + R(0, 24, 70, 40, "#3F8BDB", 0, K2) + EL(35, 8, 35, 10, "#E6EBF2", K2) + EL(35, 8, 22, 5, "none", 'stroke="#8E97A8" stroke-width="2"') + CI(35, 44, 11, "#F2D27A", ""), k)
JAM = lambda x, y, k=1: g(x, y, R(6, 20, 62, 66, "#C2334A", 10, K2) + R(0, 0, 74, 22, "#F2D27A", 5, K2) + CI(37, 54, 15, "#FFF6DD", K2) + CI(33, 55, 5, "#C2334A", "") + CI(42, 55, 5, "#C2334A", "") + L("M37 44Q36 50 33 52M37 44Q40 50 42 52", "#4FA35A", 2.5), k)
CIGK = lambda x, y, m=3, k=1: "".join(g(x + i * 4, y + i * 17 * k, n.CIG, k * 1.25) for i in range(m))


def nakami():
    """小包の中身: 缶詰・チョコレート・ジャム・たばこ"""
    return ("-6 -8 436 104", CAN(0, 2) + CHOCO(98, 20) + JAM(216, 0) + CIGK(312, 20, 3, 1.05))


def cheese5():
    return ("-6 -8 196 104", CAN(0, 2) + "".join(g(92 + (i % 2) * 4, 4 + i * 18, n.CIG, 1.35) for i in range(5)))


def branch_cig(bad):
    """上等なたばこ / 質の悪いたばこ"""
    if not bad:
        return ("-6 -44 170 78", R(0, 0, 150, 26, "#fff", 4, K2) + R(0, 0, 44, 26, "#E0A25C", 4, K2) + CI(150, 13, 9, "#F2683A", "") + L("M154 -2q-10 -12 0 -20t0 -18M140 -6q-8 -10 0 -16", "#DDE2EA", 5))
    b = P("M0 6L40 0L74 12L112 2L150 10L146 34L110 26L72 36L38 24L3 30Z", "#CDBE9E", K2) + P("M0 6L40 0L38 24L3 30Z", WOODC, K2) + L("M60 10l6 18M94 8l-4 20M126 8l4 18", "#8B7B58", 3)
    return ("-6 -20 170 78", b)


def tel():
    """黒電話"""
    s = P("M22 60Q34 34 90 34Q146 34 158 60L176 118H4Z", "#2A2E39", 'stroke="#fff" stroke-width="4"') + CI(90, 80, 29, "#EDEFF3", K2) + "".join(CI(90 + 19 * cos(radians(a)), 80 + 19 * sin(radians(a)), 4.4, "#2A2E39", "") for a in range(0, 300, 33)) + CI(90, 80, 8, "#C9CDD6", "")
    s += P("M2 34Q0 8 30 8H150Q180 8 178 34L146 38Q146 24 132 24H48Q34 24 34 38Z", "#2A2E39", 'stroke="#fff" stroke-width="4"')
    return ("-6 0 192 126", s)


def hatena():
    """電話の途中で落ちた「？」"""
    return ("-10 -6 110 86", rot(T(44, 66, "？", 78, "#FFE45C", extra='stroke="#1A1A22" stroke-width="9" paint-order="stroke"'), 74, 42, 40))


def tilt2():
    """みんながお金を引っぱり出して、健康な建物がかたむく"""
    s = EL(150, 176, 150, 8, "#3A3D4B") + rot(ic("bank", 84, 6, 5.3), 13, 230, 170)
    for x, y, a in ((250, 96, 10), (292, 126, -8), (338, 104, 14)):
        s += g(x, y, rot(n.note(), a), .36)
    return ("-4 -14 420 198", s + n.AR(296, 74, 400, 74, "#FF8082", 9))


def pan(big):
    """値札のついたパン。値札だけが大きくなる"""
    s = ic("bread", 0, 40, 3.4) + L("M84 66L106 58", "#fff", 5)
    w, h, t, z = {1: (92, 44, "100円", 27), 2: (126, 62, "200円", 38), 5: (176, 92, "500円", 54)}[big]
    c = {1: "#F7E3B0", 2: "#FFC27A", 5: "#FF8082"}[big]
    return (f"-4 -34 {116+w} 186", s + g(102, 58 - h / 2, P(f"M0 {h/2}L16 0H{w}V{h}H16Z", c, K2) + T(w / 2 + 7, h / 2 + z * .36, t, z, "#3A2E26")))


def chika(moved):
    """ニューヨークの地下金庫の断面。金は同じ部屋のまま、札だけ付けかえる"""
    s = '<defs><clipPath id="ck"><rect x="0" y="0" width="560" height="330" rx="10"/></clipPath></defs><g clip-path="url(#ck)">' + R(0, 0, 560, 330, "#8CC4E2", 0, "") + R(0, 118, 560, 220, "#7A5B3E", 0, "") + "".join(EL(x, y, 13, 7, "#64482F", "") for x, y in ((24, 160), (30, 270), (536, 180), (530, 296), (22, 216)))
    s += "".join(R(x, y, w, 118 - y, c, 0, K2) + "".join(R(x + 12 + i * 22, y + 12 + j * 22, 11, 13, "#F6E6A8", 0, "") for i in range(int((w - 14) // 22)) for j in range(int((104 - y) // 22))) for x, y, w, c in ((92, 38, 80, "#8E97A8"), (182, 14, 196, "#B9AE98"), (388, 50, 84, "#A08D7A")))
    s += R(62, 142, 436, 166, "#2E3442", 6, 'stroke="#C9D2DE" stroke-width="7"') + L("M280 142V308", "#C9D2DE", 7)
    bar = P("M6 0H60L70 24H-4Z", GOLD, K2) + P("M12 5H54L57 11H9Z", "#FFE98A")
    a = ((0, 50), (74, 50), (37, 25))
    s += "".join(g(98 + x, 230 + y, bar) for x, y in a) + "".join(g(316 + x, 230 + y, bar) for x, y in a) if moved else "".join(g(98 + x, 230 + y, bar) for x, y in a + ((0, -0),)[:0]) + g(135, 230, bar) + "".join(g(84 + x, 206 + y, bar, .001) for x, y in ((0, 0),))
    return ("-4 -4 568 338", s + "</g>" + R(0, 0, 560, 330, "none", 10, 'stroke="#fff" stroke-width="5"'))


def fusen(k):
    """予想でふくらむ風船"""
    s = P("M0 -80Q66 -78 64 -12Q58 44 6 62H-6Q-58 44 -64 -12Q-66 -78 0 -80Z", "#F2A33A", K2) + P("M-6 62L-12 74H12L6 62Z", "#C97F22", K2) + EL(-30, -40, 9, 17, "#ffffff99")
    b = L("M-9 -34V18M-1 -44V-34M9 -44V-34M-1 18V28M9 18V28", "#fff", 5) + L("M-16 -34H8Q22 -34 22 -21Q22 -8 8 -8H-9M8 -8Q26 -8 26 5Q26 18 8 18H-16", "#fff", 6)
    return ("-72 -88 144 218", s + b + L("M0 74Q-10 94 2 112T-2 126", "#fff", 4 if k else 4))


def kyuryo():
    """給料袋"""
    return ("-6 -30 116 152", g(22, -24, n.note(), .3) + g(32, -14, n.note(), .3) + R(0, 0, 104, 118, "#D8BC82", 4, K2) + P("M0 0H104L84 20H20Z", "#C4A364", K2) + T(52, 62, "給", 34, "#5B4327") + T(52, 100, "料", 34, "#5B4327"))


def tsucho():
    """2つの通帳。片方の数字が減って、もう片方が増える"""
    s = ""
    for x, c, t, tc in ((0, "#3F8BDB", "−", "#D8343F"), (300, "#4FA35A", "＋", "#2F8F5B")):
        s += g(x, 0, R(0, 0, 190, 130, c, 8, K2) + R(12, 12, 166, 106, "#FBFAF4", 4, K2) + L("M24 36H166M24 98H166", "#C9CDD6", 4) + T(95, 82, t + "1万", 42, tc))
    return ("-6 -6 502 142", s + n.AR(206, 65, 284, 65, "#FFE45C", 9))


def takara(x=False):
    """裏の大きな石に、1億円の値札"""
    s = L("M0 170H330", "#5E8E4E", 9) + g(60, 8, n.stone_body(x))
    return ("-6 0 342 180", s + L("M212 84L232 92", "#fff", 5) + g(230, 66, P("M0 26L16 0H96V52H16Z", "#F7E3B0", K2) + T(58, 37, "1億", 32, "#3A2E26")))


def pc_net():
    """帳簿を持ったコンピューターどうしがつながる輪"""
    q = [(70 + 210 + 210 * cos(radians(a)), 128 + 96 * sin(radians(a))) for a in (-90, -18, 54, 126, 198)]
    s = "".join(L(f"M{q[a][0]:.0f} {q[a][1]:.0f}L{q[b][0]:.0f} {q[b][1]:.0f}", "#FFE45C", 5) for a, b in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0)))
    return ("30 -14 500 280", s + "".join(ic("desktop-computer", x - 40, y - 40, 2.5) for x, y in q))


def insatsu():
    """印刷機。2本のローラーの間からお札が出てくる"""
    s = R(0, 60, 210, 86, "#5B6D8C", 8, K2) + R(14, 74, 60, 34, "#8E9DB8", 4, K2) + CI(170, 92, 12, "#F2683A", K2) + CI(62, 40, 30, "#C9D2DE", K2) + CI(62, 40, 9, "#5B6474", "") + CI(136, 40, 30, "#C9D2DE", K2) + CI(136, 40, 9, "#5B6474", "")
    return ("-6 -2 340 156", s + g(196, 96, n.note(), .56))


def kinka():
    """金貨2枚"""
    c = lambda x, y: CI(x, y, 44, GOLD, K2) + CI(x, y, 33, "none", 'stroke="#B8891C" stroke-width="4"') + P(f"M{x} {y-20}L{x+6} {y-6}L{x+21} {y-6}L{x+9} {y+4}L{x+13} {y+19}L{x} {y+10}L{x-13} {y+19}L{x-9} {y+4}L{x-21} {y-6}L{x-6} {y-6}Z", "#FFE98A", 'stroke="#B8891C" stroke-width="2.5"')
    return ("-2 -2 146 96", c(96, 46) + c(46, 46))


def azukari():
    """預かり証(字なし。名前は下に書く)"""
    return ("-6 -6 122 152", R(0, 0, 110, 140, "#F7F0DC", 4, K2) + L("M18 28H92M18 50H92M18 72H70", "#A89A7A", 6) + R(60, 90, 36, 36, "none", 5, 'stroke="#D8343F" stroke-width="6"') + CI(78, 108, 8, "#D8343F", ""))


def shinbun():
    v, s = n.paper()
    return (v, s)


def happa():
    return ("0 0 100 100", ic("leaf-fluttering-in-wind", 0, 0, 3.12))


def ishi_hako():
    return ("-6 -4 176 170", n.stone_body())


def road2(ok): return n.road(ok)


V.update({"umi0": umi(0), "umi1": umi(1), "umi2": umi(2), "tenbin": tenbin(), "hyozan": hyozan(), "nakami": nakami(), "cheese5": cheese5(), "cig_good": branch_cig(False), "cig_bad": branch_cig(True),
          "tel": tel(), "hatena": hatena(), "tilt2": tilt2(), "pan1": pan(1), "pan2": pan(2), "pan5": pan(5), "chika0": chika(False), "chika1": chika(True), "fusen": fusen(1), "kyuryo": kyuryo(), "tsucho": tsucho(),
          "tate": ("0 0 100 100", ic("shield", 0, 0, 3.12)), "bank": ("0 0 100 100", ic("bank", 0, 0, 3.12)), "kinka": kinka(), "insatsu": insatsu(), "azukari": azukari(), "jitensha": ("0 0 100 100", ic("bicycle", 0, 0, 3.12)), "ishi_s": ("-6 -4 176 170", n.stone_body()), "roll": ("0 0 100 100", ic("roll-of-paper", 0, 0, 3.12)), "takara": takara(), "takara_x": takara(True), "pc_net": pc_net(), "happa": happa(), "ishi": ishi_hako(), "ishi_x": ("-6 -4 176 170", n.stone_body(True)), "choco": ("-6 -6 104 72", CHOCO(0, 0)), "can": ("-6 -8 84 98", CAN(0, 0)), "jamu": ("-6 -6 88 98", JAM(0, 0)),
          "cig3": ("-6 -6 106 64", CIGK(0, 0, 3, 1)), "pan": ("0 0 100 100", ic("bread", 0, 0, 3.12)), "ie_shima": ("0 4 100 94", ic("hut", 0, 0, 3.12)), "komugi": ("-4 -4 128 142", n.flour()[1].split("<text")[0]), "maisu": V["pile"]})
if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
