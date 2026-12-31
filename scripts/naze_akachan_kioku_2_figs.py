"""赤ちゃんの記憶の回(2回目)の自作の絵。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_akachan_kioku_2_figs.py scripts/naze_akachan_kioku_2_scenes.txt <作業フォルダ>
色: 黄=思い出・ケーキの家、緑=新しい神経・新しい道。部品と多くの絵は前の版 naze_akachan_kioku_figs.py を使い、家の名前と熱気球だけ変える"""
import importlib.util
import re
from pathlib import Path

spec = importlib.util.spec_from_file_location("ak", Path(__file__).with_name("naze_akachan_kioku_figs.py"))
ak = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ak)
F, W, INK, g, SK = ak.os_.FIG, ak.W, ak.INK, ak.g, ak.SK
for k in [k for k in F if k.startswith("town")]:
    vb, s = F[k]
    F[k] = (vb, s.replace("思い出の家", "ケーキの家"))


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
ic, man, R, T, CI = ji.ic, ji.man, ji.R, ji.T, ji.CI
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
    s = ic("pregnant-woman", 0, 0, 6.2) + BUB(280, 56, 82, 48, 170, 60) + T(280, 50, "同じ文章を", 24, INK) + T(280, 80, "何週間も", 24, INK)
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
    s += g(124, 26, cone, .8) + g(202, 96, cone, .8) + g(256, 34, ic("house", 0, 0, 2.6)) + f'<path d="M128 14H232L228 40H132Z" fill="{Y}" {W}/>' + T(180, 35, "工事中", 21, INK)
    return ("-6 -6 372 202", s)


def shrink():
    ar = lambda x: LN(f"M{x} 90H{x+34}M{x+34} 90l-12 -10M{x+34} 90l-12 10", "#fff", 7)
    return ("-4 -10 560 180", ic("teddy-bear", 0, 10, 4.4) + ar(150) + g(200, 14, F["machine"][1]) + ar(424) + ic("teddy-bear", 476, 78, 1.9))


def selfie():
    s = f'<ellipse cx="232" cy="98" rx="84" ry="100" fill="#C98A4B" {W}/><ellipse cx="232" cy="98" rx="70" ry="86" fill="#D7EEF8"/>' + ic("baby", 184, 52, 3) + ic("baby", 0, 60, 3.6)
    return ("-6 -30 340 236", s + BUB(66, 12, 62, 28, 60, 66) + T(66, 22, "わたし？", 24, INK))


def zoo_talk():
    s = g(60, 146, man(0, 0, 1.45, *STAND)) + g(316, 170, man(0, 0, 1, *STAND)) + BUB(96, 26, 98, 34, 70, 82) + T(96, 35, "何を見た？", 26, INK) + BUB(290, 58, 66, 46, 312, 124) + ic("elephant", 254, 22, 2.2)
    return ("-10 -14 380 254", s)


def reception():
    s = R(120, 84, 190, 96, "#B9783F", 6, W) + R(110, 72, 210, 16, "#D99A5B", 4, W) + T(215, 144, "受付 海馬", 27, "#fff") + ic("bellhop-bell", 236, 26, 1.5) + g(180, 40, man(0, 0, .85, "", "M0 6L-24 22M0 6L24 22"))
    s += g(56, 116, man(0, 0, 1, *STAND)) + g(4, 116, man(0, 0, 1, *STAND)) + g(384, 116, man(0, 0, 1, "M0 26L-20 58M0 26L20 58", "M0 6L-22 18M0 6L22 18")) + LN("M330 40H396M396 40l-13 -11M396 40l-13 11", Y, 8)
    return ("-34 -26 464 214", s)


def learn():
    s = ic("baby", 130, 62, 4.6)
    for x, y, t in ((58, 40, "歩き方"), (342, 40, "言葉"), (200, 14, "人の顔")):
        s += R(x - 56, y - 26, 112, 44, "#fff", 12, W) + T(x, y + 5, t, 25, INK)
    return ("-6 -18 412 232", s + LN("M80 64L128 96M128 96l-4 -17M128 96l-17 0M320 64L276 96M276 96l4 -17M276 96l17 0", Y, 7))


def bedtime():
    s = R(0, 110, 230, 60, "#5D8FCB", 14, W) + R(-8, 66, 16, 118, "#8A5A34", 4, W) + R(222, 96, 14, 88, "#8A5A34", 4, W) + R(12, 90, 66, 32, "#fff", 12, W) + ic("baby", 18, 58, 1.8) + g(292, 122, man(0, 0, 1.3, "M0 26L-26 34L-26 60M0 26L-14 38L-12 60", "M0 6L-28 16M0 6L20 22"))
    return ("-14 -46 366 246", s + BUB(176, 8, 92, 44, 262, 62) + T(176, 2, "今日の", 25, INK) + T(176, 32, "出来事", 25, INK))


def cake5():
    s = R(0, 0, 230, 190, "#fff", 4, 'stroke="#B8C2D0" stroke-width="2"') + R(14, 14, 202, 142, "#F4D9A6", 0, "") + ic("birthday-cake", 66, 38, 3.1) + T(115, 180, "1歳？", 23, "#7B8794")
    return ("-6 -6 262 214", s + LN("M86 172H144", RD, 5) + CI(204, 158, 34, RD, W) + T(204, 168, "5歳", 28, "#fff"))


F.update({"search": search(), "onefake": onefake(), "mirror": mirror(), "belly": belly(), "look": look(), "grandpa": grandpa(), "trio": trio(), "streets": streets(), "kouji": kouji(),
          "shrink": shrink(), "selfie": selfie(), "zoo_talk": zoo_talk(), "reception": reception(), "learn": learn(), "bedtime": bedtime(), "cake5": cake5()})
# 図の中の小さな字は外す(字幕より小さくなるため。名前は区切り表の「文字」で置く)。値は新しい表示範囲
NOJI = {"trio": "-4 -4 504 134", "look": "-6 -6 392 206", "streets": "-6 -6 510 162", "town_route": None, "town_new": None, "town_lost": None, "town_house": None, "town": None}
for _k, _v in NOJI.items():
    F[_k] = (_v or F[_k][0], re.sub(r"<text.*?</text>", "", F[_k][1], flags=re.S))
if __name__ == "__main__":
    ak.os_.main()
