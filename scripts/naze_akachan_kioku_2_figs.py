"""赤ちゃんの記憶の回(2回目)の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_akachan_kioku_2_figs.py scripts/naze_akachan_kioku_2_scenes.txt <作業フォルダ>
色: 黄=思い出・ケーキの家、緑=新しい神経・新しい道。部品と多くの絵は前の版 naze_akachan_kioku_figs.py を使い、家の名前と熱気球だけ変える"""
import importlib.util
import re
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location("ak", Path(__file__).with_name("naze_akachan_kioku_figs.py"))
ak = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ak)
F, W, INK, g, SK = ak.os_.FIG, ak.W, ak.INK, ak.g, ak.SK
for k in [k for k in F if k.startswith("town")]:
    vb, s = F[k]
    F[k] = (vb, re.sub(r"<text.*?</text>", "", s, flags=re.S))


def balloon():
    """熱気球のかごに乗った子ども(120×150)"""
    s = f'<path d="M60 4Q112 6 112 54Q108 82 76 104H44Q12 82 8 54Q8 6 60 4Z" fill="{ak.RD}" {W}/>'
    s += f'<path d="M60 4Q34 30 50 104H70Q86 30 60 4Z" fill="{ak.Y}"/><path d="M60 4Q18 24 44 104" stroke="#fff" stroke-width="3" fill="none"/><path d="M60 4Q102 24 76 104" stroke="#fff" stroke-width="3" fill="none"/>'
    s += f'<path d="M46 104L42 132M74 104L78 132" stroke="{INK}" stroke-width="2.5"/><circle cx="60" cy="122" r="10" fill="{SK}" stroke="{INK}" stroke-width="2"/><circle cx="56.500" cy="121" r="1.500" fill="{INK}"/><circle cx="63.500" cy="121" r="1.500" fill="{INK}"/><path d="M56 126Q60 129 64 126" stroke="{INK}" stroke-width="1.800" fill="none"/>'
    return s + f'<rect x="40" y="131" width="40" height="22" rx="4" fill="#B9783F" {W}/>'


