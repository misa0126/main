"""No.16 のどの自作の絵(2026年12月31日に描き直した分)。naze_nodo_2_figs.py に足す。
PYTHONPATH=. python scripts/nodo_b_figs.py scripts/naze_nodo_2_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影は使わない。名前は絵の中に書かず、区切り表の文字と矢印で付ける"""
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("n2", Path(__file__).with_name("naze_nodo_2_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, LN, INK, W, HOLE, RD, O = n.os_, n.LN, n.INK, n.W, n.HOLE, n.RD, n.O
V = dict(n.F)
K = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round"'


def mon():
    """ぴたっと閉じた門と、上で止まる食べ物"""
    s = f'<path d="M14 40V170M106 40V170" stroke="#fff" stroke-width="16" stroke-linecap="round"/><path d="M14 40V170M106 40V170" stroke="{HOLE}" stroke-width="10" stroke-linecap="round"/>'
    s += f'<path d="M20 100H56M64 100H100" stroke="#fff" stroke-width="22" stroke-linecap="round"/><path d="M20 100H57M63 100H100" stroke="{RD}" stroke-width="16" stroke-linecap="round"/>'
    return ("-2 0 124 182", s + f'<circle cx="60" cy="66" r="18" fill="{O}" {W}/>' + LN("M60 10V34M50 26L60 36L70 26", "#fff", 6))


def barbell():
    s = f'<rect x="0" y="54" width="300" height="12" rx="6" fill="#C9D2DE" {K}/>'
    for x, h, c in ((34, 104, "#D8483E"), (58, 80, "#3F8BDB"), (222, 80, "#3F8BDB"), (246, 104, "#D8483E")):
        s += f'<rect x="{x}" y="{60-h/2:.0f}" width="20" height="{h}" rx="6" fill="{c}" {K}/>'
    return ("-4 0 308 120", s)


def yama():
    """皿に山もりの餅"""
    m = lambda x, y, r=0: f'<g transform="translate({x} {y}) rotate({r})"><path d="M-44 14Q-50 -24 0 -26Q50 -24 44 14Q40 24 0 24Q-40 24 -44 14Z" fill="#FFFDF6" {K}/><path d="M-26 -8Q-18 -16 -4 -17" stroke="#E4DCC8" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
    s = "".join(m(*a) for a in ((70, 170, -4), (152, 176), (236, 176, 3), (318, 170, 5), (112, 132, -3), (196, 136, 2), (278, 132, 4), (152, 96, -5), (238, 94, 6), (196, 58, 2)))
    return ("0 26 392 214", s + f'<path d="M6 190H386Q360 232 300 232H92Q32 232 6 190Z" fill="#C0392B" {K}/>')


V.update({"mon": mon(), "barbell": barbell(), "yama": yama(), "heiten2": ("-4 0 194 212", V["heiten"][1])})
if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
