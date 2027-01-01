"""No.12 酸素の自作の絵(2027年1月1日に描き直した分)。naze_sanso_2_figs.py に足す。
PYTHONPATH=. python scripts/sanso_b_figs.py scripts/naze_sanso_2_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。名前は区切り表の文字と矢印で付ける"""
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("sanso", Path(__file__).with_name("naze_sanso_2_figs.py"))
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


den = lambda x, y: f'<circle cx="{x}" cy="{y}" r="13" fill="{YE}" {K}/><path d="M{x-6} {y}h12" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'


def maku(tomaru, kaiten):
    """うすい膜を横から見た図。部品が並び、電子が左から右へ手渡される"""
    s = f'<rect x="10" y="130" width="700" height="64" rx="10" fill="#E9A15B" {K}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#FFD9A0"/>' for x in range(30, 700, 26) for y in (142, 182))
    for i, (x, c) in enumerate(((60, "#6FC58B"), (176, "#7FA8E8"), (292, "#B58BE0"), (408, "#F08BB0"))):
        s += f'<rect x="{x}" y="{96-i%2*12}" width="76" height="{126+i%2*12}" rx="24" fill="{c}" {K}/>'
    if tomaru:
        s += "".join(den(x, 74 - i % 2 * 12) for i, x in enumerate((98, 214, 330, 446)))
    else:
        s += "".join(f'<path d="M{x} 62q40 -42 80 0M{x+62} 50l19 13l4 -23" fill="none" stroke="{YE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' for x in (116, 232, 348)) + den(98, 72) + den(446, 62)
    return ("0 0 720 300", s + put("motor", 560, 92, 190) + (put("o2_4", 398, 226, 72) if not tomaru else f'<circle cx="446" cy="262" r="28" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="9 9"/>')
            + ("" if kaiten else f'<path d="M590 130L690 250M690 130L590 250" stroke="{PK}" stroke-width="12" stroke-linecap="round"/>'))


V["maku"], V["maku_x"] = maku(False, True), maku(True, False)

# 空から海の底まで。酸素が鉄に食いついて、さびが積もる
V["nozoku"] = ("0 0 640 320", f'<clipPath id="u"><rect x="4" y="4" width="632" height="312" rx="14"/></clipPath><g clip-path="url(#u)"><rect width="640" height="320" fill="#F0B070"/><rect y="90" width="640" height="230" fill="#2E8C9C"/><path d="M0 264Q160 246 320 260T640 250V320H0Z" fill="#B5522C"/><path d="M0 284Q160 268 320 280T640 272M0 302Q160 288 320 300T640 292" fill="none" stroke="#7C3018" stroke-width="7"/></g>'
               + put("cyano", 40, 104, 46) + "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="#C9CED9" {K}/><path d="M{x-7} {y+5}l14 -10" stroke="#fff" stroke-width="4"/>' for x, y in ((300, 150), (404, 130), (360, 200)))
               + "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="#C8693A" {K}/>' for x, y in ((500, 170), (560, 210), (470, 232)))
               + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{PK}" {K}/>' for x, y in ((226, 126), (256, 150), (240, 180))) + '<rect x="4" y="4" width="632" height="312" rx="14" fill="none" stroke="#fff" stroke-width="5"/>')

# 1つの細胞。ミトコンドリアを少し大きく3つだけ描く
V["saib"] = ("0 0 600 320", f'<path d="M30 160Q20 30 170 20Q320 4 470 26Q586 50 576 170Q570 296 420 302Q280 316 160 300Q40 286 30 160Z" fill="#DCD3F2" {K}/><circle cx="160" cy="160" r="72" fill="#A98BDB" {K}/><path d="M124 150q18 -26 36 0t36 0M124 176q18 -26 36 0t36 0" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
             + put("mito", 290, 46, 84) + put("mito", 410, 128, 84) + put("mito", 270, 196, 84))

V["fire_e"] = ("0 0 150 200", f'<path d="M78 8Q92 48 122 78Q146 104 140 138Q132 192 74 192Q16 190 10 138Q8 104 34 80Q38 100 52 106Q46 52 78 8Z" fill="#FF7A3C" {K}/><path d="M76 84Q84 112 102 128Q114 176 74 180Q36 176 46 132Q52 142 60 144Q58 112 76 84Z" fill="{YE}"/>')

if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