F["balloon_photo"] = ("-4 -4 208 178", f'<rect width="200" height="170" fill="#fff" stroke="#B8C2D0" stroke-width="2"/><rect x="10" y="10" width="180" height="150" fill="#8CC8EE"/><path d="M10 134Q60 112 110 130Q150 118 190 132V160H10Z" fill="#6FAE62"/><ellipse cx="40" cy="42" rx="20" ry="8" fill="#fff"/><ellipse cx="166" cy="64" rx="17" ry="7" fill="#fff"/>' + g(48, 14, balloon(), .88))
F["balloon_think"] = ("-4 -4 208 178", f'<ellipse cx="100" cy="74" rx="96" ry="72" fill="#F2F6FB" {W}/><circle cx="48" cy="150" r="12" fill="#F2F6FB" {W}/><circle cx="26" cy="166" r="6" fill="#F2F6FB" {W}/>' + g(52, 6, balloon(), .84))
F["people20"] = ("-3 -3 404 132", "".join(g(i % 10 * 40, i // 10 * 70, ak.PERSON(ak.Y if i < 10 else ak.GY)) for i in range(20)))

# ---- 組み直し(2026年12月30日)で足した、1画面に1つの大きな図 ----
_sp = importlib.util.spec_from_file_location("ji", Path(__file__).with_name("naze_jiyuishi_figs.py"))
ji = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(ji)
sys.path.insert(0, str(Path(__file__).parent))
import zukai_e  # よその絵柄を混ぜないための、自分で描いた小さい絵
ic, man, R, T, CI = zukai_e.ic, ji.man, ji.R, ji.T, ji.CI
Y, RD, GN, B = ak.Y, ak.RD, "#7ED67E", "#5CC8F5"
STAND = "M0 26L-12 60M0 26L12 60", "M0 6L-24 22M0 6L24 22"
LN = lambda d, c="#fff", w=6: f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
BUB = lambda x, y, rx, ry, tx, ty: f'<path d="M{x-12} {y+ry-10}L{tx} {ty}L{x+16} {y+ry-8}Z" fill="#fff"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff"/>'
FRAME = lambda x, y, w, h, inner, c="#8CC8EE": R(x, y, w, h, "#fff", 3, 'stroke="#B8C2D0" stroke-width="2"') + R(x + 8, y + 8, w - 16, h - 16, c, 0, "") + inner


def search():
    s = F["head"][1]
    return ("-10 -6 360 170", g(0, 0, s) + g(196, 26, ic("birthday-cake", 0, 0, 3)) + T(320, 96, "？", 60, Y) + LN("M156 76H184M184 76l-11 -9M184 76l-11 9", "#fff", 6))


def onefake():
    p = lambda x, c, k: FRAME(x, 20, 118, 108, ic(k, x + 24, 38, 2.2), c)
    s = p(0, "#F4D9A6", "bicycle") + p(136, "#CFE8C0", "teddy-bear") + p(272, "#F6C7C7", "wrapped-gift") + FRAME(408, 20, 118, 108, g(436, 32, balloon(), .55))
    return ("-6 2 540 142", s + R(402, 14, 130, 120, "none", 8, f'stroke="{RD}" stroke-width="7"'))


def mirror():
    star = "M0 -46L13 -15L46 -13L20 8L29 41L0 22L-29 41L-20 8L-46 -13L-13 -15Z"
    s = R(150, 0, 150, 140, "#C98A4B", 10, W) + R(162, 12, 126, 116, "#D7EEF8", 4, "") + g(225, 72, f'<path d="{star}" fill="none" stroke="#7B8794" stroke-width="5"/>')
    s += f'<path d="M130 168H320L344 226H106Z" fill="#fff" {W}/>' + g(225, 198, f'<g transform="scale(1 .5)"><path d="{star}" fill="none" stroke="{INK}" stroke-width="5"/><path d="M-46 -13L-13 -15L0 -46L13 -15" stroke="{RD}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return ("30 -6 340 238", s + g(66, 120, man(0, 0, 1.3, "M0 26L-12 60M0 26L12 60", "M0 6L-24 22M0 6L62 34")) + LN("M146 164L206 186", "#F2C24B", 8))


def belly():
    s = ic("pregnant-woman", 0, 0, 6.2) + T(280, 50, "同じ文章を", 24, INK) + T(280, 80, "何週間も", 24, INK)
    return ("20 -4 350 208", s)


def look():
    s = FRAME(0, 0, 118, 100, ic("teddy-bear", 28, 18, 2)) + FRAME(262, 0, 118, 100, ic("wrapped-gift", 290, 18, 2), "#F6C7C7")
    s += ic("baby", 128, 96, 3.9) + LN("M150 130L104 104M104 104l4 14M104 104l14 0", Y, 7)
    return ("-6 -6 392 230", s + R(-1, -1, 120, 102, "none", 4, f'stroke="{Y}" stroke-width="7"') + T(59, 128, "見た写真", 21, Y) + T(321, 128, "別の写真", 21, "#fff"))


def grandpa():
    s = ic("old-man", 0, 40, 4.4) + BUB(270, 70, 112, 62, 146, 120) + ic("ring", 184, 34, 2.1) + ic("money-bag", 266, 30, 2.2)
    return ("-4 0 392 186", s)


def trio():
    s = ic("baby", 0, 0, 4.2) + ic("mouse-face", 180, 0, 4.2) + ic("monkey-face", 360, 0, 4.2)
    return ("-4 -4 504 178", s + T(67, 164, "人間", 26, "#fff") + T(247, 164, "ネズミ", 26, "#fff") + T(427, 164, "サル", 26, "#fff"))


def streets():
    s = g(0, 0, F["street_thin"][1]) + g(262, 0, F["street_thick"][1])
    return ("-6 -6 510 206", s + T(115, 186, "細い路地", 26, RD) + T(377, 186, "大通り", 26, Y))


def kouji():
    cone = '<path d="M20 0L38 60H2Z" fill="#FF8A3D"/><path d="M13 24H27L31 38H9Z" fill="#fff"/><rect x="-6" y="58" width="52" height="10" rx="3" fill="#D86A20"/>'
    s = R(0, 0, 360, 190, "#2F4A3E", 10, W) + LN("M0 96H128", "#7C8696", 40) + LN("M232 96H360", "#7C8696", 40) + LN("M14 96H108", Y, 7) + R(128, 60, 104, 72, "#8A6A4B", 6, W) + "".join(CI(x, y, 7, "#6B4F36", "") for x, y in ((150, 84), (186, 104), (212, 80)))
    s += g(124, 26, cone, .8) + g(202, 96, cone, .8) + g(256, 34, ic("house", 0, 0, 2.6)) + f'<path d="M128 14H232L228 40H132Z" fill="{Y}" {W}/>' + T(180, 37, "工事中", 29, INK)
    return ("-6 -6 372 202", s)


def shrink():
    ar = lambda x: LN(f"M{x} 90H{x+34}M{x+34} 90l-12 -10M{x+34} 90l-12 10", "#fff", 7)
    return ("-4 -10 560 180", ic("teddy-bear", 0, 10, 4.4) + ar(150) + g(200, 14, F["machine"][1]) + ar(424) + ic("teddy-bear", 476, 78, 1.9))


def selfie():
    s = f'<ellipse cx="232" cy="98" rx="84" ry="100" fill="#C98A4B" {W}/><ellipse cx="232" cy="98" rx="70" ry="86" fill="#D7EEF8"/>' + ic("baby", 184, 52, 3) + ic("baby", 0, 60, 3.6)
    return ("-6 -30 340 236", s + BUB(66, 12, 62, 28, 60, 66) + T(66, 22, "わたし？", 24, INK))


def zoo_talk():
    s = g(60, 146, man(0, 0, 1.45, *STAND)) + g(316, 170, man(0, 0, 1, *STAND)) + BUB(98, 22, 118, 40, 70, 88) + T(98, 36, "何を見た？", 40, INK) + BUB(300, 62, 72, 48, 316, 128) + ic("elephant", 264, 26, 2.2)
    return ("-24 -22 400 262", s)


def reception():
    s = R(120, 84, 190, 96, "#B9783F", 6, W) + R(110, 72, 210, 16, "#D99A5B", 4, W) + T(215, 144, "受付 海馬", 27, "#fff") + ic("bellhop-bell", 236, 26, 1.5) + g(180, 40, man(0, 0, .85, "", "M0 6L-24 22M0 6L24 22"))
    s += g(56, 116, man(0, 0, 1, *STAND)) + g(4, 116, man(0, 0, 1, *STAND)) + g(384, 116, man(0, 0, 1, "M0 26L-20 58M0 26L20 58", "M0 6L-22 18M0 6L22 18")) + LN("M330 40H396M396 40l-13 -11M396 40l-13 11", Y, 8)
    return ("-34 -26 464 214", s)


def learn():
    s = ic("baby", 130, 62, 4.6)
    for x, y, t in ((40, 50, "歩き方"), (360, 50, "言葉"), (200, 8, "人の顔")):
        s += R(x - 74, y - 34, 148, 58, "#fff", 12, W) + T(x, y + 9, t, 40, INK)
    return ("-24 -28 460 242", s + LN("M70 86L118 112M118 112l-6 -16M118 112l-17 2M330 86L282 112M282 112l6 -16M282 112l17 2", Y, 7))


def bedtime():
    s = R(0, 110, 230, 60, "#5D8FCB", 14, W) + R(-8, 66, 16, 118, "#8A5A34", 4, W) + R(222, 96, 14, 88, "#8A5A34", 4, W) + R(12, 90, 66, 32, "#fff", 12, W) + ic("baby", 18, 58, 1.8) + g(292, 122, man(0, 0, 1.3, "M0 26L-26 34L-26 60M0 26L-14 38L-12 60", "M0 6L-28 16M0 6L20 22"))
    return ("-14 -54 366 254", s + BUB(170, 2, 112, 52, 262, 62) + T(170, -6, "今日の", 38, INK) + T(170, 36, "出来事", 38, INK))


def cake5():
    s = R(0, 0, 230, 190, "#fff", 4, 'stroke="#B8C2D0" stroke-width="2"') + R(14, 14, 202, 142, "#F4D9A6", 0, "") + g(56, 42, cake(5), 1.18) 
    return ("-6 -6 270 220", s + CI(212, 160, 44, RD, W) + T(212, 175, "5歳", 40, "#fff"))


# ---- 仕掛けと、言葉だけの画面の代わりの絵(2026年12月31日) ----
def machi(k):
    """アルバムの左のページに入る小さな町(188×150)。k=1: ケーキの家への道 2: 緑の新しい道が増える 3・4: 道が切れて、家は残る"""
    road = lambda d, c, w: LN(d, c, w)
    s = R(0, 0, 188, 150, "#2C4438", 5, W) + road("M26 118V72H100V34H150M100 72V132M26 72V22H62", "#7C8696", 15)
    if k == 1:
        s += road("M26 112V72H100V38H140", Y, 7)
    else:
        s += road("M60 22V52H132V72M62 72V104H140V132", "#55C46A", 11)
    if k >= 3:
        s += road("M14 96H62M132 72H172V104M100 104V72M80 22H112V12M156 132H174", "#55C46A", 11) + road("M26 112V72H62V100", Y, 7) + LN("M88 42L112 66M112 42L88 66", INK, 15) + LN("M88 42L112 66M112 42L88 66", RD, 9)
    s += R(8, 110, 36, 28, "#FFF3D6", 3, W) + P_("M4 112H48L42 98H10Z", "#E08A3C") + g(128, 6, P_("M2 24L24 4L46 24Z", "#D8752E") + R(7, 24, 34, 24, "#FFF3D6", 0, W) + R(19, 32, 11, 16, "#8A5A34", 0, ""))
    return s


def arubamu(k):
    """アルバム。左=1歳のページ、右=5歳の砂場。k=0: 写真がなく「？」 1〜3: 白いページの中身は、育っていく町だった 4: 光る"""
    s = ""
    s += f'<path d="M4 12Q118 -14 230 12Q342 -14 456 12V262Q342 238 230 264Q118 238 4 262Z" fill="#8A3F42" {W}/><path d="M16 14Q124 -6 228 20V250Q124 228 16 250Z" fill="#FFFDF4"/><path d="M444 14Q336 -6 232 20V250Q336 228 444 250Z" fill="#FFFDF4"/>'
    if k == 0:
        s += R(28, 34, 188, 150, "#EDE7D8", 4, 'stroke="#A79C86" stroke-width="3.5" stroke-dasharray="9 8"') + T(122, 138, "？", 84, "#A79C86")
    else:
        s += g(28, 34, machi(k))
    s += T(122, 222, "1歳", 34, INK) + R(248, 34, 188, 150, "#fff", 3, 'stroke="#B8C2D0" stroke-width="2.5"') + R(257, 43, 170, 132, "#BFE3F5", 0, "") + P_("M257 142Q340 116 427 142V175H257Z", "#E3C48D") + CI(310, 130, 22, "#8A5A34", W) + P_("M352 112H396L390 152H358Z", "#5CC8F5") + LN("M354 112Q374 82 394 112", RD, 4.5) + T(342, 222, "5歳", 34, INK)
    if k == 4:
        s += R(23, 29, 198, 160, "none", 9, f'stroke="#FFE45C" stroke-width="9"') + "".join(P_(f"M{x} {y-16}L{x+5} {y-5}L{x+16} {y}L{x+5} {y+5}L{x} {y+16}L{x-5} {y+5}L{x-16} {y}L{x-5} {y-5}Z", "#FFE45C") for x, y in ((44, 212), (202, 212), (60, 204), (186, 204)))
    return ("-6 -14 472 290", s)


P_ = lambda d, c: f'<path d="{d}" fill="{c}" {W}/>'


def cake(n):
    """ろうそく n 本のケーキ(100×86)"""
    s = "".join(R(50 - (n - 1) * 8 + i * 16 - 3.5, 12, 7, 24, ("#FF8082", "#80D8FF")[i % 2], 2, W) + f'<path d="M{50 - (n - 1) * 8 + i * 16} -4q6 8 0 13q-6 -5 0 -13Z" fill="#FFC83D"/>' for i in range(n))
    return s + R(8, 34, 84, 46, "#A9713F", 6, W) + P_("M6 44Q6 32 18 32H82Q94 32 94 44V52Q88 62 82 53Q76 62 70 53Q63 62 56 53Q50 62 44 53Q37 62 30 53Q24 62 18 53Q12 62 6 52Z", "#FFF8E8") + R(0, 78, 100, 8, "#DDE3EA", 3, W)


def cake1():
    """1歳の誕生日。ケーキをわしづかみ"""
    s = LN("M10 226H330", "#fff", 6) + g(176, 98, cake(1), 1.46) + ic("baby", 20, 52, 5.4) + LN("M150 172Q178 160 196 150", "#F6CFA8", 17)
    return ("0 40 340 192", s + "".join(CI(x, y, r, "#fff", W) for x, y, r in ((206, 146, 9), (196, 128, 6), (160, 188, 6))))


def house1():
    """答えの1枚: 道はなくなっても残っている家だけ"""
    s = '<defs><radialGradient id="hly"><stop offset="0" stop-color="#FFF3A0" stop-opacity=".7"/><stop offset=".5" stop-color="#FFE45C" stop-opacity=".24"/><stop offset="1" stop-color="#FFE45C" stop-opacity="0"/></radialGradient></defs>' + CI(150, 150, 150, "url(#hly)", "")
    vb, t = F["house_no"]
    x, y, w, h = map(float, vb.split())
    z = 150 / h
    t = F["house_tag"][1]
    return ("0 0 300 300", s + f'<g transform="translate({150 - w * z / 2:.1f} 74) scale({z:.3f}) translate({-x} {-y})">{t}</g>')


def build_():
    """写真 → 頭の中で、乗っていない熱気球の思い出ができる"""
    s = g(0, 40, F["balloon_photo"][1], .8) + LN("M184 116H246m0 0l-13 -11m13 11l-13 11", "#fff", 8)
    return ("-8 -8 560 214", s + g(330, 142, man(0, 0, 1.4, *STAND)) + g(372, 0, F["balloon_think"][1], .84))


def slide(k):
    """同じ思い出の年齢が、大きくなって聞くと後ろへずれる。k=1: 小さいとき 2: 8年後"""
    s = LN("M10 130H590m0 0l-14 -11m14 11l-14 11", "#fff", 7) + "".join(LN(f"M{x} 120V140", "#fff", 5) for x in range(60, 560, 70))
    s += g(200, 60, man(0, 0, .8, *STAND)) + CI(200, 130, 15, Y, W)
    if k == 2:
        s += g(410, 44, man(0, 0, 1.12, *STAND)) + CI(410, 130, 15, RD, W) + f'<path d="M212 158Q305 206 398 160" stroke="{RD}" stroke-width="7" fill="none" stroke-linecap="round"/>' + LN("M398 160l-17 -1M398 160l-9 14", RD, 7)
    return ("4 4 594 196", s)


def agel(k):
    """最初の記憶は何歳か。k=1: 5歳の子に聞くと1歳半 2: 大人に聞くと3歳半"""
    s = LN("M10 190H590m0 0l-14 -11m14 11l-14 11", "#fff", 7) + "".join(LN(f"M{40 + i * 120} 180V200", "#fff", 5) for i in range(5))
    s += g(220, 62, man(0, 0, .95, *STAND)) + LN("M220 128V160m0 0l-10 -11m10 11l10 -11", Y, 7) + CI(220, 190, 15, Y, W)
    if k == 2:
        s += g(460, 48, man(0, 0, 1.4, *STAND)) + LN("M460 140V160m0 0l-10 -11m10 11l10 -11", "#fff", 7) + CI(460, 190, 15, "#fff", W)
    return ("4 0 594 210", s)


def mimi():
    """音の記憶だけが残っている耳"""
    s = f'<path d="M150 60Q96 66 94 126Q94 170 124 190Q136 200 136 220Q142 254 172 250Q204 244 202 210Q202 186 222 166Q240 146 236 112Q226 56 150 60Z" fill="{SK}" {W}/>' + LN("M122 130Q120 92 160 90Q204 90 204 126Q204 148 184 160Q170 170 172 190", "#C98F68", 8)
    return ("0 40 250 222", s + "".join(LN(f"M{66 - i * 24} {120 - i * 14}Q{50 - i * 24} 146 {66 - i * 24} {172 + i * 14}", Y, 8) for i in range(3)))


def dakko():
    s = g(90, 96, man(0, 0, 1.75, "M0 26L-12 60M0 26L12 60", "M0 6L30 24M0 6L-4 30L30 30")) + ic("baby", 104, 96, 2.3)
    return ("0 0 230 208", s + f'<path d="M196 58q-22 -20 -10 -34q10 -8 18 6q8 -14 18 -6q12 14 -10 34l-8 8Z" fill="{RD}" {W}/>'.replace("M196 58", "M190 60"))


F.update({f"al{k}": arubamu(k) for k in range(5)} | {"cake1": cake1(), "house1": house1(), "build": build_(), "slide1": slide(1), "slide2": slide(2), "agel1": agel(1), "agel2": agel(2), "mimi": mimi(), "dakko": dakko()})
F.update({"search": search(), "onefake": onefake(), "mirror": mirror(), "belly": belly(), "look": look(), "grandpa": grandpa(), "trio": trio(), "streets": streets(), "kouji": kouji(),
          "shrink": shrink(), "selfie": selfie(), "zoo_talk": zoo_talk(), "reception": reception(), "learn": learn(), "bedtime": bedtime(), "cake5": cake5()})
# 図の中の小さな字は外す(字幕より小さくなるため。名前は区切り表の「文字」で置く)。値は新しい表示範囲
NOJI = {"reception": None, "belly": "20 -4 150 208", "trio": "-4 -4 504 134", "look": "-6 -6 392 206", "streets": "-6 -6 510 162", "town_route": None, "town_new": None, "town_lost": None, "town_house": None, "town": None}
for _k, _v in NOJI.items():
    F[_k] = (_v or F[_k][0], re.sub(r"<text.*?</text>", "", F[_k][1], flags=re.S))
# ---- 90点未満だった画面の描き足し(2026年12月31日) ----
def sunaba():
    """砂場の思い出を思いうかべる大人"""
    s = BUB(176, 62, 104, 62, 78, 112) + f'<path d="M96 100Q176 84 256 100L240 112Q176 124 112 112Z" fill="#E7C27E" {W}/>' + ic("baby", 132, 26, 2.7)
    s += f'<path d="M206 62H246L240 98H212Z" fill="{RD}" {W}/>' + LN("M206 62Q226 34 246 62", "#fff", 4)
    return ("0 -6 290 226", g(48, 136, man(0, 0, 1.35, *STAND)) + s)


def fueru():
    """頭の中の海馬から、新しい神経が生まれる"""
    s = g(0, 0, F["head"][1], 1.15) + LN("M186 88H246M230 72L246 88L230 104", "#fff", 8)
    for x, y, k in ((262, 6, .72), (372, 26, .9), (286, 92, .62)):
        s += g(x, y, F["nerve_new"][1], k)
    return ("-10 -10 540 200", s)


def otona():
    """大人の頭と、分からない増える量"""
    s = g(0, 0, F["head"][1], 1.0) + LN("M160 78H204M192 66L204 78L192 90", "#fff", 7) + g(212, 22, F["nerve_new"][1], .74)
    return ("-10 -6 430 164", s + T(366, 118, "?", 120, Y))


F.update({"sunaba": sunaba(), "fueru": fueru(), "otona": otona()})
if __name__ == "__main__":
    ak.os_.RITTAI = True
    ak.os_.main()
