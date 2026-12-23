"""「なぜ卵が先と言い切れるのか」の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_tamago_saki_figs.py scripts/naze_tamago_saki_scenes.txt <作業フォルダ>
色: オレンジ=ニワトリ、緑=野生の鳥(ヤケイ)・ほぼニワトリ、黄=卵・答え、薄赤=体に起きたこと、水色=変わった1文字・時間"""
import importlib.util
from pathlib import Path


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(file))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


chi = load("chikubi_figs", "naze_chikubi_figs.py")
os_ = chi.os_
B, O, RD, Y, GN, GY, INK, W, g = os_.B, os_.O, os_.RD, os_.Y, os_.GN, os_.GY, os_.INK, os_.W, os_.g
SHELL, WHITE, YOLK = "#FFF3DC", "#EAF6FB", "#FFC933"


def mix(a, b, t):
    p = [[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (a, b)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(*p))


def dark(c, t=.28):
    return mix(c, "#2B2B33", t)


def hen(c, fat=False):
    """横向きの丸い鳥(右向き)。色だけでニワトリとヤケイを分ける。130×130"""
    rx, ry, cy = (54, 42, 78) if fat else (43, 33, 80)
    s = "".join(f'<path d="M{x} {cy+ry-8}V122M{x-7} 124H{x+11}" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M{x} {cy+ry-8}V122M{x-7} 124H{x+11}" stroke="#E8902A" stroke-width="5.5" stroke-linecap="round"/>' for x in (50, 72))
    s += f'<path d="M30 84Q2 78 4 34Q16 34 22 46Q24 32 36 34Q48 50 56 64Z" fill="{dark(c)}" {W}/>'
    s += f'<path d="M86 22Q82 6 92 10Q96 -2 104 8Q114 2 113 16Q120 18 112 26Z" fill="{RD}" {W}/>'
    s += f'<ellipse cx="60" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}" {W}/><path d="M70 90Q70 52 80 34Q88 16 104 20Q122 26 118 44Q112 66 100 88Z" fill="{c}" {W}/><path d="M72 92Q74 62 81 44L108 52Q106 72 98 90Z" fill="{c}"/>'
    s += f'<path d="M117 34L134 41L116 48Z" fill="#F5B93A" {W}/><path d="M108 48Q118 50 114 62Q106 64 105 52Z" fill="{RD}" {W}/><circle cx="104" cy="36" r="4.6" fill="{INK}"/><circle cx="105.500" cy="34.500" r="1.5" fill="#fff"/>'
    return s + f'<path d="M34 {cy-8}Q54 {cy-16} 76 {cy-6}Q70 {cy+18} 48 {cy+14}Q36 {cy+8} 34 {cy-8}Z" fill="{dark(c,.16)}"/>'


def chick(c):
    return f'<circle cx="30" cy="40" r="24" fill="{c}" stroke="{INK}" stroke-width="2.5"/><circle cx="38" cy="18" r="16" fill="{c}" stroke="{INK}" stroke-width="2.5"/><path d="M20 34Q34 34 36 44Q26 52 18 44Z" fill="{dark(c,.16)}"/><path d="M52 14L63 19L52 24Z" fill="#E8902A" stroke="{INK}" stroke-width="2"/><circle cx="42" cy="15" r="3" fill="{INK}"/>'


EGG = "M50 2C78 2 98 46 98 78C98 108 76 126 50 126C24 126 2 108 2 78C2 46 22 2 50 2Z"


def egg(c=Y, inner=None, cracked=False):
    s = f'<path d="{EGG}" fill="{c}" {W}/>'
    if inner:
        s += f'<path d="M50 24C70 24 84 56 84 80C84 102 68 113 50 113C32 113 16 102 16 80C16 56 30 24 50 24Z" fill="#4A3B2A" opacity=".85"/>' + g(19, 45, chick(inner), .98)
    else:
        s += '<ellipse cx="33" cy="42" rx="8" ry="15" fill="#fff" opacity=".65" transform="rotate(24 33 42)"/>'
    return s


def amnion():
    """殻のある卵の断面: 殻・白身・黄身・小さな水たまりに浮かぶ赤ちゃん"""
    s = f'<path d="{EGG}" fill="{SHELL}" stroke="#D9B98A" stroke-width="5"/><path d="M50 10C73 10 90 50 90 78C90 104 71 118 50 118C29 118 10 104 10 78C10 50 27 10 50 10Z" fill="{WHITE}"/>'
    s += f'<circle cx="50" cy="90" r="23" fill="{YOLK}"/><circle cx="50" cy="47" r="23" fill="{B}" opacity=".85"/><circle cx="50" cy="47" r="23" fill="none" stroke="#2F7FA8" stroke-width="2.5"/>'
    return s + g(29, 27, chick("#F4B6A0"), .66) + '<path d="M50 66V72" stroke="#C0605A" stroke-width="4"/>'


def jelly():
    pts = [(28, 30), (62, 22), (96, 32), (16, 62), (48, 56), (80, 58), (112, 64), (34, 88), (68, 90), (100, 92)]
    return "".join(f'<circle cx="{x}" cy="{y}" r="20" fill="#BFE9F7" opacity=".75" stroke="#fff" stroke-width="2.5"/>' for x, y in pts) + "".join(f'<circle cx="{x}" cy="{y}" r="7.5" fill="{INK}"/>' for x, y in pts)


def loop():
    """ニワトリ → 卵 → ニワトリ の輪"""
    def arc(d, hx, hy, r):
        return f'<path d="{d}" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>' + f'<path d="M-15 -12L4 0L-15 12" transform="translate({hx} {hy}) rotate({r})" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return g(0, 42, hen(O)) + g(226, 48, egg()) + arc("M96 26Q170 -26 246 30", 248, 32, 42) + arc("M246 186Q170 238 96 190", 94, 188, 214)


def year():
    """3億1000万年を12か月に縮めた帯。左の端に卵、右の端にニワトリ"""
    s = ""
    for i in range(12):
        s += f'<rect x="{i*70}" y="0" width="66" height="74" rx="8" fill="{Y if i < 11 else mix(Y, O, .35)}" stroke="#fff" stroke-width="3"/><text x="{i*70+33}" y="50" text-anchor="middle" font-family="Noto Sans CJK JP,Noto Sans JP,sans-serif" font-weight="900" font-size="34" fill="{INK}">{i+1}</text>'
    return s + f'<rect x="826" y="-6" width="10" height="86" rx="3" fill="{RD}" stroke="#fff" stroke-width="2.5"/>'


def mouse(cut=False):
    """横向きのネズミ(左向き)。cut=しっぽが短い"""
    c = "#B9BEC7"
    t = "M118 84Q132 86 136 80" if cut else "M118 84Q160 96 158 58Q156 34 184 38"
    s = f'<path d="{t}" stroke="#fff" stroke-width="13" fill="none" stroke-linecap="round"/><path d="{t}" stroke="#F4A9A0" stroke-width="8" fill="none" stroke-linecap="round"/>'
    s += "".join(f'<ellipse cx="{x}" cy="104" rx="12" ry="6" fill="#F4A9A0" {W}/>' for x in (52, 102))
    s += f'<path d="M4 76Q22 44 52 46Q124 32 126 80Q126 104 98 104H44Q14 100 4 76Z" fill="{c}" {W}/><circle cx="54" cy="40" r="19" fill="{c}" {W}/><circle cx="54" cy="41" r="11" fill="#F4A9A0"/><circle cx="30" cy="68" r="4.500" fill="{INK}"/><circle cx="6" cy="76" r="5" fill="#E2726E"/>'
    if cut:
        s += f'<circle cx="139" cy="79" r="8" fill="{RD}" stroke="#fff" stroke-width="2.5"/>'
    return s


def mice901():
    return "".join(g(x * 98, y * 62, mouse(), .47) for y in range(3) for x in range(5))


COL = ("#8FA8C8", "#B7A3D0", "#A9BFA0", "#D8C08A")
SEQ = (0, 2, 1, 3, 0, 1, 2, 0, 3, 1)


def strip(hit=None, base=None):
    """設計図=文字の並び。hit の1文字だけ水色に変わる"""
    s = f'<rect x="-6" y="-6" width="312" height="52" rx="9" fill="{base or "#FFFFFF"}" stroke="#fff" stroke-width="2.5"/>'
    for i, k in enumerate(SEQ):
        h = i == hit
        s += f'<rect x="{i*30}" y="{-9 if h else 0}" width="26" height="{58 if h else 40}" rx="4" fill="{B if h else COL[k]}" stroke="{INK if h else "none"}" stroke-width="3"/>'
    return s


def yolk(white=False):
    s = f'<circle cx="60" cy="60" r="56" fill="{WHITE}" {W}/>' if white else ""
    return s + f'<circle cx="60" cy="60" r="33" fill="{YOLK}" {W}/><circle cx="60" cy="44" r="6.500" fill="#fff" stroke="#D99A1A" stroke-width="1.5"/>'


def opened():
    s = f'<path d="M20 60Q0 30 40 20Q70 -4 104 14Q150 8 156 44Q186 74 150 100Q124 128 84 112Q34 126 20 92Q4 80 20 60Z" fill="#fff" stroke="#C9D8E0" stroke-width="3"/>'
    return s + f'<circle cx="86" cy="62" r="36" fill="{YOLK}" stroke="#E0A020" stroke-width="2.5"/><circle cx="90" cy="50" r="7" fill="#fff" stroke="#D99A1A" stroke-width="1.6"/>'


def cells(n):
    c = "#FFE0A8"
    P = {1: ((40, 40, 34),), 2: ((26, 40, 23), (56, 40, 23)), 4: ((27, 27, 19), (55, 27, 19), (27, 55, 19), (55, 55, 19))}[n]
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {W}/><circle cx="{x}" cy="{y}" r="{r*.34:.1f}" fill="{B}"/>' for x, y, r in P)


def wall():
    s = '<rect x="0" y="0" width="56" height="200" rx="4" fill="#8E8178" stroke="#fff" stroke-width="3"/>'
    for r in range(8):
        for k in range(-1, 2):
            x0, x1 = max(3, k * 34 + (17 if r % 2 else 0) + 2), min(53, k * 34 + (17 if r % 2 else 0) + 34)
            if x1 - x0 > 6:
                s += f'<rect x="{x0}" y="{r*24.6+4:.1f}" width="{x1-x0}" height="20" rx="2" fill="{Y}"/>'
    return s


def sand(k):
    """k=1 で大きな山、小さくなって最後は1粒"""
    if k < .05:
        return f'<circle cx="75" cy="86" r="4" fill="#E5C07B" {W}/>'
    w, h = 68 * k, 74 * k
    s = f'<path d="M{75-w} 90Q{75-w*.45} {90-h*.55} 75 {90-h}Q{75+w*.45} {90-h*.55} {75+w} 90Z" fill="#E5C07B" {W}/>'
    return s + "".join(f'<circle cx="{75+w*x:.0f}" cy="{90-h*y:.0f}" r="2" fill="#B78E48"/>' for x, y in ((0, .7), (-.2, .4), (.22, .45), (-.45, .15), (.1, .18), (.5, .12)))


def sands():
    return "".join(g(i * 150, 0, sand(k)) for i, k in enumerate((1, .8, .55, .28, .01)))


def spectrum():
    return f'<defs><linearGradient id="q"><stop offset="0" stop-color="#F03A3A"/><stop offset=".12" stop-color="#F03A3A"/><stop offset=".88" stop-color="#FFE436"/><stop offset="1" stop-color="#FFE436"/></linearGradient></defs><rect x="2" y="2" width="600" height="110" rx="12" fill="url(#q)" stroke="#fff" stroke-width="4"/>'


def row(cut=None):
    """緑(野生)から オレンジ(ニワトリ)へ少しずつ変わる列。あいだに必ず卵。cut=何番目の親のすぐ後に線を引くか"""
    s = ""
    n = 5
    for i in range(n):
        c = mix(GN, O, i / (n - 1))
        s += g(i * 215, 0, hen(c))
        if i < n - 1:
            s += g(i * 215 + 150, 66, egg(mix(GN, O, (i + 1) / (n - 1))), .46)
    if cut is not None:
        x = cut * 215 + 141
        s += f'<path d="M{x} -26V146" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M{x} -26V146" stroke="{Y}" stroke-width="7" stroke-linecap="round"/>'
    return s


def frame(body, vb):
    x, y, w, h = map(float, vb.split())
    k = min(76 / w, 88 / h)
    return f'<rect x="0" y="0" width="96" height="116" rx="4" fill="#fff" stroke="{INK}" stroke-width="2"/><rect x="8" y="8" width="80" height="92" fill="#BFD6DF"/>' + g(48 - (x + w / 2) * k, 54 - (y + h / 2) * k, body, k)


def album():
    """自分 → 父 → 祖父 → … → 魚。少しずつ暗くなる人の写真と、最後に魚"""
    P = "-1 -5 122 147"
    s = "".join(g(i * 108, 0, frame(chi.person(c, False), P)) for i, c in enumerate((B, "#7DBCD6", "#94B0BC")))
    s += "".join(f'<circle cx="{338+i*22}" cy="58" r="6" fill="#fff"/>' for i in range(3))
    return s + g(414, 0, frame('<text x="60" y="58" font-size="64" font-weight="900" text-anchor="middle" fill="#5E7C8C">?</text>', "0 0 120 70"))


def eggs():
    """卵が3段に15個"""
    return "".join(g(x * 74, y * 92, egg(), .66) for y in range(3) for x in range(5))


FISH = f'<path d="M84 35L116 10V60Z" fill="#5E8FB0" {W}/><path d="M4 36Q30 4 66 10Q88 16 96 35Q88 56 64 60Q28 64 4 36Z" fill="#7FB2D0" {W}/><path d="M44 12Q58 -4 72 12Z" fill="#5E8FB0" {W}/><circle cx="24" cy="31" r="5" fill="{INK}"/><path d="M40 24Q48 36 40 48" stroke="#5E8FB0" stroke-width="3" fill="none"/>'


def tag(c, inner):
    return egg(SHELL, inner) + f'<path d="M66 96L118 84L130 98L122 116L70 126Z" fill="#fff" stroke="{INK}" stroke-width="2.5"/><circle cx="118" cy="99" r="3.5" fill="{INK}"/><rect x="74" y="99" width="34" height="12" rx="3" fill="{c}" transform="rotate(-12 91 105)"/>'


H = "-1 -6 138 137"
F = "-9 -4 146 136"
E_ = "0 0 100 128"
os_.FIG.clear()
os_.FIG.update({
    "hen": (H, hen(O)), "yakei": (H, hen(GN)), "hobo": (H, hen(mix(GN, O, .72))), "yakei_fat": (F, hen(GN, True)),
    "egg": (E_, egg()), "egg_o": (E_, egg(SHELL, O)), "egg_g": (E_, egg(SHELL, GN)), "amnion": ("-2 -2 104 132", amnion()), "jelly": ("-6 0 142 114", jelly()),
    "loop": ("-4 -22 336 262", loop()), "year": ("-4 -10 848 94", year()),
    "mouse": ("-2 16 192 98", mouse()), "mouse_cut": ("-2 16 192 98", mouse(True)), "mice": ("-2 6 484 180", mice901()),
    "strip": ("-10 -14 320 68", strip()), "strip_x": ("-10 -14 320 68", strip(6)),
    "yolk0": ("24 24 72 72", yolk()), "yolk1": ("1 1 118 118", yolk(True)), "opened": ("4 0 172 122", opened()),
    "cell1": ("3 3 74 74", cells(1)), "cell2": ("0 14 82 52", cells(2)), "cell4": ("5 5 72 72", cells(4)),
    "wall": ("-3 -3 62 206", wall()), "sand": ("2 10 746 84", sands()), "spectrum": ("-2 -2 608 118", spectrum()),
    "row": ("-4 -30 1004 182", row()), "row1": ("-4 -30 1004 182", row(1)), "row3": ("-4 -30 1004 182", row(3)), "row2": ("-4 -30 1004 182", row(2)),
    "album": ("-3 -3 516 122", album()), "man_a": ("-1 -5 122 147", chi.person(B, False)), "man_b": ("-1 -5 122 147", chi.person("#6FC4E6", False)),
    "tag_g": ("0 0 134 130", tag(GN, O)), "fish": ("-3 -3 104 122", frame(FISH, "0 0 120 70")), "eggs": ("-2 -2 370 274", eggs()),
})
os_.MAPS.clear()
os_.MAPS["map_th"] = lambda p, n: os_.region(p, n, 107, 19, 36, ("Thailand",), (), (("バンノンワット", 102.3, 15.3), ("日本", 131, 33)))
if __name__ == "__main__":
    os_.main()
