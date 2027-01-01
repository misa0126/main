"""No.4 ミツバチの自作の絵(2027年1月1日に描き直した分)。naze_mitsubachi_figs.py に足す。
PYTHONPATH=. python scripts/mitsubachi_b_figs.py scripts/naze_mitsubachi_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。名前は区切り表の文字と矢印で付ける"""
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("mitsu", Path(__file__).with_name("naze_mitsubachi_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, V, INK = n.os_, dict(n.F), "#23262E"
BL, OR, YE, PK = "#7FD4F5", "#FFB347", "#FFE45C", "#FF8082"
K = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round"'
LL = lambda d, c, w=6: (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+7}" stroke-linecap="round" stroke-linejoin="round"/>'
                        f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def kami(x, y, up, lo, k=1.0):
    """レシピの紙。上の4行と下の4行の色を分ける"""
    s = f'<rect x="0" y="0" width="86" height="106" rx="8" fill="#FFFDF4" {K}/>'
    s += "".join(f'<rect x="13" y="{13+i*11}" width="60" height="6" rx="3" fill="{up if i < 4 else lo}"/>' for i in range(8))
    return f'<g transform="translate({x} {y}) scale({k})">{s}</g>'


def resi(kids):
    """親2枚のレシピを半分ずつ写した子のレシピ。kids=2 なら姉妹"""
    s = LL("M143 62H297", "#fff") + LL("M220 62V150", "#fff")
    if kids == 2:
        s += LL("M100 190V150H340V190", "#fff")
        return ("50 4 340 302", s + kami(56, 8, BL, BL) + kami(298, 8, OR, OR) + kami(56, 194, BL, OR) + kami(298, 194, BL, OR))
    return ("50 4 340 302", s + LL("M220 150V190", "#fff") + kami(56, 8, BL, BL) + kami(298, 8, OR, OR) + kami(177, 194, BL, OR))


def chobo():
    """自分1人分と、妹10人の半分ずつ(5人分)のシーソー"""
    s = f'<path d="M320 196L366 276H274Z" fill="#5B6474" {K}/>' + LL("M60 138L580 244", "#C98A4B", 13)
    s += kami(84, 38, YE, YE, .84)
    for i in range(10):
        s += kami(404 + i % 5 * 34 + (i // 5) * 8, 122 + i % 5 * 7 - (i // 5) * 62, YE, "#C7CAD2", .56)
    return ("34 26 566 256", s)



def kao(x, y, col="#fff", namake=False):
    """丸い顔。まじめな人はほうき付き、なまけ者は色付きで目を閉じる"""
    s = f'<circle cx="0" cy="0" r="30" fill="{col}" {K}/>'
    if namake:
        s += f'<path d="M-16 -3q5 6 10 0M6 -3q5 6 10 0M-7 12q7 5 14 0" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
    else:
        s += f'<circle cx="-10" cy="-4" r="4" fill="{INK}"/><circle cx="10" cy="-4" r="4" fill="{INK}"/><path d="M-9 9q9 8 18 0" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
        s += LL("M40 -34V14", "#C98A4B", 6) + f'<path d="M30 12H50L55 38H25Z" fill="#E8C55A" {K}/>'
    return f'<g transform="translate({x} {y})">{s}</g>'


def machi(reds):
    """草むしりの町。reds 番目の人がなまけ者"""
    return ("-4 -2 596 88", "".join(kao(32 + i * 100, 42, PK if i in reds else "#fff", i in reds) for i in range(6)) + '<path d="M0 84H590" stroke="#6DBE6A" stroke-width="6" stroke-linecap="round"/>')


V["machi0"], V["machi1"] = machi((4,)), machi((1, 2, 4, 5))
V["puri"] = ("176 -16 248 240", V["pudi1"][1])  # 空のプリンと、針で留めた請求書(人は出さない)
V.update({"resi1": resi(1), "resi2": resi(2), "chobo": chobo()})
if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
