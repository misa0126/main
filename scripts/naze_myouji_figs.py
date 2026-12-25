"""苗字の回の自作の絵(平らなイラスト)と地図。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_myouji_figs.py scripts/naze_myouji_scenes.txt <作業フォルダ> [Natural Earth を置くフォルダ]
色: 黄=苗字の名札、水色=苗字なしで平気、薄赤=国の都合。部品は naze_majogari_figs.py(人・家)と naze_osu_figs.py(書き出し)を使う"""
import importlib.util, shutil, subprocess
from pathlib import Path

FONT = Path.home() / ".fonts" / "NotoSansJP-Black.ttf"  # 絵の中の字を、図解の文字と同じ字体にする
if not FONT.exists():
    FONT.parent.mkdir(exist_ok=True)
    shutil.copy(Path(__file__).parents[1] / "material_collector/zukai_assets/NotoSansJP-Black.ttf", FONT)
    subprocess.run(["fc-cache", "-f"], check=False)


def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    m = importlib.util.module_from_spec(spec)
    m.lines_only = True
    spec.loader.exec_module(m)
    return m


mj = load("naze_majogari_figs")
os_, P, L, CI, g, one, woman, man, face, row = mj.os_, mj.P, mj.L, mj.CI, mj.g, mj.one, mj.woman, mj.man, mj.face, mj.row
B, RD, Y, GN, PU, GY, INK, SKIN, WOOD, CL = mj.B, mj.RD, mj.Y, mj.GN, mj.PU, mj.GY, mj.INK, mj.SKIN, mj.WOOD, mj.CLOTHES
T = lambda x, y, s, size=20, c=INK, a="middle", extra="": f'<text x="{x}" y="{y}" font-family="Noto Sans JP" font-weight="900" font-size="{size}" text-anchor="{a}" fill="{c}" {extra}>{s}</text>'
R = lambda x, y, w, h, c, r=0, extra=mj.pk.W: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {extra}/>'


def tag(s, w=None, c=Y, size=30):
    """ひもの付いた名札"""
    w = w or max(96, len(s) * size + 34)
    t = L(f"M{w/2-18} 16L{w/2} -8L{w/2+18} 16", "#fff", 5) + R(0, 14, w, 56, "#FFFDF4", 9) + R(0, 14, w, 13, c, 6, "")
    return (f"-3 -12 {w+6} 86", t + (T(w / 2, 59, s, size) if s else ""))


def small_tag(w=30, c=Y):
    return R(-w / 2, 0, w, 13, "#FFFDF4", 2.5, 'stroke="#2B2B33" stroke-width="1"') + R(-w / 2, 0, w, 4, c, 2, "") + L(f"M{-w/2+5} 8.5H{w/2-5}", INK, 2)


def hair(m, c="#4B3527", long=False):
    """今の人(帽子なし)の髪"""
    return P("M11 15Q10 1 25 1Q40 1 39 15Q34 8 25 9Q16 8 11 15Z", c) + (P("M11 12Q6 26 11 34L16 30Q12 22 13 12ZM39 12Q44 26 39 34L34 30Q38 22 37 12Z", c) if long else "")


def guy(c, h="#C9A25A", m="ok", legs="#46536E"):
    return P("M10 34Q10 29 25 29Q40 29 40 34L42 74H8Z", c) + P("M11 74H23V103H11ZM27 74H39V103H27Z", legs) + face(m) + hair(m, h)


def lady(c, h="#C9A25A", m="ok"):
    return P("M13 30Q8 56 6 84H44Q42 56 37 30Z", c) + P("M15 84H23V103H15ZM27 84H35V103H27Z", SKIN) + (P("M10 14Q4 30 10 40H16V14ZM40 14Q46 30 40 40H34V14Z", h)) + face(m) + hair(m, h)


def lon(c, top, h="#2B2B33", up=False):
    """ミャンマーのロンジー(長い腰布)の人"""
    s = P("M11 34Q11 29 25 29Q39 29 39 34L41 62H9Z", top) + P("M9 60H41L38 102H12Z", c) + L("M10 72H40M11 84H39", "#ffffffaa", 2)
    return s + (P("M10 14Q4 28 10 38H16V14ZM40 14Q46 28 40 38H34V14Z", h) if up else "") + face() + hair("ok", h) + (CI(38, 6, 4, "#FF9EB5") if up else "")


