"""スカスカの体の回(台帳No.5)の図解の絵。区切り表の「自作=名前」の番号に入れる(2026年12月31日に組み直し)。
PYTHONPATH=. python scripts/naze_kabe_surinuke_2_figs.py scripts/naze_kabe_surinuke_2_scenes.txt <作業フォルダ>
色: 水色=電子、オレンジ=原子核、黄=席・答え、薄赤=止まる・押し返す、緑=空いた席・通る。前からの絵は naze_kabe_surinuke_figs.py、棒人間は naze_tomodachi_figs.py"""
import importlib.util, math
from pathlib import Path


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ka, to = load("naze_kabe_surinuke_figs"), load("naze_tomodachi_figs")
os_, F = ka.os_, ka.os_.FIG
F.clear()
F.update(ka.FIG)
P, L, CI, g, T, R, INK, bo, W4, UP = to.P, to.L, to.CI, to.g, to.T, to.R, to.INK, to.bo, to.W4, to.UP
E, N, Y, RD, GN = ka.E, ka.N, ka.Y, ka.RD, ka.GN
PUSH = "M0 6L30 -4M0 8L30 10"


def isu(x, y, k=1):
    """2人がけの席に電子が2個"""
    return g(x, y, R(6, 22, 48, 8, Y, 3, W4) + L("M12 31V40M48 31V40", Y, 5) + CI(19, 13, 10.5, E, W4) + CI(41, 13, 10.5, E, W4) + L("M15 13H23M37 13H45", INK, 3), k)


def fuda(k):
    """手を止めた壁の中の札。0: 全部うら返し 1: 少しめくれる 2: 全部めくれて、どれも満席の席"""
    s = R(170, 0, 330, 232, "#8C4B3A", 8, W4)
    for i in range(20):
        x, y = 178 + i % 5 * 64, 8 + i // 5 * 55
        on = k == 2 or (k == 1 and i in (5, 6, 11))
        s += R(x, y, 58, 50, "#FFF6DA" if on else "#5F6B8C", 7, W4) + (isu(x, y + 4, .97) if on else T(x + 29, y + 38, "？", 36, "#fff"))
    return ("0 -4 506 240", bo(112, 126, 1.72, "#fff", to.OK if k == 2 else to.SAD, PUSH) + s)


def hikari():
    return ("0 0 300 300", '<defs><radialGradient id="hk"><stop offset="0" stop-color="#FFF3A8" stop-opacity=".7"/><stop offset=".5" stop-color="#FFE45C" stop-opacity=".22"/><stop offset="1" stop-color="#FFE45C" stop-opacity="0"/></radialGradient></defs>' + CI(150, 150, 150, "url(#hk)", "") + isu(78, 100, 2.4))


def globe(k=1):
    return g(0, 0, CI(60, 60, 58, "#3E8FD0", W4) + P("M24 28Q44 8 66 16Q74 30 58 40Q50 58 34 56Q18 46 24 28Z", "#6CBF6A", "") + P("M66 58Q90 48 104 66Q98 92 80 100Q64 88 66 58Z", "#6CBF6A", ""), k)


def car(c):
    return P("M4 40V26Q6 20 22 18L34 4H72L86 18Q100 20 100 28V40Z", c, W4) + P("M38 9H51V18H30ZM56 9H69L78 18H56Z", "#EAF6FF", "") + "".join(CI(x, 41, 9, "#3A3F4C", W4) for x in (26, 78))


def cars(over):
    """渋滞の車の列 / 重なって1台分になった車"""
    if over:
        return ("0 0 104 54", "".join(f'<g opacity=".6">{g(i*5, 0, car(c), .92)}</g>' for i, c in enumerate((RD, E, Y))))
    return ("0 0 436 54", "".join(g(i * 110, 0, car(c)) for i, c in enumerate((RD, E, Y, "#fff"))))


def nuke(p):
    """通り抜けるニュートリノと霊夢(と地球)"""
    s = CI(52, 130, 46, Y, W4) + "".join(L(f"M{52+58*math.cos(a):.0f} {130+58*math.sin(a):.0f}L{52+74*math.cos(a):.0f} {130+74*math.sin(a):.0f}", Y, 7) for a in [i * math.pi / 4 for i in range(8)])
    s += bo(300, 116, 1.75) + (g(400, 72, globe(), 1) if p else "")
    s += "".join(f'<path d="M140 {y}H{540 if p else 380}" stroke="#7FE0FF" stroke-width="5" stroke-dasharray="3 15" stroke-linecap="round"/>' for y in (84, 112, 140, 168))
    return ("-26 40 580 190", s)


