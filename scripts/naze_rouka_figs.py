"""老化の回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_rouka_figs.py scripts/naze_rouka_scenes.txt <作業フォルダ>
色: 薄赤=老い・害、水色=若さ・老いにくい・直す、黄=進化の光・答え。部品は naze_zou_gan_figs.py・naze_osu_figs.py を使う"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("gan_figs", Path(__file__).with_name("naze_zou_gan_figs.py"))
gan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gan)
os_ = gan.os_
B, O, RD, Y, GN, GY, INK, W, g = os_.B, os_.O, os_.RD, os_.Y, os_.GN, os_.GY, os_.INK, os_.W, os_.g
MOLE, NEWC = os_.FIG["molerat"], os_.FIG["cells_new"]


def st(d, w, c, o=2.5):
    """白いふちの付いた太い線"""
    a = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'<path d="{d}" stroke="#fff" stroke-width="{w+o*2}" {a}/><path d="{d}" stroke="{c}" stroke-width="{w}" {a}/>'


def old(c="#FF9A93"):
    """腰の曲がった人と杖(左向き)"""
    s = st("M6 60V104", 4, "#A8743F", 1.5)
    s += st("M56 72L58 104M50 72L40 88L42 104", 9, c) + st("M52 66L34 42", 24, c) + st("M34 46L22 62L7 60", 7, c)
    return s + f'<path d="M50 74L36 44" stroke="{c}" stroke-width="16" stroke-linecap="round"/><circle cx="22" cy="24" r="14" fill="{c}" {W}/><path d="M32 13Q40 22 34 34" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'


def kid(c=B):
    return f'<circle cx="25" cy="17" r="15" fill="{c}" {W}/><path d="M12 58V44Q12 34 25 34Q38 34 38 44V58H34V74H27V62H23V74H16V58Z" fill="{c}" {W}/>'


def cup(c="#4FA3DD", crack=False, k=1):
    """湯のみ(40×48)"""
    s = f'<path d="M2 5H38L35 41Q34 47 27 47H13Q6 47 5 41Z" fill="{c}" {W}/><ellipse cx="20" cy="6" rx="18" ry="4.5" fill="#EAF4FB" {W}/><path d="M4 22H36M4.6 29H35.4" stroke="#fff" stroke-width="2.4" opacity=".85"/>'
    return s + (f'<path d="M23 9L15 20L25 28L17 44" stroke="{INK}" stroke-width="3.6" fill="none" stroke-linejoin="round" stroke-linecap="round"/>' if crack else "")


BAD = "#FF8E88"
OLDC = "#B9A27F"


def shelves(cols, per=7, rows=4):
    """湯のみの棚。cols は左下から並べる湯のみ(None は空き)"""
    s = f'<rect x="-4" y="-2" width="{per*46+4}" height="{rows*56+1}" rx="4" fill="#4A3A2C" opacity=".75"/>'
    for r in range(rows):
        s += f'<rect x="-4" y="{r*56+49}" width="{per*46+4}" height="6" rx="2" fill="#B9834F" stroke="#fff" stroke-width="1.5"/>'
    for i, c in enumerate(cols):
        if c:
            s += g(i % per * 46, (rows - 1 - i // per) * 56, cup(c, c == BAD))
    return (f"-6 -4 {per*46+8} {rows*56+5}", s)


def light(end, who=None):
    """進化の光。end = 光がとどく所(0〜1)。who = 立っている3人"""
    who = who or [g(78, 44, kid(), 1), g(168, 14, gan.man(O), .95), g(252, 14, old(GY if end < .8 else "#FF9A93"), .95)]
    s = f'<defs><linearGradient id="L"><stop offset="0" stop-color="{Y}" stop-opacity=".95"/><stop offset="{end*.55}" stop-color="{Y}" stop-opacity=".62"/><stop offset="{end}" stop-color="{Y}" stop-opacity=".04"/></linearGradient></defs>'
    s += '<path d="M42 46L330 -4V124L42 78Z" fill="url(#L)"/>'
    s += f'<path d="M0 52H24L42 42V82L24 72H0Z" fill="#7D8796" {W}/><path d="M42 42V82" stroke="{Y}" stroke-width="6" stroke-linecap="round"/><rect x="8" y="56" width="8" height="5" rx="2" fill="{RD}"/>'
    return ("-3 -6 336 132", s + "".join(who))


def shark(k):
    return f'<path d="M2 30Q22 8 58 14L66 0L76 17Q96 22 106 30L124 14L118 34L124 52L106 38Q92 50 62 50L52 62L46 49Q18 48 2 30Z" fill="#7F93A8" {W}/><circle cx="22" cy="27" r="3" fill="{INK}"/><path d="M10 38Q20 42 30 39" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/><path d="M40 24V36M46 23V37" stroke="{INK}" stroke-width="2" opacity=".6"/>'


def germline():
    c = gan.cell("#BDEBFF", B)
    s = "".join(f'<circle cx="{25+i*72}" cy="25" r="30" fill="{B}" opacity=".28"/>' + g(i * 72, 0, c) for i in range(3))
    return ("-6 -6 210 62", s + "".join(f'<path d="M{57+i*72} 16L{65+i*72} 25L{57+i*72} 34" stroke="{Y}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for i in range(2)))


def hydra(c="#6FD3BE", bud=False):
    s = ""
    for d in ("M40 40Q20 30 4 40", "M40 38Q24 14 8 12", "M40 36Q36 14 26 0", "M40 36Q46 14 56 0", "M40 38Q56 14 74 12", "M40 40Q60 30 78 42"):
        s += st(d, 5, c, 2)
    if bud:
        s += g(46, 40, st("M2 42Q18 36 24 24", 9, c) + "".join(st(d, 3.5, c, 1.5) for d in ("M24 24Q14 14 10 16", "M24 22Q22 10 24 4", "M24 22Q34 12 40 14")) + f'<circle cx="24" cy="23" r="7" fill="{c}"/>')
    s += st("M40 42Q34 74 42 112", 16, c) + f'<path d="M40 42Q34 74 42 112" stroke="#fff" stroke-width="3" opacity=".35" fill="none"/><ellipse cx="40" cy="40" rx="11" ry="9" fill="{c}"/><path d="M30 118H54" stroke="{c}" stroke-width="8" stroke-linecap="round"/>'
    return s


def helix(c, n):
    return os_.helix(c, n)


def sieve():
    H = lambda x, y, k, c="#FF6B6B", n="#C94B4B", r=0: g(x, y, os_.helix(c, n)[1], k, r)
    s = '<path d="M20 58H220L188 92H52Z" fill="#6B7483" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>'
    s += "".join(f'<path d="M{44+i*22} 60L{62+i*17.5} 90" stroke="#C9CDD6" stroke-width="2.5"/>' for i in range(8)) + '<path d="M30 69H210M42 80H198" stroke="#C9CDD6" stroke-width="2.5"/>'
    s += st("M16 57H224", 8, Y, 2)
    s += H(36, 2, .5) + H(92, -2, .5) + H(148, 2, .5)
    for x, y in ((66, 104), (106, 112), (146, 104), (84, 136), (126, 138)):
        s += H(x, y, .28, "#FF9A93", "#C98A86")
    return ("12 -6 216 180", s)


def family():
    d = lambda k: os_.helix(RD, "#C94B4B")[1]
    s = g(0, 0, gan.man("#C9CDD6")) + g(70, 32, kid("#C9CDD6"), .98)
    return ("-2 -1 128 108", s + g(9, 36, f'<rect x="20" y="-4" width="60" height="120" rx="20" fill="#fff"/>' + d(1), .32) + g(82, 62, f'<rect x="20" y="-4" width="60" height="120" rx="20" fill="#fff"/>' + d(1), .27))


def artery(hard=False):
    s = f'<rect x="2" y="8" width="126" height="46" rx="14" fill="{RD}" {W}/><rect x="2" y="20" width="126" height="22" fill="#A92B35"/>'
    if hard:
        s = f'<rect x="2" y="8" width="126" height="46" rx="6" fill="#B9A9A0" {W}/><rect x="2" y="25" width="126" height="12" fill="#A92B35"/><path d="M14 16L24 22M44 13L52 21M78 15L90 22M106 13L114 21M20 46L30 41M60 48L70 42M98 47L108 41" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
    else:
        s += "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="5" fill="#FFB3AE"/>' for x, y in ((22, 31), (48, 28), (76, 34), (104, 29)))
    return s


def tendon(hard=False):
    if hard:
        s = "".join(f'<path d="M6 {y}H134" stroke="{c}" stroke-width="9" stroke-linecap="round"/>' for y, c in ((14, "#C9B89A"), (27, "#B7A382"), (40, "#C9B89A"), (53, "#B7A382")))
        s = f'<rect x="1" y="6" width="138" height="55" rx="8" fill="#fff"/>' + s
        return s + "".join(f'<path d="M{x} 8V59" stroke="{INK}" stroke-width="3" opacity=".75"/>' for x in (24, 48, 72, 96, 118))
    d = lambda y: f"M6 {y}Q22 {y-12} 38 {y}T70 {y}T102 {y}T134 {y}"
    return st("M8 34Q22 24 38 34T70 34T102 34T132 34", 50, "#F6B8AE", 2.5) + "".join(f'<path d="{d(y)}" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round"/>' for y, c in ((18, "#FFE3DD"), (30, "#E98F84"), (42, "#FFE3DD"), (53, "#E98F84")))


def house_leak():
    s = f'<path d="M20 66L100 10L180 66V150H20Z" fill="#F6E7CC" {W}/><path d="M8 72L62 34M82 20L100 7L146 40M166 54L192 72" stroke="#fff" stroke-width="17" stroke-linecap="round" fill="none"/><path d="M8 72L62 34M82 20L100 7L146 40M166 54L192 72" stroke="#8A6A55" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    drop = lambda x, y: f'<path d="M{x} {y}Q{x+7} {y+11} {x} {y+15}Q{x-7} {y+11} {x} {y}Z" fill="{B}" stroke="#2F7FB5" stroke-width="1.2"/>'
    s += "".join(drop(72, y) for y in (38, 64, 90)) + "".join(drop(154, y) for y in (58, 84))
    for x in (72, 146):
        s += f'<path d="M{x-20} 118H{x+20}L{x+14} 148H{x-14}Z" fill="#8E97A6" {W}/><ellipse cx="{x}" cy="118" rx="20" ry="5" fill="{B}" {W}/>'
    return ("-2 -6 204 160", s)


WR = f'<path d="M12 0Q22 2 24 12L22 18L56 52Q62 58 56 64Q50 68 45 62L12 28L6 29Q-4 26 -3 15L6 22L14 18L16 10Z" fill="#C9CDD6" {W}/>'


def repair(help_):
    c = B if help_ else RD
    dna = g(0, 0, os_.helix("#FFFFFF", "#C9CDD6")[1] + gan.crack(50, 56, 1.8))
    blob = f'<path d="M4 60Q0 14 34 14Q68 14 64 60Q60 70 34 70Q8 70 4 60Z" fill="{c}" {W}/><circle cx="24" cy="36" r="4" fill="{INK}"/><circle cx="44" cy="36" r="4" fill="{INK}"/>'
    if help_:
        s = dna + g(76, 34, blob + f'<path d="M25 49Q34 57 43 49" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>') + st("M82 74L66 60", 8, c) + g(48, 12, WR, .72)
    else:
        s = dna + g(66, 34, blob + f'<path d="M25 53Q34 46 43 53M18 26L29 31M50 26L39 31" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>') + st("M72 72L40 72M74 86L42 88", 8, c) + g(142, 38, WR, .8, 0)
    return ("16 -2 178 114" if not help_ else "16 -2 128 114", s)


def tree3():
    s = "".join(st(d, w, "#A8743F", 2.5) for d, w in (("M100 96Q98 62 100 24", 12), ("M100 74Q60 70 24 28", 9), ("M100 74Q140 70 176 28", 9), ("M100 92L74 108M100 92L126 108", 9)))
    for x, c in ((22, "#FF9A93"), (100, Y), (178, B)):
        s += f'<circle cx="{x}" cy="18" r="16" fill="{c}" {W}/><circle cx="{x-16}" cy="26" r="10" fill="{c}" {W}/><circle cx="{x+16}" cy="26" r="10" fill="{c}" {W}/><circle cx="{x}" cy="22" r="14" fill="{c}"/>'
    return ("-8 -2 216 118", s)


def lineage():
    n = 6
    P = " ".join(f"{'M' if i == 0 else 'L'}{25+i*62} 52" for i in range(n))
    s = "".join(g(i * 62, 0, (gan.man if i % 2 else gan.woman)(("#C9CDD6", O)[i == n - 1])) for i in range(n))
    return (f"-2 -1 {n*62} 108", s + f'<path d="{P}" stroke="{Y}" stroke-width="5"/>' + "".join(f'<circle cx="{25+i*62}" cy="52" r="8" fill="{Y}" stroke="{INK}" stroke-width="1.5"/>' for i in range(n)))


def broken():
    a = '<path d="M2 14L14 24L20 12L30 26L26 47H13Q6 47 5 41Z"'
    c = f'fill="#4FA3DD" {W}/>'
    return ("-26 2 100 54", g(0, 0, a + c) + g(44, 38, f'<path d="M0 0L16 -8L22 6L8 12Z" {c}', 1.1) + g(-22, 44, f'<path d="M0 0L14 -10L18 6Z" {c}', 1.1) + g(38, 10, f'<path d="M0 0L12 -4L10 10Z" {c}'))


def worms(cols):
    return ("-4 -4 222 172", "".join(g((i % 2) * 112, i // 2 * 40, os_.nematode(c), 1) for i, c in enumerate(cols)))


one = lambda s, vb: (vb, s)
C = "#4FA3DD"
WORM = "#F4F1E6"
os_.FIG.clear()
os_.FIG.update({
    "molerat": MOLE, "cells_new": NEWC, "germline": germline(),
    "man": one(gan.man(O), "4 -1 42 108"), "man60": one(gan.man("#F79A7A"), "4 -1 42 108"), "man_b": one(gan.man(B), "4 -1 42 108"), "old": one(old(), "0 6 72 104"),
    "kid": one(kid(), "6 0 38 78"), "kids": ("4 0 238 78", "".join(g(i * 48, 0, kid()) for i in range(5))),
    "cup": one(cup(), "0 0 40 49"), "cup_broken": broken(),
    "cups100": ("-2 -1 902 252", "".join(g(i % 20 * 45, i // 20 * 50, cup()) for i in range(100))),
    "cups28": shelves([C] * 28), "cups8": shelves([C] * 8), "cups2": shelves([C] * 2), "cups_safe": shelves([C] * 28),
    "cups_bad100": shelves([BAD] * 28), "cups_bad2": shelves([BAD] * 2),
    "shelf": shelves(([C] * 9 + [OLDC]) * 3, 10, 3),
    "light": light(.66), "light_long": light(1.15), "light_shark": light(1.15, [g(72, 52, shark(1), .38), g(132, 42, shark(1), .62), g(222, 32, shark(1), .86)]),
    "gene_bad": helix(RD, "#C94B4B"), "gene_y": helix(Y, "#D9A93B"),
    "hydra": one(hydra(), "-2 -4 86 128"), "hydra_bud": one(hydra(bud=True), "-2 -4 96 128"), "hydras": ("-2 -4 260 128", "".join(g(i * 88, 0, hydra()) for i in range(3))),
    "crowd0": os_.crowd([GN] * 9, 3), "crowd1": os_.crowd([GN] * 4 + [RD] + [GN] * 4, 3), "crowd2": os_.crowd([RD] * 9, 3),
    "sieve": sieve(), "family": family(), "artery": one(artery(), "0 4 130 54"), "artery_hard": one(artery(True), "0 4 130 54"),
    "tendon": one(tendon(), "-22 2 184 64"), "tendon_hard": one(tendon(True), "0 4 140 60"),
    "house_leak": house_leak(), "repair_block": repair(False), "repair_help": repair(True), "tree3": tree3(), "lineage": lineage(),
    "worm_w": one(os_.nematode(WORM), "-4 -4 112 58"), "worm_b": one(os_.nematode(B), "-4 -4 112 58"), "worms_half": worms([WORM, B, B, WORM, WORM, B, B, WORM]), "worms_white": worms([WORM, WORM, WORM, B, WORM, WORM, WORM, WORM]),
    "fish_r": one(os_.fish("#FF9A93"), "2 -2 94 52"), "fish_b": one(os_.fish(B), "2 -2 94 52"),
})
if __name__ == "__main__":
    os_.main()