def miller(c="#8FA3C7"):
    s = man(c) + P("M14 40H36L39 74H11Z", "#fff") + P("M9 11Q6 -4 18 -4Q25 -10 32 -4Q44 -4 41 11Z", "#fff")
    return s + g(44, 66, P("M4 6Q-2 20 2 38H30Q34 20 28 6L22 0H10Z", "#F0E4C8") + L("M8 6H24", WOOD, 3) + T(16, 28, "粉", 14))


def baker():
    s = man("#C98A5E") + P("M14 40H36L39 74H11Z", "#fff") + P("M10 11L8 -4Q6 -14 16 -13Q25 -20 34 -13Q44 -14 42 -4L40 11Z", "#fff")
    return s + g(42, 48, P("M0 14Q0 0 24 0Q44 0 44 14Q44 24 22 24Q0 24 0 14Z", "#D9963F") + L("M12 6L16 16M22 4L26 16M32 6L35 15", "#8A5A2B", 2.5))


def soldier():
    """明治の兵隊さん(紺の軍服。武器は持たせない)"""
    s = P("M10 34Q10 29 25 29Q40 29 40 34L42 74H8Z", "#2F3F66") + P("M11 74H23V103H11ZM27 74H39V103H27Z", "#E9E4D6") + face("flat")
    s += P("M10 11Q10 -3 25 -3Q40 -3 40 11Z", "#2F3F66") + P("M9 7H41V12H9Z", RD, "") + P("M12 12.5H38L35 14.5H15Z", INK, "") + CI(25, 4, 3, Y, "")
    return s + "".join(CI(25, y, 2.2, Y, "") for y in (40, 49, 58, 67)) + L("M9 66H41", "#6B4A2E", 4)


def official_j():
    """江戸の役人(かみしも)"""
    s = P("M12 34Q4 66 4 104H46Q46 66 38 34Z", "#5E6B85") + P("M0 34L20 30L25 46L30 30L50 34L42 58H8Z", "#3E4A66") + face("flat")
    return s + P("M12 14Q11 3 18 4L18 9H32V4Q39 3 38 14Z", INK) + P("M20 -2H30V6H20Z", INK) + L("M10 72H40", "#fff", 3)


def grandpa():
    return man("#8E97A8") + P("M16 19Q14 40 25 42Q36 40 34 19Q25 27 16 19Z", "#EDEDED")


def village():
    """小さな村。家6軒と人"""
    s = P("M0 96Q90 74 180 88T330 92V150H0Z", "#6E9A55") + P("M0 128Q90 112 170 128T330 122V150H0Z", "#6DB6DE")
    for x, y, k, c in ((14, 28, .75, "#E9D5B0"), (74, 12, .75, "#F0DDBA"), (136, 24, .75, "#E9D5B0"), (198, 10, .75, "#F0DDBA"), (258, 26, .75, "#E9D5B0")):
        s += g(x, y, mj.house(8, 42, c), k)
    for i, x in enumerate((40, 92, 150, 206, 262)):
        s += g(x, 78, (man if i % 2 else woman)(CL[i]), .4)
    return ("0 0 330 150", '<clipPath id="vv"><rect x="0" y="-10" width="330" height="160" rx="16"/></clipPath><g clip-path="url(#vv)">' + s + "</g>")


def houses(n, w=44):
    s = "".join(g(i * w, 0, (P("M3 20L20 4L37 20V42H3Z", Y if i == 0 else "#9AA3B2") + P("M0 21L20 2L40 21L36 25L20 9L4 25Z", "#C98A2B" if i == 0 else "#6F7888") + P("M15 28H25V42H15Z", "#5A4636", ""))) for i in range(n))
    return (f"-3 -3 {n*w+2} 50", s)


