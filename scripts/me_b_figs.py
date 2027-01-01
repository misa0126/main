"""No.6 目の穴の自作の絵(2027年1月1日に描き直した分)。naze_me_no_ana_figs.py に足す。
PYTHONPATH=. python scripts/me_b_figs.py scripts/naze_me_no_ana_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。名前は区切り表の文字と矢印で付ける"""
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("me", Path(__file__).with_name("naze_me_no_ana_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, INK = n.os_, "#23262E"
V = dict(getattr(n, "F", None) or getattr(n, "V", None) or os_.FIG)
BL, OR, YE, PK = "#7FD4F5", "#FFB347", "#FFE45C", "#FF8082"
K = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
LL = lambda d, c, w=6, e="": (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
                              f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>')

# マリオットの実験: 2つの白い印と、片目で見ながら下がる人の顔
V["mari"] = ("0 0 640 250", LL("M140 74L520 128", "#fff", 5) + LL("M140 178L520 132", PK, 5, 'stroke-dasharray="14 16"')
    + f'<path d="M30 20L150 6V244L30 230Z" fill="#3B4468" {K}/><ellipse cx="92" cy="74" rx="13" ry="17" fill="#fff"/><ellipse cx="92" cy="178" rx="13" ry="17" fill="#fff"/>'
    + f'<circle cx="570" cy="128" r="58" fill="#FFE3C8" {K}/><path d="M514 116a58 58 0 0 1 112 0q-20 -24 -56 -24t-56 24Z" fill="#8A5A3B" {K}/>'
    + f'<circle cx="546" cy="130" r="7" fill="{INK}"/><path d="M580 130q10 8 20 0M556 158q12 8 24 0" fill="none" {K}/>')


def bust(head):
    s = f'<path d="M14 236Q20 150 90 146H150Q220 150 226 236Z" fill="#9C2F3C" {K}/><path d="M90 146L120 214L150 146Z" fill="#fff" {K}/><path d="M104 150h32v26h-32z" fill="#fff" {K}/>'
    if head:
        s += f'<path d="M58 150Q40 20 120 14Q200 20 182 150Q160 166 152 120H88Q80 166 58 150Z" fill="#4A3527" {K}/><ellipse cx="120" cy="90" rx="37" ry="46" fill="#FFE3C8" {K}/>'
        s += f'<circle cx="106" cy="86" r="5" fill="{INK}"/><circle cx="134" cy="86" r="5" fill="{INK}"/><path d="M108 112q12 8 24 0" fill="none" {K}/>'
    else:
        s += f'<ellipse cx="120" cy="86" rx="56" ry="62" fill="none" stroke="{PK}" stroke-width="6" stroke-dasharray="14 12"/>'
    return ("8 4 224 236", s)


V["bust1"], V["bust0"] = bust(True), bust(False)

# 別々の道から、同じ頂上(よく似た目)へ登る
V["yama"] = ("0 0 640 300", f'<path d="M20 290L320 60L620 290Z" fill="#5C9A6B" {K}/><path d="M232 128L320 60L408 128L372 142L340 122L304 146L270 122Z" fill="#fff" {K}/>'
    + LL("M70 284Q190 268 176 214T262 158Q300 140 306 84", BL, 9) + LL("M570 284Q440 274 462 220T380 160Q340 136 334 84", OR, 9)
    + f'<g transform="translate(320 36) scale(1)"><path d="M-58 0Q0 -48 58 0Q0 48 -58 0Z" fill="#fff" {K}/><circle r="19" fill="#7A4A2B" {K}/><circle r="8" fill="{INK}"/></g>')

# 鏡の中の目と、横から見た目
frame = f'<rect x="8" y="8" width="344" height="204" rx="26" fill="#B5793F" {K}/><rect x="30" y="30" width="300" height="160" rx="14" fill="#CDEBF7" {K}/>'


def me(x, dx, k=1.0):
    return f'<g transform="translate({x} 110) scale({k})"><path d="M-60 0Q0 -50 60 0Q0 50 -60 0Z" fill="#fff" {K}/><circle cx="{dx}" r="22" fill="#7A4A2B" {K}/><circle cx="{dx}" r="10" fill="{INK}"/></g>'


V["kagami"] = ("4 4 352 212", frame + me(108, 0) + me(252, 0))
V["yoko"] = ("36 34 288 152", me(108, 16) + me(252, 16) + LL("M130 172H230M214 160L232 172L214 184M146 160L128 172L146 184", YE, 5))


# 秒針のフィルム: 2こまはぶれ、残りは時計
def film(ume):
    s = f'<rect x="4" y="4" width="672" height="176" rx="10" fill="#2D3140" {K}/>'
    s += "".join(f'<rect x="{18+i*26}" y="{y}" width="14" height="12" rx="3" fill="#E9ECF2"/>' for i in range(25) for y in (12, 160))
    for i in range(4):
        x = 92 + i * 165
        if i < 2 and not ume:
            s += f'<rect x="{x-74}" y="34" width="148" height="116" rx="6" fill="#8C93A3"/>' + "".join(f'<path d="M{x-62} {50+j*17}H{x+62-j%2*26}" stroke="#B9BFCB" stroke-width="8" stroke-linecap="round"/>' for j in range(6))
        else:
            s += f'<rect x="{x-74}" y="34" width="148" height="116" rx="6" fill="{YE if i < 2 else "#DDF1FA"}"/><circle cx="{x}" cy="92" r="46" fill="#fff" {K}/><path d="M{x} 92V62M{x} 92L{x+18} 104" {K} fill="none"/><path d="M{x} 92L{x+30} 70" stroke="#E5484D" stroke-width="5" stroke-linecap="round"/>'
    return ("0 0 680 184", s)


V["film0"], V["film1"] = film(False), film(True)

# 穴のあいたお財布から落ちるお札
V["saifu"] = ("0 0 300 250", "".join(f'<g transform="translate({x} {y}) rotate({r})"><rect x="-40" y="-20" width="80" height="40" rx="4" fill="#BFE3B4" {K}/><circle r="11" fill="#6DAE62"/></g>' for x, y, r in ((110, 196, -14), (196, 222, 12)))
    + f'<path d="M40 60H260Q284 180 226 176H74Q16 180 40 60Z" fill="#E0567A" {K}/><rect x="36" y="40" width="228" height="26" rx="12" fill="#E8C55A" {K}/><circle cx="138" cy="30" r="13" fill="#E8C55A" {K}/><circle cx="162" cy="30" r="13" fill="#E8C55A" {K}/>'
    + f'<ellipse cx="150" cy="150" rx="46" ry="21" fill="{INK}"/><path d="M110 138l12 8l10 -12l14 10l16 -12l12 12l16 -8" fill="none" stroke="#fff" stroke-width="3"/>')

if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
