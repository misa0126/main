"""No.17 赤ちゃんの記憶の自作の絵(2026年12月31日に描き直した分)。naze_akachan_kioku_2_figs.py に足す。
PYTHONPATH=. python scripts/akachan_b_figs.py scripts/naze_akachan_kioku_2_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影は使わない。名前は区切り表の文字と矢印で付ける"""
import importlib.util
from pathlib import Path


def lib(name):
    sp = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


a = lib("naze_akachan_kioku_2_figs")
os_, V, INK = a.ak.os_, dict(a.F), a.INK
FT = "font-family=\"'Noto Sans JP','Noto Sans CJK JP'\" font-weight=\"900\" text-anchor=\"middle\""
K = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round"'
T = lambda x, y, t, z, c="#fff", o=INK: f'<text x="{x}" y="{y}" font-size="{z}" {FT} fill="{c}" stroke="{o}" stroke-width="{z*.16:.0f}" paint-order="stroke" stroke-linejoin="round">{t}</text>'
R = lambda x, y, w, h, c, r=4, k=K: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {k}/>'
L = lambda d, c, w: f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+7}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def nenrei():
    """0〜8歳のものさし"""
    s = L("M30 30H770M752 16L770 30L752 44", "#fff", 7)
    for i in range(1, 9):
        s += L(f"M{40+i*85} 20V40", "#fff", 6) + T(40 + i * 85, 92, i, 46)
    return ("0 4 800 98", s)


def wakai():
    """若い神経の数。1600・290・12 の高さの棒"""
    s = ""
    for x, n in ((60, 1600), (270, 290), (480, 12)):
        h = max(n / 1600 * 250, 7)
        s += f'<rect x="{x}" y="{262-h:.1f}" width="110" height="{h:.1f}" fill="#7ED67E" stroke="#fff" stroke-width="3"/>'
    return ("0 0 650 274", s + L("M14 264H636", "#fff", 6))


def uketsuke():
    """受付の机(ベル)から、奥の本棚へ記憶のカードが移っていく"""
    s = R(20, 130, 190, 24, "#C98A4B") + R(34, 154, 162, 96, "#A9693A") + '<path d="M66 130a34 34 0 0 1 68 0Z" fill="#F2C84B" ' + K + "/>" + '<circle cx="100" cy="92" r="7" fill="#F2C84B" ' + K + "/>"
    s += R(150, 92, 42, 34, "#FFE45C") + L("M226 110Q300 40 376 90M352 88L378 91L376 64", "#fff", 7) + R(284, 66, 38, 30, "#FFE45C")
    s += R(396, 20, 200, 230, "#A9693A", 6)
    for y in (34, 106, 178):
        s += R(410, y, 172, 60, "#5B3A22", 2, "")
        for i in range(4 if y < 178 else 2):
            s += R(418 + i * 40, y + 16, 34, 42, "#FFE45C", 3, f'stroke="{INK}" stroke-width="3"')
    return ("12 12 592 246", s)


def nikki():
    """主人公の決まっていない日記"""
    s = R(10, 10, 700, 170, "#FFFDF4", 10) + R(10, 10, 44, 170, "#D9705F", 10) + "".join(f'<path d="M80 {y}H690" stroke="#CBD6E2" stroke-width="3"/>' for y in (58, 136))
    s += f'<rect x="86" y="70" width="124" height="60" rx="6" fill="#FFE1E1" stroke="#E0494B" stroke-width="5" stroke-dasharray="12 9"/>' + f'<text x="148" y="119" font-size="50" {FT} fill="#E0494B">？</text>'
    return ("4 4 712 182", s + f'<text x="446" y="119" font-size="50" {FT} fill="{INK}">がケーキを食べた</text>')


V.update({"nenrei": nenrei(), "wakai": wakai(), "uketsuke": uketsuke(), "nikki": nikki()})
if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
