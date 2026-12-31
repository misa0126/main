"""のどの交差点の回(第2版)の自作の絵。区切り表の「自作=名前」の番号に入れる。前の版の naze_nodo_figs.py の絵に、門・ふたのない人などを足す。
PYTHONPATH=. python scripts/naze_nodo_2_figs.py scripts/naze_nodo_2_scenes.txt <作業フォルダ>
色: 水色=空気、オレンジ=食べ物、薄赤=門(声帯)と危険、黄=交差点・答え"""
import importlib.util
import re
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location("nodo", Path(__file__).with_name("naze_nodo_figs.py"))
n = importlib.util.module_from_spec(spec)
spec.loader.exec_module(n)
os_, B, O, RD, Y, GY, INK, W, HOLE, SKIN = n.os_, n.B, n.O, n.RD, n.Y, n.GY, n.INK, n.W, n.HOLE, n.SKIN
tube, flow, head, one, DEFS, HB, X, fish, FB = n.tube, n.flow, n.head, n.one, n.DEFS, n.HB, n.X, n.fish, n.FB

DOOR = f'<path d="M86 196H114" stroke="#fff" stroke-width="15" stroke-linecap="round"/><path d="M86 196H114" stroke="{RD}" stroke-width="10" stroke-linecap="round"/>'
nolid = head("food", extra=DOOR)
raised = head("food", extra=f'<g transform="translate(0 -22)">{DOOR}</g>' + flow("M66 226V186", Y, 9))


def gate(open_, voice=False):
    """食べ物の道の下にぶら下がった肺と、入り口の門。水の中では閉まり、空気のときだけ開く"""
    s = DEFS + tube("M6 34H234", O, 26)
    s += f'<path d="M104 46V84Q58 92 56 128Q56 162 120 162Q184 162 184 128Q182 92 136 84V46Z" fill="{B if open_ else "#3F7F9E"}" {W}/>'
    if open_:
        s += f'<path d="M104 62L112 84M136 62L128 84" stroke="{RD}" stroke-width="10" stroke-linecap="round"/>' + flow("M30 34H104Q120 36 120 58V112", "#ffffff", 9)
    else:
        s += f'<path d="M100 64H140" stroke="#fff" stroke-width="17" stroke-linecap="round"/><path d="M100 64H140" stroke="{RD}" stroke-width="11" stroke-linecap="round"/>'
        s += "".join(f'<path d="M{x} {y}q-8 11 0 15q8 -4 0 -15Z" fill="#BFEBFF" stroke="#2B2B33" stroke-width="1.5"/>' for x, y in ((40, 25), (72, 27), (106, 26), (132, 28), (168, 26)))
    return ("0 12 240 156", s)


def voice():
    s = f'<path d="M14 40V170M106 40V170" stroke="#fff" stroke-width="16" stroke-linecap="round"/><path d="M14 40V170M106 40V170" stroke="{HOLE}" stroke-width="10" stroke-linecap="round"/>'
    s += f'<path d="M20 98Q30 90 38 98T54 96M100 98Q90 90 82 98T66 96" stroke="{RD}" stroke-width="12" fill="none" stroke-linecap="round"/>' + flow("M60 168V128", B, 14)
    s += "".join(f'<path d="M{60-r} {66-r*.2:.0f}Q60 {66-r*1.1:.0f} {60+r} {66-r*.2:.0f}" stroke="{Y}" stroke-width="6" fill="none" stroke-linecap="round"/>' for r in (16, 32, 48))
    return ("-2 0 124 182", DEFS + s)


