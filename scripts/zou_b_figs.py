"""No.10 ゾウとがんの自作の絵(2027年1月1日に描き直した分)。naze_zou_gan_2_figs.py に足す。
PYTHONPATH=. python scripts/zou_b_figs.py scripts/naze_zou_gan_2_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。名前は区切り表の文字と矢印で付ける"""
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("zou", Path(__file__).with_name("naze_zou_gan_2_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, INK = n.os_, "#23262E"
V = dict(getattr(n, "F", None) or getattr(n, "V", None) or os_.FIG)
BL, YE, PK = "#7FD4F5", "#FFE45C", "#FF8082"
K = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
LL = lambda d, c, w=6, e="": (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
                              f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>')


def put(key, x, y, h, rot=0):
    b = [float(v) for v in V[key][0].split()]
    w = h * b[2] / b[3]
    return f'<g transform="rotate({rot} {x+w/2:.0f} {y+h/2:.0f})"><svg x="{x}" y="{y}" width="{w:.1f}" height="{h}" viewBox="{V[key][0]}">{V[key][1]}</svg></g>'


def zou(x, y, k):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M14 128V58Q14 12 70 12H150V88H122V128H94V96H46V128Z" fill="#9AA3B5" {K}/><circle cx="142" cy="44" r="36" fill="#9AA3B5" {K}/><path d="M170 52Q172 84 178 96Q184 104 194 98" fill="none" stroke="#9AA3B5" stroke-width="18" stroke-linecap="round"/>'
            f'<ellipse cx="116" cy="46" rx="25" ry="31" fill="#BCC4D3" {K}/><circle cx="156" cy="38" r="4.5" fill="{INK}"/><path d="M162 66q4 14 14 14" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/><path d="M14 56Q2 66 4 86" fill="none" {K}/></g>')


def tate(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M0 -44Q20 -30 40 -30Q42 22 0 46Q-42 22 -40 -30Q-20 -30 0 -44Z" fill="{YE}" {K}/><path d="M-18 0L-4 16L20 -14" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>')


dai = f'<path d="M320 196L372 266H268Z" fill="#5B6474" {K}/>'
# 体だけ大きくなったゾウ(守りが軽くて傾く)と、守りも増えたゾウ
V["ten1"] = ("0 0 640 280", dai + LL("M50 236L590 152", "#C98A4B", 14) + f'<g transform="rotate(-8.8 150 216)">{zou(60, 92, .96)}</g>' + tate(530, 112, .8))
V["ten2"] = ("0 0 640 280", dai + LL("M50 190H590", "#C98A4B", 14) + zou(50, 58, .96) + tate(430, 136, .9) + tate(508, 136, .9) + tate(470, 62, .9))

mito = lambda ok: (f'<rect x="452" y="186" width="170" height="92" rx="46" fill="{"#FFB45C" if ok else "#8A8F9C"}" {K}/><path d="M482 214q14 40 28 0t28 0t28 0t28 0" fill="none" stroke="{"#B5622A" if ok else "#5B6070"}" stroke-width="7" stroke-linecap="round"/>'
                   + (f'<path d="M548 128L526 164H546L536 190L566 150H546L556 128Z" fill="{YE}" {K}/>' if ok else f'<path d="M530 200l14 18l22 -8l-6 22l18 14l-24 4l-4 24l-18 -16l-22 8l8 -22l-16 -16l24 -4Z" fill="{INK}"/>'))
# 1つの細胞の中。左に設計図を見張る係、真ん中に手を下す役、右に発電所
naka = lambda ok, z: ("0 0 680 320", f'<path d="M30 160Q20 30 180 22Q340 6 520 24Q664 40 656 170Q652 296 490 302Q320 316 170 300Q40 290 30 160Z" fill="#F7DDB0" {K}/><circle cx="160" cy="166" r="108" fill="#E9B88A" {K}/>'
                      + put("dna_broken", 92, 92, 150) + put("guard", 158, 104, 116) + (put("zombie", 318, 92, 140) if z else "") + mito(ok))
V["naka0"], V["naka1"], V["naka2"] = naka(True, False), naka(True, True), naka(False, True)

# 30兆個がくじを引き続ける。1人分の箱から、くじが出てくる
V["kujib"] = ("0 0 420 230", put("kuji", 20, 20, 200) + "".join(f'<g transform="rotate({r} {x} 110)"><rect x="{x}" y="70" width="44" height="74" rx="5" fill="{c}" {K}/>{t}</g>' for x, r, c, t in
              ((232, -8, "#fff", '<path d="M242 92h24M242 106h24M242 120h16" stroke="#B9BDC8" stroke-width="6"/>'), (292, 4, "#fff", '<path d="M302 92h24M302 106h24M302 120h16" stroke="#B9BDC8" stroke-width="6"/>'),
               (354, 10, PK, f'<path d="M376 84v24M376 120v6" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'))))

if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