def tags6():
    s = ""
    for i, n in enumerate(("ジョン", "ウィリアム", "トーマス", "ロバート", "リチャード", "ヘンリー")):
        s += g(i % 3 * 172, i // 3 * 84, R(0, 0, 160, 70, "#FFFDF4", 9) + R(0, 0, 160, 14, B, 6, "") + T(80, 52, n, 28))
    return ("-3 -3 510 160", s)


def paper(rows, title=None, hot=None, size=21, w=190):
    s = R(0, 0, w, 178, "#FBF3DF", 6) + "".join(L(f"M14 {52+i*30}H{w-14}", "#C9B58A", 1.5) for i in range(5))
    for i, r in enumerate(rows):
        s += T(w / 2, 44 + i * 30, r, size, "#C23B3B" if hot and i in hot else INK)
    return (f"-3 -3 {w+6} 184", s)


def johns():
    return ("-4 -20 330 130", "".join(g(i * 66, 0, man(CL[i % 5]) + L("M52 -2" , "#fff", 1)) for i in range(5)))


def tagged(n=5, on=True):
    if not on:
        return (f"-4 -4 {n*62} 112", "".join(g(i * 62, 0, P("M10 34Q10 29 25 29Q40 29 40 34L42 74H8Z", "#9AA3B2") + P("M11 74H23V103H11ZM27 74H39V103H27Z", "#808A9B") + CI(25, 16, 13, "#B4BCC9") + T(25, 23, "?", 19)) for i in range(n)))
    return (f"-4 -4 {n*62} 112", "".join(g(i * 62, 0, (man if i % 2 else woman)(CL[i]) + g(25, 44, small_tag(28))) for i in range(n)))


def town(ch):
    s = g(0, 14, mj.house(8, 42, "#F0DDBA"), .8) + g(116, 14, mj.house(8, 42, "#E9D5B0"), .8) + g(52, 0, mj.house(8, 42, "#FFF0CC"))
    return ("-2 -2 188 92", s + CI(92, 56, 19, Y) + T(92, 66, ch, 28))


def speech():
    s = g(28, 0, lady("#C65B6E")) + R(10, 58, 86, 54, WOOD, 5) + R(4, 52, 98, 12, "#C98F52", 4) + L("M62 52V36", GY, 4) + CI(62, 32, 6, "#4A5060")
    for i, x in enumerate((4, 40, 78)):
        s += CI(x + 12, 132, 11, "#4A5060") + P(f"M{x-6} 156Q{x+12} 134 {x+30} 156Z", "#4A5060")
    return s


def stay():
    """まわりの国は苗字(黄の名札)、アイスランドだけ名前のまま(水色)"""
    s = "".join(g(i * 66, 0, man(CL[i % 5]) + (g(25, 44, small_tag(28)) if i != 2 else "")) for i in range(5))
    return ("-6 -10 330 122", R(122, -8, 74, 118, B, 14, 'opacity=".45"') + s)


def chain6():
    s = "".join(g(i * 74, 0, (man if i else guy)(CL[i % 5]) if i else man(CL[0])) + (L(f"M{i*74+52} 50H{i*74+66}M{i*74+66} 50l-6 -5M{i*74+66} 50l-6 5", "#fff", 4) if i < 5 else "") for i in range(6))
    return ("-4 -4 432 112", s)


def disc():
    s = CI(70, 78, 62, "#8B2E34", 'stroke="#fff" stroke-width="4"') + CI(70, 78, 53, "#8B2E34", 'stroke="#E9C9A0" stroke-width="2"') + CI(70, 27, 6, INK, "") + L("M70 27Q52 0 20 -6M70 27Q88 0 120 -6", "#E9D5B0", 4)
    s += P("M50 64L54 46L62 56L70 42L78 56L86 46L90 64Z", "#E9C9A0", "")
    return s + T(70, 97, "E7-551", 26, "#F6E3C8")


def saito():
    return ("-3 -3 470 116", "".join(g(i * 118, 0, R(0, 0, 106, 106, "#FBF3DF", 8) + T(53, 80, c, 76)) for i, c in enumerate("斉斎齊齋")))


def noble():
    """モンゴルの貴族(帽子と長い服)"""
    s = P("M12 34Q0 70 2 104H48Q50 70 38 34Z", "#A6493F") + P("M12 34L30 52L38 34L25 30Z", "#7A2F2A") + L("M5 72H45", Y, 7) + face("flat")
    return s + P("M6 13Q25 4 44 13L38 6Q25 -8 12 6Z", "#4B3527") + P("M14 5Q25 -16 36 5Q25 -2 14 5Z", "#C98A2B") + CI(25, -10, 3.5, RD)


def flowers():
    s = ""
    for r in range(3):
        for i in range(12 + r):
            x, y = 12 + i * 40 - r * 20, r * 44
            s += g(x, y, P("M10 34Q4 60 2 74H48Q46 60 40 34Z", ("#C65B6E", "#4F7FB0", "#6E9A55", "#8E5FA8")[(i + r) % 4]) + face() + hair("ok", "#2B2B33", True) + CI(37, 5, 6.5, Y), .84)
    return ("-20 -6 530 160", s)


def idcard():
    s = R(0, 0, 300, 178, "#F3D9DE", 12) + R(0, 0, 300, 30, "#D98A98", 12, "") + T(150, 23, "身分証", 19, "#fff") + R(16, 46, 74, 92, "#DDE6F2", 5) + g(28, 52, lon("#8E5FA8", "#fff", up=True).split("M9 60")[0] if 0 else face() + hair("ok", "#2B2B33") + P("M8 48Q8 32 25 32Q42 32 42 48V56H8Z", "#8E5FA8"), 1)
    s += T(104, 64, "番号", 16, "#8A5560", "start") + T(104, 88, "12/○○○(N)123456", 19, INK, "start") + T(104, 118, "お父さんの名前", 16, "#8A5560", "start") + T(104, 143, "バ・カウン", 21, INK, "start")
    return ("-3 -3 306 184", s)


def kenni():
    """10けたの番号。最初の6けたが生年月日(例の数字)"""
    s = "".join(R(i * 46 + (16 if i > 5 else 0), 0, 40, 56, "#BFEFFF" if i < 6 else "#FFFDF4", 6) + T(i * 46 + 20 + (16 if i > 5 else 0), 41, d, 34) for i, d in enumerate("1203754569"))
    return ("-3 -3 482 92", s + L("M2 66H272", B, 4) + T(137, 87, "生年月日", 19, "#BFEFFF", extra='stroke="#1c2530" stroke-width="4" paint-order="stroke"'))


def form():
    s = R(0, 0, 320, 200, "#F7F9FC", 10) + T(20, 34, "申込書", 22, INK, "start")
    s += T(20, 74, "苗字(必須)", 17, "#C23B3B", "start") + R(20, 82, 280, 34, "#FFE3E3", 5, 'stroke="#E8303A" stroke-width="4"')
    return ("-3 -3 326 206", s + T(20, 146, "名前", 17, INK, "start") + R(20, 154, 280, 34, "#fff", 5, 'stroke="#9AA3B2" stroke-width="2"') + T(32, 179, "オーラヴル", 20, INK, "start"))


def visa(full):
    s = R(0, 0, 420, 150, "#E8EEF7", 10) + T(20, 42, "苗字", 20, INK, "start") + R(110, 16, 290, 40, "#fff", 5, f'stroke="{RD}" stroke-width="4"') + T(126, 45, "タント", 25, INK, "start")
    s += T(20, 112, "下の名前", 18, INK, "start") + R(110, 86, 290, 40, "#fff", 5, 'stroke="#9AA3B2" stroke-width="2"')
    return ("-3 -3 426 156", s + (T(126, 115, "名前不明(FNU)", 25, "#C23B3B", "start") if full else ""))


def pear():
    return P("M50 22Q66 22 70 44Q92 58 88 84Q82 112 50 112Q18 112 12 84Q8 58 30 44Q34 22 50 22Z", "#D9C35A") + L("M50 22Q48 8 56 0", WOOD, 5) + P("M54 12Q70 -2 84 8Q72 22 54 12Z", GN) + "".join(CI(x, y, 1.8, "#A98F2E", "") for x, y in ((34, 70), (48, 58), (62, 74), (40, 92), (66, 94), (54, 84), (26, 84), (74, 82))) + P("M24 70Q26 58 36 54", "none", 'stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"')


def bigdot():
    """アイスランドの丸(極小)の約125倍の広さの丸"""
    return CI(100, 100, 98, B)


def cross():
    vb, s = tag("苗字")
    return ("-3 -12 102 90", s + mj.pk.CROSS(48, 40, 24))


def cut():
    vb, a = tag("ソー", 104, "#fff")
    _, b = tag("ティン", 124, "#fff")
    return ("-3 -14 262 90", a + g(134, 0, b) + L("M119 -8V74", RD, 4))


T3 = lambda s, w: (lambda t: (f"-3 9 {w+6} 66", t[1]))(tag(s, w, Y, 28))
S1 = "-2 -4 54 110"
os_.FIG.clear()
os_.FIG.update({
    "tag": tag("苗字"), "tag_uchu": tag("宇宙霊夢"), "tag_empty": tag("", 150), "tag_moston": tag("モストン"), "tag_tegara": tag("手柄"), "tag_tekitou": tag("適藤"), "tag_cross": cross(), "tag_cut": cut(),
    "tag_s": T3("○○", 130), "tag_m": T3("○○○○○○○", 270), "tag_l": T3("○○○○○○○○○○○○○", 440),
    "family": row([guy("#4F7FB0"), lady("#C65B6E"), g(4, 14, guy("#6E9A55"), .86), g(4, 22, lady("#E0A24A"), .78)], 58),
    "dad": one(guy("#4F7FB0"), S1), "mom": one(lady("#C65B6E"), S1), "son": one(guy("#6E9A55", "#E2C274"), S1), "daughter": one(lady("#E0A24A", "#E2C274"), S1), "kid": one(guy("#8E5FA8", "#E2C274"), S1),
    "dad_m": one(lon("#4F7FB0", "#F3EFE4"), S1), "mom_m": one(lon("#B0506E", "#F7D7DE", up=True), S1), "kid_m": one(lon("#6E9A55", "#fff"), S1),
    "soldier": one(soldier(), "-2 -8 54 114"), "speech": one(speech(), "-6 -2 118 158"), "bigdot": one(bigdot(), "0 0 200 200"),
    "village": village(), "miller": one(miller(), "-2 -12 82 118"), "baker": one(baker(), "-2 -20 92 126"), "shorty": one(g(0, 38, man("#7FA36B"), .62) + L("M44 40V100M38 40H50M38 100H50", Y, 4), "-14 -4 70 110"),
    "man1": one(man(CL[0]), S1), "man2": one(man(CL[2]), S1), "man3": one(man(CL[1]), S1), "grandpa": one(grandpa(), S1), "official": one(mj.official(), "0 -6 70 112"),
    "stay": stay(), "tags6": tags6(), "johns": johns(), "chain6": chain6(), "h3": houses(3), "h5": houses(5), "h10": houses(10),
    "list1": paper(["ジョン"] * 5), "list2": paper(["ジョン・ミラー", "ジョン・ショート", "ジョン・ヒル", "ジョン・クック", "ジョン・テイラー"], size=19), "list3": paper(["田中 太郎", "? 次郎", "鈴木 一郎", "? 三郎", "? 太郎"], hot=(1, 3, 4)),
    "list4": paper(["ボルジギン"] * 5, hot=range(5)), "shadows": tagged(on=False), "tagged": tagged(), "same": ("-4 -4 330 112", "".join(g(i * 66, 0, lady(c, "#2B2B33") if i % 2 else guy(c, "#2B2B33")) for i, c in enumerate(CL))),
    "town_a": town("A"), "town_b": town("B"), "town_c": town("C"), "disc": one(disc(), "4 -10 132 154"), "official_j": one(official_j(), "-2 -6 54 112"), "saito": saito(), "noble": one(noble(), "-2 -16 54 122"),
    "flowers": flowers(), "idcard": idcard(), "kenni": kenni(), "form": form(), "visa1": visa(False), "visa2": visa(True), "pear": one(pear(), "4 -6 92 122"),
})


def map_two(path, ne):
    """アイスランドとミャンマーだけ水色の地図"""
    import math
    sk = mj.pk.load("naze_shikai_figs")
    q, lon0, lat0, deg = sk.Q, 42.0, 36.0, 82
    img, dr = sk.new((24, 34, 50), (24, 34, 50))
    s, k = sk.H * q / deg, .95
    pt = lambda p: ((p[0] - lon0) * k * s + sk.W * q / 2, (lat0 - p[1]) * s + sk.H * q / 2)
    for f in sk.load(ne, "ne_50m_admin_0_countries"):
        a = f["properties"]["ADMIN"]
        for po in sk.polys(f["geometry"]):
            xy = [pt(p) for p in po[0]]
            dr.polygon(xy, fill=(92, 200, 242) if a in ("Iceland", "Myanmar") else (84, 92, 100))
            dr.line(xy + xy[:1], fill=(36, 46, 60), width=2 * q)
    sk.save(img, path)
    for n, lo, la in (("アイスランド", -18.5, 65), ("ミャンマー", 96, 21)):
        x, y = pt((lo, la))
        print(n, "位置=%.1f,%.1f" % (11 + 78 * x / (sk.W * q), 71.8 * y / (sk.H * q)))


os_.MAPS = {"map_two": map_two}
if __name__ == "__main__":
    os_.main()
