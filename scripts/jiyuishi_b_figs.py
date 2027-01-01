"""No.11 準備電位の自作の絵(2027年1月1日に描き直した分)。naze_jiyuishi_figs.py に足す。
PYTHONPATH=. python scripts/jiyuishi_b_figs.py scripts/naze_jiyuishi_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。名前は区切り表の文字と矢印で付ける"""
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("jiyu", Path(__file__).with_name("naze_jiyuishi_figs.py"))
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


# 脳の坂と時間の軸。横640で、0.55秒前=170、0.2秒前=412、動く=550
saka = "M30 196Q60 190 90 198T150 194Q260 190 350 140T550 34"
jiku = LL("M24 250H616", "#fff", 5) + "".join(f'<path d="M{x} 236V264" stroke="#fff" stroke-width="6"/>' for x in (170, 412, 550))
V["saka0"] = ("0 0 640 280", jiku + LL(saka, BL, 8) + LL("M550 30V250", "#fff", 4, 'stroke-dasharray="10 12"'))
V["saka1"] = ("0 0 640 280", jiku + LL(saka, BL, 8) + LL("M550 30V250", "#fff", 4, 'stroke-dasharray="10 12"') + LL("M412 60V250", YE, 6) + f'<circle cx="412" cy="250" r="14" fill="{YE}" {K}/>')
V["saka2"] = ("0 0 640 280", f'<rect x="30" y="206" width="382" height="40" fill="#6FD08C" opacity=".85"/><rect x="412" y="206" width="138" height="40" fill="{PK}" opacity=".9"/>' + jiku + LL(saka, BL, 8) + LL("M412 60V250", YE, 6))


def suna(h):
    """砂浜を横から見た図。赤い旗の線を、波がこえるか"""
    w = f"M4 216Q70 {196-h*.2:.0f} 130 {200-h*.5:.0f}Q196 {190-h:.0f} {250+h*1.1:.0f} {196-h*.9:.0f}Q{236+h*1.3:.0f} {206-h*.5:.0f} {300+h*1.5:.0f} {236-h*.38:.0f}L300 290H4Z"
    return ("0 0 680 300", f'<clipPath id="c"><rect x="4" y="4" width="672" height="292" rx="14"/></clipPath><g clip-path="url(#c)"><rect width="680" height="300" fill="#BFE8FA"/><path d="M0 300V286Q260 270 420 206T680 140V300Z" fill="#F2DDA0"/>'
            f'<path d="{w}" fill="#2F8FD0" {K}/><path d="M60 226q24 -16 48 0M150 222q24 -16 48 0" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>'
            + LL("M424 208V92", "#fff", 6) + f'<path d="M427 92L490 112L427 134Z" fill="{PK}" {K}/><rect x="4" y="4" width="672" height="292" rx="14" fill="none" stroke="#fff" stroke-width="5"/>')


V["suna0"], V["suna1"] = suna(36), suna(118)

# 左と右の脳が見た物。間の橋は切れている
V["bunri"] = ("0 0 640 250", put("split", 190, 20, 168) + put("foot", 40, 50, 120) + put("snow", 484, 50, 92)
              + LL("M110 108H176", "#fff", 6) + LL("M472 108H440", "#fff", 6))

# ケーキと冷蔵庫の間を、波が3往復
V["ohuku"] = ("0 0 640 230", put("cakes", 10, 66, 100) + put("fridge", 520, 10, 210)
              + "".join(LL(f"M250 {y}q24 -20 48 0t48 0t48 0t48 0t48 0", c, 6) for y, c in ((40, YE), (74, BL), (108, YE), (142, BL), (176, YE), (210, BL))))

# 道の入り口の約束と、出口の小さな波
V["michi"] = ("0 0 660 170", f'<path d="M10 128H650" stroke="{INK}" stroke-width="40" stroke-linecap="round"/><path d="M10 128H650" stroke="#8E96A8" stroke-width="30" stroke-linecap="round"/><path d="M30 128H630" stroke="#fff" stroke-width="4" stroke-dasharray="22 18"/>'
              + LL("M60 128V34", "#C98A4B", 9) + f'<path d="M62 24H182L206 46L182 68H62Z" fill="{YE}" {K}/><path d="M84 46H170" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
              + LL("M560 92q12 -18 24 0t24 0t24 0", BL, 7))

if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