def tadpole():
    s = DEFS + f'<path d="M124 62Q190 30 290 66Q190 104 124 92Z" fill="#8C9A5B" {W}/><ellipse cx="82" cy="78" rx="72" ry="50" fill="#6F7D45" {W}/><circle cx="40" cy="56" r="9" fill="#fff"/><circle cx="38" cy="56" r="5" fill="{INK}"/>'
    s += "".join(f'<path d="M{x} 66Q{x+9} 82 {x} 100" stroke="{B}" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in (66, 78, 90))
    s += f'<ellipse cx="126" cy="92" rx="22" ry="13" fill="#3F7F9E" {W}/><path d="M104 80V100" stroke="#fff" stroke-width="13" stroke-linecap="round"/><path d="M104 80V100" stroke="{RD}" stroke-width="8" stroke-linecap="round"/>'
    return ("-34 22 330 112", s + flow("M-26 82H22", B, 8))


# ---- 組み直し(2026年12月30日)で足した、1画面に1つの大きな図 ----
_sp = importlib.util.spec_from_file_location("ji", Path(__file__).with_name("naze_jiyuishi_figs.py"))
ji = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(ji)
sys.path.insert(0, str(Path(__file__).parent))
import zukai_e  # よその絵柄を混ぜないための、自分で描いた小さい絵
ic, man, g, R, T, CI = zukai_e.ic, ji.man, ji.g, ji.R, ji.T, ji.CI
STAND = "M0 26L-12 60M0 26L12 60", "M0 6L-24 22M0 6L24 22"
LN = lambda d, c="#fff", w=6: f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


def which():
    lab = lambda x, c, t: g(x, 0, R(-62, 0, 124, 42, c, 8, W) + T(0, 30, t, 23, INK))
    return ("-10 -6 380 176", lab(70, O, "食べ物の道") + lab(290, B, "空気の道") + g(70, 86, man(0, 0, 1, *STAND)) + g(290, 86, man(0, 0, 1, *STAND)) + T(180, 118, "？", 60, Y))


def nosignal():
    s = R(0, 0, 420, 230, "#3C4454", 14, 'stroke="#fff" stroke-width="4"') + LN("M40 40Q210 60 380 190", "#5C6678", 46) + LN("M40 190Q210 170 380 40", "#5C6678", 46)
    s += DEFS + flow("M40 40Q210 60 360 178", B, 13) + flow("M40 190Q210 170 360 54", O, 13) + CI(211, 115, 34, "none", f'stroke="{Y}" stroke-width="7"')
    s += T(92, 32, "空気", 24, B) + T(98, 222, "食べ物", 24, O)
    s += g(196, 8, R(0, 0, 84, 32, "#20242E", 14, W) + CI(18, 16, 9, "#5A6070", "") + CI(42, 16, 9, "#5A6070", "") + CI(66, 16, 9, "#5A6070", "")) + LN("M190 4L286 46M286 4L190 46", RD, 7)
    return ("-6 -6 432 242", s)


def flap():
    """気管の入り口に倒れてかぶさるふた(拡大)"""
    s = DEFS + tube("M60 120V214", B, 40) + tube("M20 40Q190 40 230 110V214", O, 34) + f'<path d="M22 112Q60 70 104 104Q92 124 58 116Q36 118 22 112Z" fill="{RD}" {W}/>'
    s += flow("M30 40Q184 44 228 110V186", "#ffffff", 9) + CI(150, 52, 13, "#E8C07A", W) + T(60, 180, "気管", 23, INK) + T(278, 176, "食道", 23, O) + T(70, 94, "ふた", 22, "#fff", extra='stroke="#1A1A22" stroke-width="5" paint-order="stroke"')
    return ("-6 12 320 214", s)


def three_nolid():
    return ("-4 -6 664 252", "".join(g(i * 226, 0, nolid.replace(DEFS, DEFS if not i else "")) for i in range(3)))


def guard_(ok):
    """門番: 声帯の門の前に立つ人。ok=むせて押し返しているところ"""
    s = R(0, 20, 34, 180, HOLE, 6, W) + R(246, 20, 34, 180, HOLE, 6, W) + R(34, 84, 104, 30, RD, 8, W) + R(142, 84, 104, 30, RD, 8, W) + T(140, 108, "声帯の門", 21, "#fff")
    s += g(140, 24, man(0, 0, .95, "M0 26L-14 58M0 26L14 58", "M0 6L-34 -4M0 6L34 -4")) + f'<path d="M118 -20Q140 -42 162 -20L158 -8H122Z" fill="#33508F" {W}/>'
    if ok:
        s += DEFS + flow("M140 200V136", B, 16) + CI(140, -66, 11, O, W) + LN("M112 -58L100 -72M168 -58L180 -72M106 -40H88M174 -40H192", Y, 6)
        return ("-6 -84 292 290", s)
    return ("-6 -48 292 254", s + T(140, 172, "この先は 肺", 22, B))


def spiracle():
    v, b = n.beetle() if isinstance(n.beetle(), tuple) else ("2 14 250 126", n.beetle())
    return ("2 6 262 160", b + LN("M152 118V138", Y, 5) + T(152, 160, "空気の穴", 21, Y))


def crowd5():
    s = "".join(ic(k, i * 142, 0, 4) for i, k in enumerate(("frog", "snake", "bird", "dog-face", "man")))
    return ("-4 -4 704 176", s + "".join(T(64 + i * 142, 164, t, 24, "#fff") for i, t in enumerate(("カエル", "ヘビ", "鳥", "犬", "人"))))


def hint():
    s = R(0, 0, 150, 190, "#2F6B4F", 6, W) + R(12, 0, 8, 190, "#1F4A37", 0, "") + T(84, 72, "種の", 32, "#F6E7B4") + T(84, 112, "起源", 32, "#F6E7B4")
    return ("-6 -6 524 202", DEFS + s + flow("M166 95H196", Y, 9) + g(226, 28, fish(gill=True, pouch=2, up=True).replace(DEFS, "")))


def gulp():
    s = R(0, 0, 330, 220, "#CDEBF8", 12, "") + f'<path d="M0 62Q20 52 41 62T82 62T124 62T165 62T206 62T248 62T289 62T330 62V208Q330 220 318 220H12Q0 220 0 208Z" fill="#2B7FA8"/>'
    s += DEFS + f'<g transform="translate(52 40) rotate(28) scale(.86)">{fish(gill=True).replace(DEFS, "")}</g>' + "".join(CI(x, y, r, "#fff", f'stroke="{B}" stroke-width="3"') for x, y, r in ((44, 40, 13), (26, 20, 8), (70, 24, 9), (112, 104, 8), (146, 122, 7)))
    return ("-4 -4 338 228", s + R(0, 0, 330, 220, "none", 12, 'stroke="#fff" stroke-width="4"'))


def wall():
    """食べ物の道の壁と血管。空気の粒から血へ"""
    s = R(0, 0, 420, 84, "#E9B98A", 0, "") + R(0, 84, 420, 26, O, 0, "") + f'<path d="M0 170Q105 140 210 168T420 164" stroke="#C93A4C" stroke-width="42" fill="none"/>'
    s = f'<defs><clipPath id="wl"><rect width="420" height="220" rx="12"/></clipPath></defs><g clip-path="url(#wl)">{R(0, 0, 420, 220, "#F2C9B4", 0, "") + s}</g>'
    s += DEFS + "".join(CI(x, 44, 21, B, W) for x in (70, 160, 250, 340)) + "".join(flow(f"M{x} 72V132", "#ffffff", 7) + CI(x, 164, 8, B, W) for x in (115, 205, 295))
    s += T(356, 104, "道の壁", 19, INK) + T(368, 172, "血", 24, "#fff") + T(28, 26, "空気", 20, INK, "start")
    return ("-4 -4 428 228", s + R(0, 0, 420, 220, "none", 12, 'stroke="#fff" stroke-width="4"'))


def pouches():
    f = lambda k: fish(gill=True, pouch=k).replace(DEFS, "")
    s = DEFS + "".join(g(0 if i % 2 == 0 else 0, i * 146, f(i)) for i in range(3)) + "".join(T(316, 88 + i * 146, t, 40, c, "start") for i, (t, c) in enumerate((("1本道", "#fff"), ("ふくらみ", B), ("袋になる", Y))))
    return ("0 4 490 428", s)


def embryo4():
    e = lambda k: n.embryo(k)[1]
    s = "".join(g(i * 128, 0, e(i)) for i in range(4)) + "".join(LN(f"M{x} 90H{x+18}M{x+18} 90l-9 -8M{x+18} 90l-9 8", "#fff", 5) for x in (92, 218, 348))
    return ("-10 -4 494 216", s + T(452, 206, "肺", 24, B) + T(60, 206, "1本の管", 21, O))


def snorkel():
    s = R(0, 0, 330, 200, "#CDEBF8", 12, "") + f'<path d="M0 60Q20 50 41 60T82 60T124 60T165 60T206 60T248 60T289 60T330 60V188Q330 200 318 200H12Q0 200 0 188Z" fill="#2B7FA8"/>'
    s += DEFS + f'<g transform="translate(34 24) rotate(17) scale(.84)">{n.fish_cross().replace(DEFS, "")}</g>' + flow("M20 22Q36 24 46 42", B, 8)
    return ("-4 -4 338 208", s + R(0, 0, 330, 200, "none", 12, 'stroke="#fff" stroke-width="4"'))


def stand2():
    f = f'<g transform="translate(140 24) rotate(90)">{fish(gill=False, pouch=2).replace(DEFS, "")}</g>'
    return ("-6 -4 470 342", DEFS + f + LN("M186 160H226M226 160l-13 -11M226 160l-13 11", Y, 8) + g(250, 34, head("pipes").replace(DEFS, ""), 1.1) + "")


def gate2():
    s = g(0, 0, gate(False)[1].replace(DEFS, "")) + g(290, 0, gate(True)[1].replace(DEFS, ""))
    return ("0 8 530 200", DEFS + s + T(120, 200, "水の中", 26, "#fff") + T(410, 200, "空気のとき", 26, B))


def lift():
    s = g(130, 96, man(0, 0, 1.4, "M0 26L-20 44L-16 60M0 26L20 44L16 60", "M0 2L-30 -10L-34 -44M0 2L30 -10L34 -44")) + R(66, -34, 128, 62, "#B98552", 5, W) + R(120, -34, 20, 62, "#E6BE8A", 0, "") + T(130, 10, "", 20)
    s += CI(130, 106, 13, RD, W) + R(206, 28, 104, 62, "#fff", 14, 'stroke="#2B2B33" stroke-width="3"') + T(258, 76, "うっ", 44, INK) + R(60, 180, 140, 10, "#5C6678", 4, "")
    return ("56 -42 262 236", s)


def vowel():
    a = f'<path d="M20 70Q20 14 96 10Q176 6 188 66Q176 128 96 124Q24 124 20 70Z" fill="{B}" {W}/>'
    i = f'<path d="M20 70Q30 48 84 54Q104 56 112 22Q160 4 188 66Q176 128 130 120Q108 84 84 88Q34 90 20 70Z" fill="{B}" {W}/>'
    return ("6 0 500 140", a + g(290, 0, i) + T(104, 88, "あ", 60, INK) + T(436, 88, "い", 60, INK))


def sandwich():
    s = "".join(R(0, y, 330, 48, c, 10, W) + T(165, y + 34, t, 27, INK) for y, c, t in ((0, B, "鼻"), (76, O, "食べ物の道"), (152, B, "肺")))
    return ("-6 -6 390 212", DEFS + s + flow("M352 24V160", Y, 11))


def mochi20():
    return ("4 6 560 292", "".join(g((i % 5) * 110, (i // 5) * 70, n.mochi()) for i in range(20)))


# ---- 仕掛けと、言葉だけの画面の代わりの絵(2026年12月31日) ----
EDGE = f'stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"'


def chizu(k):
    """のどの地図。k=0: 交わる所だけ破れて「？」 1: 食べ物の1本道がつながる 2: 上の鼻と下の肺がつながって交わる 3: 門が付く"""
    s = DEFS + f'<path d="{FACE_}" fill="{SKIN}" {W}/><circle cx="46" cy="72" r="5" fill="{INK}"/>'
    hole = lambda d, w=17: f'<path d="{d}" stroke="{HOLE}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    if k == 0:
        s += hole("M24 100Q50 88 74 88") + hole("M36 142Q54 137 72 137") + f'<path d="M100 206V240" stroke="{HOLE}" stroke-width="19"/><path d="M142 206V240" stroke="{HOLE}" stroke-width="17"/>'
        s += f'<path d="M82 92L104 84L122 92L146 86L162 104L156 126L166 150L158 176L164 196L138 200L120 194L96 202L82 184L88 160L78 138L88 116Z" fill="#20232D" stroke="#fff" stroke-width="4" stroke-dasharray="8 7" stroke-linejoin="round"/>' + T(122, 170, "？", 76, Y)
        return ("2 -4 186 248", s)
    if k == 1:
        return ("2 -4 186 248", s + hole("M36 142Q70 132 104 140Q142 150 142 190V228") + f'<path d="M142 200V240" stroke="{HOLE}" stroke-width="17"/>' + flow(n.FOOD, O, 10))
    s = head("both", mark=True)
    if k == 3:
        s += DOOR
    return ("2 -4 186 248", s)


def lung1():
    """答えの1枚: 食べ物の道の壁から生えた袋。後ろに淡い光"""
    s = f'<defs><radialGradient id="hl"><stop offset="0" stop-color="#9BE6FF" stop-opacity=".62"/><stop offset=".5" stop-color="#59C4F0" stop-opacity=".22"/><stop offset="1" stop-color="#59C4F0" stop-opacity="0"/></radialGradient></defs>' + CI(150, 150, 150, "url(#hl)", "")
    s += tube("M196 60V240", O, 22) + f'<path d="M184 104H160Q148 106 146 120Q104 126 100 168Q98 206 132 206Q170 204 170 160Q170 136 164 124H184Z" fill="{B}" {W}/>'
    return ("0 0 300 300", s)


def para():
    return ("0 0 230 130", DEFS + tube("M14 38H190", O, 22) + tube("M14 94H190", B, 22) + flow("M30 38H188", "#ffffff", 7) + flow("M30 94H188", "#ffffff", 7))


def xroad(patch=False):
    s = DEFS + tube("M14 30Q110 30 210 106", B, 24) + tube("M14 106Q110 106 210 30", O, 24)
    if not patch:
        return ("0 6 230 126", s + CI(118, 68, 30, "none", f'stroke="{Y}" stroke-width="7"'))
    pt = lambda x, y, a, c: f'<g transform="translate({x} {y}) rotate({a})">' + R(-27, -21, 54, 42, c, 5, EDGE) + LN("M-20 -14H20V14H-20Z", "#fff", 2.5).replace("/>", ' stroke-dasharray="6 5"/>') + "</g>"
    return ("0 0 230 136", s + pt(116, 68, 0, "#C98A4B") + pt(48, 32, 4, "#6E9B52") + pt(186, 46, -36, "#B8566A") + pt(52, 106, -4, "#4F77A8"))


def ring_t(x, y, k=1):
    """この回の目印: 交わる2本の道の小さい輪"""
    return g(x, y, CI(0, 0, 30, INK, f'stroke="{Y}" stroke-width="6"') + LN("M-18 -14Q0 -12 18 14", B, 8) + LN("M-18 14Q0 12 18 -14", O, 8), k)


def nenpyo(k):
    """年表。k=1: 肺ができた 2: 陸に上がった"""
    s = DEFS + flow("M10 150H640", "#ffffff", 7) + ring_t(130, 150) + g(20, 0, fish(gill=True, pouch=2).replace(DEFS, ""), .74)
    if k == 2:
        legs = "".join(f'<path d="M{x} 112Q{x-6} 134 {x-18} 142H{x+10}" stroke="#5F8494" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for x in (96, 190))
        s += ring_t(490, 150) + g(380, 0, legs + fish(gill=False, pouch=2).replace(DEFS, ""), .74)
    return ("4 0 660 186", s)


def hic():
    """ひっく: 息を吸ったとたんに、のどの門が閉まる"""
    s = g(100, 86, man(0, 0, 2.1, *STAND)) + CI(100, 80, 5, INK, "") + R(80, 92, 40, 12, RD, 6, EDGE) + LN("M58 14L42 2M100 4V-14M142 14L158 2", Y, 7)
    return ("20 -22 262 236", s + R(166, 28, 112, 56, "#fff", 14, EDGE) + T(222, 70, "ひっく", 34, INK))


def sedai(k):
    """5世代の管。少しずつ離すはずが、半分だけ切れた世代で止まる"""
    s = DEFS
    for i in range(5):
        a = tube("M78 10V150", O, 17)
        if i == 2:
            a += tube("M32 10V44", B, 17) + tube("M32 108V150", B, 17)
        else:
            a += tube("M32 10V150" if i < 2 else f"M{32 - (i - 2) * 10} 10V150", B, 17)
        if i < 2:
            a += tube("M40 76H70", B, 17 - i * 8)
        if k and i == 2:
            a += LN("M8 52L56 100M56 52L8 100", INK, 16) + LN("M8 52L56 100M56 52L8 100", RD, 10)
        s += f'<g opacity="{.25 if k and i > 2 else 1}">' + g(i * 128, 0, a) + "</g>"
    s += "".join(LN(f"M{x} 80h16m0 0l-8 -8m8 8l-8 8", "#fff", 5) for x in (98, 226))
    return ("4 -4 610 168", s)


def kirin():
    """首の長いキリン。脳から胸まで下りて戻る神経"""
    C1, C2 = "#F0C25A", "#A8692E"
    s = "".join(f'<path d="M{x} 236V322" stroke="{INK}" stroke-width="21" stroke-linecap="round"/><path d="M{x} 236V322" stroke="{C1}" stroke-width="16" stroke-linecap="round"/>' for x in (112, 140, 200, 226))
    s += f'<path d="M98 186L64 52Q30 60 16 48Q14 32 40 26L52 12L62 24Q88 24 94 52L134 172Q210 168 238 188Q250 232 226 252Q160 264 110 246Q92 226 98 186Z" fill="{C1}" stroke="#fff" stroke-width="4" stroke-linejoin="round"/>' + LN("M52 14V2M66 20V4", C2, 6) + CI(48, 38, 4.5, INK, "")
    s += "".join(f'<path d="M{x} {y}l14 -5l9 10l-8 12l-14 -3Z" fill="{C2}"/>' for x, y in ((150, 188), (180, 182), (208, 196), (160, 220), (192, 218), (216, 232)))
    s += f'<path d="M72 42Q80 60 86 84L118 190Q124 216 112 218Q102 216 100 194L76 88" stroke="{INK}" stroke-width="11" fill="none" stroke-linecap="round"/><path d="M72 42Q80 60 86 84L118 190Q124 216 112 218Q102 216 100 194L76 88" stroke="{Y}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M112 238l-14 -14q-6 -12 6 -14q6 0 8 6q2 -6 8 -6q12 2 6 14Z" fill="{RD}" {EDGE}/>'
    return ("4 -6 252 344", s)


def heiten():
    """文字なしのオチ: 胃のほうが先にシャッターを下ろす。外に餅の列"""
    s = f'<path d="M96 6V44Q92 70 60 74Q20 86 22 138Q28 206 104 208Q184 206 190 134Q192 66 150 58Q128 54 126 6Z" fill="#F0A0A8" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
    s += R(58, 96, 98, 84, "#C9CDD6", 4, EDGE) + LN("M62 110H152M62 124H152M62 138H152M62 152H152M62 166H152", "#8D94A1", 3) + R(96, 170, 22, 8, INK, 3, "")
    m = n.mochi()
    s += "".join(g(212 + (i % 4) * 62, 176 - (i // 4) * 40, m, .52) for i in range(12)) + LN("M4 212H470", "#fff", 5)
    s += LN("M34 60Q26 52 30 42M14 78Q4 74 4 62", Y, 5)
    return ("-4 0 480 222", s)


# ---- 横顔が続く所の代わりの絵(2026年12月31日) ----
def kousaten():
    """上から見た交差点。水色=空気、オレンジ=食べ物。信号はない"""
    s = '<clipPath id="kz"><rect width="440" height="250" rx="14"/></clipPath><g clip-path="url(#kz)">' + R(0, 0, 440, 250, "#3E6B4C", 0, "") + LN("M-40 60Q210 72 480 228", "#5C6678", 74) + LN("M-40 190Q210 178 480 22", "#5C6678", 74) + "</g>" + R(0, 0, 440, 250, "none", 14, W)
    s += DEFS + flow("M18 62Q210 72 410 190", B, 15) + flow("M18 188Q210 178 410 60", O, 15) + CI(222, 125, 44, "none", f'stroke="{Y}" stroke-width="9"')
    s += g(172, 6, R(0, 0, 100, 40, "#20242E", 14, W) + "".join(CI(x, 20, 11, "#5A6070", "") for x in (22, 50, 78))) + LN("M164 0L280 52M280 0L164 52", RD, 9)
    return ("-6 -8 452 264", s)


def iki():
    """息の波が、飲みこむ瞬間だけ平らになるグラフ"""
    s = LN("M10 0V170H560", "#fff", 5) + R(216, 6, 128, 160, RD, 6, 'opacity=".28"')
    s += LN("M20 84Q44 0 68 84T116 84T164 84T216 84", B, 10) + LN("M216 84H344", RD, 12) + LN("M344 84Q368 0 392 84T440 84T488 84T540 84", B, 10)
    return ("0 -8 568 186", s)


def ringo():
    """りんご。香りが上へのぼる"""
    s = f'<path d="M100 92Q70 66 38 82Q8 102 20 152Q36 208 76 208Q92 208 100 202Q108 208 124 208Q164 208 180 152Q192 102 162 82Q130 66 100 92Z" fill="#E8484F" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
    s += LN("M100 92Q98 70 108 54", "#8A5A3B", 9) + '<path d="M108 66Q126 40 156 50Q142 76 108 66Z" fill="#7CC96B" stroke="#fff" stroke-width="3"/>' + LN("M46 116Q38 134 46 154", "#FFB9BC", 8)
    s += LN("M30 60q-14 -16 0 -32t0 -32M66 50q-14 -16 0 -32t0 -32M178 40q-14 -16 0 -32t0 -32", Y, 7)
    return ("4 -24 196 240", s)


def taberu():
    """餅20個の山と、うれしそうな人"""
    m = n.mochi()
    s = "".join(g(150 + (i % 5) * 78, 152 - (i // 5) * 46, m, .68) for i in range(20)) + LN("M0 210H556", "#fff", 5)
    return ("-6 -14 568 230", s + g(66, 108, man(0, 0, 1.55, "M0 26L-14 46L-14 65M0 26L14 46L14 65", "M0 2L-28 -8L-34 -38M0 2L28 -8L34 -38")))


FACE_ = n.FACE
F = os_.FIG
F.update({
    "h_nolid": one(nolid, HB), "h_raise": one(raised, HB), "h_door": one(head("none", extra=DOOR), HB),
    "gate0": gate(False), "gate1": gate(True), "voice": voice(), "tadpole": tadpole(),
})
F.update({
    "which": which(), "nosignal": nosignal(), "flap": flap(), "three_nolid": three_nolid(), "guard": guard_(False), "guard_ok": guard_(True), "spiracle": spiracle(), "crowd5": crowd5(),
    "hint": hint(), "gulp": gulp(), "wall": wall(), "pouches": pouches(), "embryo4": embryo4(), "snorkel": snorkel(), "stand2": stand2(), "gate2": gate2(), "lift": lift(),
    "vowel": vowel(), "sandwich": sandwich(), "mochi20": mochi20(),
})
F.update({f"chizu{k}": chizu(k) for k in range(4)} | {"lung1": lung1(), "para": para(), "xroad": xroad(), "patch": xroad(True), "nen1": nenpyo(1), "nen2": nenpyo(2), "hic": hic(), "sedai0": sedai(0), "sedai1": sedai(1), "kirin": kirin(), "heiten": heiten(), "kousaten": kousaten(), "iki": iki(), "ringo": ringo(), "taberu": taberu()})
# 図の中の小さな字は外す(字幕より小さくなるため。名前は区切り表の「文字」で置く)。値は新しい表示範囲
NOJI = {"guard": "-6 -48 292 254", "flap": None, "wall": None, "pouches": "0 4 300 428", "embryo4": "-10 -4 494 186", "gate2": "0 8 530 164", "crowd5": "-4 -4 704 138"}
for _k, _v in NOJI.items():
    F[_k] = (_v or F[_k][0], re.sub(r"<text.*?</text>", "", F[_k][1], flags=re.S))
# ---- 90点未満だった画面の描き足し(2026年12月31日) ----
def saki(k):
    """0: 気管の先の肺 1: 食道の先の胃"""
    if k:
        s = f'<path d="M96 6V44Q92 70 60 74Q20 86 22 138Q28 206 104 208Q184 206 190 134Q192 66 150 58Q128 54 126 6Z" fill="#F0A0A8" {W}/>' + f'<path d="M111 -8V70" stroke="{O}" stroke-width="22" stroke-linecap="round"/><path d="M111 58V96M97 82l14 16 14 -16" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        return ("14 -22 186 236", s)
    s = "".join(f'<path d="M{100+d*18} 84Q{100+d*22} 48 {100+d*46} 46Q{100+d*92} 70 {100+d*94} 176Q{100+d*90} 208 {100+d*48} 196Q{100+d*20} 186 {100+d*18} 84Z" fill="#8FD3F2" {W}/>' for d in (-1, 1))
    return ("-2 -22 204 232", s + LN("M100 -8V74M100 70Q80 82 62 104M100 70Q120 82 138 104M62 104L46 138M62 104L70 146M138 104L154 138M138 104L130 146", B, 13))


def nin10():
    """10人のうち9人が65歳以上(つえをつく人)"""
    s = ""
    for i in range(10):
        c, x = (RD, i * 78) if i < 9 else ("#B8BEC9", i * 78 + 24)
        s += f'<path d="M{x+6} 104Q{x+2} 56 {x+(22 if i < 9 else 28)} 52Q{x+(46 if i < 9 else 54)} 56 {x+50} 104Z" fill="{c}" {W}/>' + CI(x + (38 if i < 9 else 28), 30, 19, c, W)
        if i < 9:
            s += LN(f"M{x+62} 104V64Q{x+60} 56 {x+52} 60", "#C98A4B", 5)
    return ("-4 4 794 106", s)


def naotta():
    """手術のあと: 2本に分かれて、縫い目が残る"""
    return ("0 0 110 180", tef_naoshi)


tef_naoshi = n.tube("M80 6V176", O, 18) + n.tube("M34 6V176", B, 16) + LN("M34 74V106M27 80h14M27 90h14M27 100h14M80 74V106M73 80h14M73 90h14M73 100h14", INK, 3.5)
F.update({"saki0": saki(0), "saki1": saki(1), "nin10": nin10(), "naotta": naotta()})
if __name__ == "__main__":
    os_.RITTAI = True
    os_.main()
