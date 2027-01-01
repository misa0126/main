"""No.8 夜空の自作の絵(2027年1月1日に描き直した分)。naze_yozora_figs.py に足す。
PYTHONPATH=. python scripts/yozora_b_figs.py scripts/naze_yozora_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。名前は区切り表の文字と矢印で付ける"""
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("yozora", Path(__file__).with_name("naze_yozora_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, INK = n.os_, "#23262E"
V = dict(getattr(n, "F", None) or getattr(n, "V", None) or os_.FIG)
K = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
LL = lambda d, c, w=6, e="": (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
                              f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>')


def put(key, x, y, h):
    b = [float(v) for v in V[key][0].split()]
    return f'<svg x="{x}" y="{y}" width="{h*b[2]/b[3]:.1f}" height="{h}" viewBox="{V[key][0]}">{V[key][1]}</svg>'


def bidama(x, c):
    return (f'<circle cx="{x}" cy="96" r="30" fill="{c}" {K}/><path d="M{x-16} 104q16 -34 34 -18q-6 30 -34 18Z" fill="#fff" opacity=".55"/><circle cx="{x-11}" cy="84" r="6" fill="#fff"/>')


# ビー玉の星。東京と神戸の間を新幹線が走る
V["bidama"] = ("0 0 680 150", LL("M30 132H650", "#C7CAD2", 6) + "".join(f'<path d="M{x} 132v10" stroke="#C7CAD2" stroke-width="6"/>' for x in range(60, 640, 40))
               + bidama(60, "#FFD24A") + bidama(620, "#FF9A5C")
               + f'<path d="M220 124V92Q220 78 234 78H400Q440 84 458 112Q462 124 448 124Z" fill="#fff" {K}/><path d="M220 108H452" stroke="#3B82D0" stroke-width="8"/>'
               + "".join(f'<rect x="{x}" y="88" width="20" height="12" rx="3" fill="#2D3A55"/>' for x in range(238, 384, 32)) + f'<path d="M404 88H418Q430 92 436 102H404Z" fill="#2D3A55"/>')

# 23メートル先の1円玉を見る目
V["coin_b"] = ("0 0 640 140", f'<path d="M20 70Q90 6 160 70Q90 134 20 70Z" fill="#fff" {K}/><circle cx="90" cy="70" r="27" fill="#4D93BF" {K}/><circle cx="90" cy="70" r="12" fill="{INK}"/>'
               + LL("M180 70H520", "#FFE45C", 5, 'stroke-dasharray="16 14"') + put("coin", 550, 30, 80))

# 1秒しか動かない時計と、30万年ぶんの道のり
V["michi"] = ("0 0 640 120", LL("M20 74H620", "#C7CAD2", 10) + LL("M20 74H24", "#FFE45C", 10) + f'<path d="M22 20V60M12 48L22 62L32 48" fill="none" stroke="#FFE45C" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
              + f'<path d="M604 22V60M604 22L566 34L604 46" fill="#FF8082" {K}/>')

# 光る霧の壁に囲まれた今の宇宙(まんなかが地球)
V["kabe"] = ("0 0 640 300", '<defs><radialGradient id="g1"><stop offset=".55" stop-color="#0E1A4A"/><stop offset=".78" stop-color="#7A2B3E"/><stop offset=".9" stop-color="#FF8A4A"/><stop offset="1" stop-color="#FFD27A"/></radialGradient></defs>'
             + f'<ellipse cx="320" cy="150" rx="312" ry="144" fill="url(#g1)" {K}/>' + "".join(f'<circle cx="{170+i*71%300}" cy="{84+i*47%132}" r="{2+i%3}" fill="#fff"/>' for i in range(26))
             + LL("M350 150H560M546 136L562 150L546 164", "#FFE45C", 5) + put("earth_cool", 0, 0, 0) + f'<circle cx="320" cy="150" r="24" fill="#4DA3E0" {K}/><path d="M306 142q10 -14 22 -8q-2 14 -12 16q-8 2 -10 -8ZM322 158q12 -4 14 4q-6 10 -14 8Z" fill="#6DBE6A"/>')

if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