def tobu(k):
    """何度もぶつかる人とコンクリートの壁"""
    s = R(250, 0, 90, 190, "#A9AFBA", 6, W4) + "".join(CI(x, y, 4, "#8A909C", "") for x, y in ((270, 26), (310, 60), (276, 98), (318, 130), (282, 164)))
    s += bo(180, 98, 1.6, "#fff", to.SAD, "M0 6L24 -4M0 8L22 14") + L("M96 60H128M84 92H124M96 124H128", "#fff", 5) + L("M228 40l-10 -14M234 60l-16 -4", Y, 5)
    return ("60 -4 286 200", s)


def futon(k):
    """文字なしのオチ。0: 布団で寝ている 1: 布団に押し返されて飛び出す"""
    s = R(10, 178, 380, 34, "#FFF6DA", 14, W4) + R(18, 156, 78, 28, "#fff", 12, W4)
    if not k:
        s += CI(66, 140, 32, "#fff", W4) + L("M50 138Q56 144 62 138M72 138Q78 144 84 138", INK, 3.5) + L("M62 154Q67 158 72 154", INK, 3)
        s += P("M96 182Q92 128 150 126H360Q392 130 390 182Z", "#7FA6E0", W4) + T(112, 88, "z", 36, "#fff") + T(140, 62, "z", 48, "#fff")
    else:
        s += P("M96 182Q92 158 150 156H360Q392 158 390 182Z", "#7FA6E0", W4) + "".join(isu(112 + i * 66, 160, .9) for i in range(4))
        s += "".join(L(f"M{x} 146V104M{x-12} 118L{x} 104L{x+12} 118", GN, 7) for x in (140, 330)) + bo(236, 54, 1.45, "#fff", "M-6 -3a6 6 0 1 0 12 0a6 6 0 1 0 -12 0", UP)
    return ("4 -2 392 220", s + L("M4 -1H5M395 -1H396", "#ffffff10", 2))


def kigu():
    """イスとコップと床"""
    s = g(0, 0, L("M10 0V120M10 62H66M66 62V120", "#C98A4B", 13) + bo(40, -6, 1.05, "#fff", to.OK, "M0 6L16 24M0 6L22 16").replace("M0 26L-10 56M0 26L10 56", "M0 30H28V58"))
    s += g(150, 40, P("M0 0H64L56 80H8Z", "#EAF6FF", W4) + P("M4 26H60L56 80H8Z", "#7FC8F0", "")) + L("M206 66H246", SK, 20)
    return ("-6 -54 260 180", s)


SK = "#FFD9B8"


def hito8():
    """世界の人の群れ"""
    return ("2 0 338 202", "".join(bo(24 + i % 8 * 42, 26 + i // 8 * 66, .66) for i in range(24)))




F["neutrons"] = ("-92 -84 184 168", F["neutrons"][1])
F["fog_gap"] = ("0 0 240 180", F["fog"][1] + bo(120, 78, 1.55))
F.update({f"fuda{k}": fuda(k) for k in range(3)} | {"hikari": hikari(), "globe": ("-2 -2 124 124", globe()), "cars1": cars(0), "cars0": cars(1), "nuke0": nuke(0), "nuke1": nuke(1), "tobu": tobu(0),
    "futon0": futon(0), "futon1": futon(1), "kigu": kigu(), "hito8": hito8()})

def michi(n):
    """満席の壁と、通ろうとする3つ(体・ニュートリノ・金の膜の粒)。n本目まで出す"""
    s = R(150, 0, 74, 236, "#8C4B3A", 8, W4) + "".join(R(156, 6 + i * 56.5, 62, 53, "#FFF6DA", 6, "") + isu(157, 8 + i * 56.5, 1) for i in range(4))
    s += g(76, 12, ka.hand(), .62) + L("M48 38H10M24 24L10 38L24 52", RD, 7)
    if n > 1:
        s += L("M46 118H330M314 102L330 118L314 134", GN, 6) + CI(38, 118, 12, Y, W4)
    if n > 2:
        s += L("M56 196H330M314 180L330 196L314 212", GN, 6) + CI(36, 196, 19, N, W4) + L("M27 196H45M36 187V205", INK, 5)
    return ("0 -4 350 244", s + L("M1 -2H2M348 238H349", "#ffffff10", 2))


def suiso():
    """粒をつかまえる水そう"""
    s = P("M0 30V130Q0 152 80 152Q160 152 160 130V30Z", "#3E7FC0", W4) + E2(80, 30, 80, 20, "#8ED3F5") + "".join(CI(x, y, 7, "#F2C14E", "") for x in (16, 144) for y in (62, 88, 114))
    s += L("M52 -14L104 118", Y, 6) + P("M104 86L112 106L133 104L118 119L128 138L108 129L92 142L94 121L76 112L97 107Z", "#FFF3A8", "")
    return ("-6 -20 172 180", s)


E2 = lambda x, y, a, b, c: f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {W4}/>'
F.update({f"michi{k}": michi(k) for k in (1, 2, 3)} | {"suiso": suiso()})
if __name__ == "__main__":
    os_.RITTAI = True
    os_.main()
