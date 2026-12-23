"""ゾウとがんの回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_zou_gan_figs.py scripts/naze_zou_gan_scenes.txt <作業フォルダ>
色: 薄赤=がん・傷、水色=ゾウ・守り、オレンジ=人間、黄=数字・答え。部品と書き出しは naze_osu_figs.py を使う"""
import importlib.util, math
from pathlib import Path

spec = importlib.util.spec_from_file_location("osu_figs", Path(__file__).with_name("naze_osu_figs.py"))
os_ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(os_)
B, O, RD, Y, GN, GY, INK, W, g = os_.B, os_.O, os_.RD, os_.Y, os_.GN, os_.GY, os_.INK, os_.W, os_.g
SKIN, NUC = "#F8DDB0", "#D99A5B"
crack = lambda x, y, k=1: g(x, y, f'<path d="M0 -12L-5 -4L4 0L-3 5L2 13" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linejoin="round" stroke-linecap="round"/>', k)


def cell(c=SKIN, n=NUC, hurt=False):
    s = f'<path d="M25 2Q44 0 48 20Q52 42 32 48Q10 52 3 34Q-3 8 25 2Z" fill="{c}" {W}/><circle cx="25" cy="25" r="12" fill="{n}"/>'
    return s + (crack(25, 25) if hurt else f'<circle cx="21" cy="21" r="3" fill="#fff" opacity=".6"/>')


bad = lambda: cell("#FFC2BC", RD, True)


def grid(items, per, d=54):
    rows = math.ceil(len(items) / per)
    return (f"-4 -4 {per*d+4} {rows*d+4}", "".join(g(i % per * d, i // per * d, s) for i, s in enumerate(items)))


def dying(k=1):
    """小さくちぎれていく細胞"""
    P = [(14, 16, 11), (36, 12, 8), (40, 34, 10), (18, 38, 8), (54, 24, 5), (4, 30, 4), (28, 25, 5), (52, 46, 4), (30, 52, 4)]
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#E9B7B0" if i % 2 else "#FFC2BC"}" {W}/>' for i, (x, y, r) in enumerate(P))


def guard(c="#3F7FD9", face="ok", hurt=False):
    """見張り番(帽子をかぶった丸いキャラ)"""
    s = f'<path d="M6 66Q4 38 30 38Q56 38 54 66Z" fill="{c}" {W}/><circle cx="30" cy="30" r="20" fill="#FFE8CC" {W}/>'
    s += f'<path d="M10 22Q10 4 30 4Q50 4 50 22Z" fill="{c}" {W}/><path d="M6 22H54" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M6 22H54" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><circle cx="30" cy="13" r="4.5" fill="{Y}"/><circle cx="42" cy="54" r="4" fill="{Y}"/>'
    if face == "sleep":
        s += f'<path d="M18 33Q22 36 26 33M34 33Q38 36 42 33" stroke="{INK}" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    elif face == "down":
        s += f'<path d="M19 29l6 6m0-6l-6 6M35 29l6 6m0-6l-6 6" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/><path d="M26 42Q30 39 34 42" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    else:
        s += f'<circle cx="22" cy="33" r="2.7" fill="{INK}"/><circle cx="38" cy="33" r="2.7" fill="{INK}"/><path d="M25 40Q30 44 35 40" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    return s


def guards(n, per, cols=None, gx=62, gy=72):
    rows = math.ceil(n / per)
    return (f"-2 0 {per*gx+2} {rows*gy}", "".join(g(i % per * gx, i // per * gy, guard((cols or ["#3F7FD9"])[i % len(cols or [1])])) for i in range(n)))


def man(c=O):
    return f'<circle cx="25" cy="15" r="13" fill="{c}" {W}/><path d="M8 72V46Q8 31 25 31Q42 31 42 46V72H36V104H27V80H23V104H14V72Z" fill="{c}" {W}/>'


def woman(c=O):
    return f'<circle cx="25" cy="15" r="13" fill="{c}" {W}/><path d="M25 31Q38 31 40 44L47 80H36V104H27V82H23V104H14V80H3L10 44Q12 31 25 31Z" fill="{c}" {W}/>'


def blueprint(hurt=False):
    s = f'<rect x="2" y="2" width="96" height="76" rx="5" fill="#2F6FC4" {W}/><path d="M2 21H98M2 40H98M2 59H98M26 2V78M50 2V78M74 2V78" stroke="#8FC0F5" stroke-width="1" opacity=".6"/>'
    s += '<circle cx="50" cy="19" r="8" stroke="#fff" stroke-width="3" fill="none"/><path d="M50 27V50M34 36H66M50 50L38 68M50 50L62 68" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>'
    if hurt:
        s += f'<path d="M66 0L56 22L72 34L58 52L70 80" stroke="{RD}" stroke-width="7" fill="none" stroke-linejoin="round"/>'
    return s


def button(c, icon):
    return f'<rect x="4" y="44" width="92" height="34" rx="8" fill="{GY}" {W}/><path d="M14 46Q14 14 50 14Q86 14 86 46Z" fill="{c}" {W}/>{icon}<path d="M72 6L60 28L74 38L62 58" stroke="{INK}" stroke-width="5" fill="none" stroke-linejoin="round"/>'


def tumor():
    P = [(30, 22), (62, 18), (14, 50), (46, 46), (78, 48), (30, 76), (64, 76)]
    return "".join(g(x, y, bad(), .82) for x, y in P)


def spread():
    return ("0 0 190 130", g(0, 20, tumor(), .85) + g(136, 6, bad(), .7) + g(150, 78, bad(), .7) + f'<path d="M104 46L128 30M106 82L142 94" stroke="{RD}" stroke-width="5" stroke-dasharray="8 7" stroke-linecap="round"/>')


def kuji():
    """「くじ」と書いた四角い箱から、三角の紙くじが飛び出す"""
    s = g(26, 22, f'<path d="M-13 -11H13L0 13Z" fill="#fff" stroke="{INK}" stroke-width="1.5"/>', 1, -14) + g(70, 18, f'<path d="M-13 -11H13L0 13Z" fill="{RD}" {W}/>', 1, 16)
    return s + f'<path d="M4 44L18 30H82L96 44Z" fill="#B9763A" {W}/><ellipse cx="50" cy="37" rx="20" ry="5" fill="{INK}"/><rect x="4" y="44" width="92" height="56" rx="4" fill="#D9A05B" {W}/><text x="50" y="85" font-family="Noto Sans CJK JP" font-weight="900" font-size="34" text-anchor="middle" fill="{INK}">くじ</text>'


def carton(face=""):
    return f'<path d="M10 32L20 8H60L70 32V100H10Z" fill="#fff" stroke="{GY}" stroke-width="2.5" stroke-linejoin="round"/><path d="M20 8V0H60V8Z" fill="#7FB8F0"/><path d="M10 32H70" stroke="{GY}" stroke-width="2.5"/><rect x="10" y="52" width="60" height="30" fill="#5CA5EE"/><path d="M40 57Q49 69 40 76Q31 69 40 57Z" fill="#fff"/>{face}'


def bin_(inner=""):
    return f'<g transform="translate(26 0) rotate(14 30 40) scale(.62)">{inner}</g><path d="M8 48H84L76 116H16Z" fill="#8E97A6" {W}/><path d="M4 48H88" stroke="#fff" stroke-width="11" stroke-linecap="round"/><path d="M4 48H88" stroke="#6B7483" stroke-width="7" stroke-linecap="round"/><path d="M30 60L33 106M46 60V106M62 60L59 106" stroke="#6B7483" stroke-width="4" stroke-linecap="round"/>'


def fridge():
    return f'<rect x="4" y="2" width="68" height="124" rx="8" fill="#E8EEF5" {W}/><path d="M4 46H72" stroke="{GY}" stroke-width="3"/><path d="M14 22V38M14 56V84" stroke="#7D8796" stroke-width="5" stroke-linecap="round"/><rect x="40" y="58" width="20" height="16" fill="{Y}"/><circle cx="50" cy="57" r="2.5" fill="{RD}"/>'


def zombie_dna():
    vb, s = os_.helix("#7BC67B", "#4E9A6A")
    s += f'<circle cx="41" cy="40" r="9" fill="#fff"/><circle cx="60" cy="40" r="9" fill="#fff"/><circle cx="42" cy="41" r="3.5" fill="{INK}"/><circle cx="59" cy="41" r="3.5" fill="{INK}"/><path d="M42 60H60M46 56V64M51 56V64M56 56V64" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/><path d="M22 52L4 46M78 52L96 46" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M24 52L5 46M76 52L95 46" stroke="#7BC67B" stroke-width="6" stroke-linecap="round"/>'
    return ("0 0 100 112", s)


def broken_dna():
    vb, s = os_.helix("#8A8F99", "#A9AEB8")
    return (vb, s + crack(50, 56, 2))


def switch(on=True):
    vb, s = os_.helix("#8A8F99", "#A9AEB8")
    return ("20 0 110 112", s + f'<path d="M72 56H88" stroke="#fff" stroke-width="5"/><rect x="86" y="36" width="36" height="42" rx="7" fill="{Y}" {W}/><circle cx="104" cy="57" r="11" fill="{RD}" {W}/>')


def mito(hole=False):
    s = f'<rect x="2" y="2" width="126" height="66" rx="33" fill="#F39A6B" {W}/><path d="M20 36Q26 12 36 36T54 36T72 36T90 36T110 36" stroke="#B9552E" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if hole:
        s += f'<path d="M78 14L92 24L108 16L104 34L116 46L98 48L90 62L80 48L64 46L76 34Z" fill="{INK}" stroke="{RD}" stroke-width="4" stroke-linejoin="round"/>'
    return s


def hyrax(c="#A9825A"):
    return f'<path d="M22 58V70M36 62V70M74 62V70M88 58V70" stroke="{c}" stroke-width="8" stroke-linecap="round"/><path d="M12 38Q12 22 32 22Q50 8 80 16Q104 26 100 52Q96 64 70 64H34Q10 60 12 38Z" fill="{c}" {W}/><circle cx="34" cy="21" r="6" fill="{c}" {W}/><circle cx="24" cy="35" r="3.2" fill="{INK}"/><circle cx="11" cy="42" r="3" fill="{INK}"/><path d="M16 49Q21 52 26 49" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'


def molerat():
    c = "#F2B5A7"
    return f'<path d="M98 52Q112 54 118 46" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M30 60V70M44 62V70M76 62V70M90 58V70" stroke="{c}" stroke-width="7" stroke-linecap="round"/><path d="M10 42Q10 24 34 24Q60 16 86 26Q104 36 100 54Q94 64 66 64H34Q10 60 10 42Z" fill="{c}" {W}/><path d="M50 28Q46 36 50 44M64 26Q60 34 64 42M78 28Q74 36 78 44" stroke="#D08A7C" stroke-width="2.5" fill="none" stroke-linecap="round"/><circle cx="28" cy="36" r="2.2" fill="{INK}"/><path d="M8 48L4 60M13 50L11 62" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'


def copies():
    """19個のコピー。長い5本と、途中で切れた14本"""
    s = ""
    for i in range(19):
        h = 90 if i < 5 else (34, 26, 40, 30)[i % 4]
        s += f'<rect x="{i*20}" y="{92-h}" width="13" height="{h}" rx="4" fill="{B if i < 5 else GY}" {W}/>'
    return ("-3 -2 380 98", s)


def sperm():
    p = "M34 24Q48 8 60 24T86 24T112 20"
    return f'<path d="{p}" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/><path d="{p}" stroke="{B}" stroke-width="5" fill="none" stroke-linecap="round"/><ellipse cx="20" cy="24" rx="17" ry="12" fill="{B}" {W}/>'


def oldmouse():
    """老けたネズミ(杖とひげ)"""
    return f'<path d="M84 60Q108 62 112 42" stroke="#C9CDD6" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M14 46Q18 26 46 24Q88 20 92 54Q92 70 66 70H32Q10 66 14 46Z" fill="#C9CDD6" {W}/><circle cx="42" cy="22" r="12" fill="#C9CDD6" {W}/><circle cx="42" cy="22" r="6" fill="#F2B5A7"/><path d="M22 41Q26 44 30 41" stroke="{INK}" stroke-width="2.5" fill="none" stroke-linecap="round"/><path d="M18 34L30 32" stroke="#fff" stroke-width="4" stroke-linecap="round"/><path d="M10 54Q12 70 24 74Q30 62 26 54Z" fill="#fff"/><circle cx="12" cy="49" r="3.5" fill="{INK}"/><path d="M4 78V44Q4 36 -4 38" stroke="#A8743F" stroke-width="5" fill="none" stroke-linecap="round"/>'


one = lambda s, vb: (vb, s)
C = cell()
os_.FIG.clear()
os_.FIG.update({
    "cell": one(C, "-3 -3 58 56"), "bad": one(bad(), "-3 -3 58 56"), "cells2": grid([C] * 2, 2), "cells4": grid([C] * 4, 2), "cells28": grid([C] * 28, 7),
    "cells_new": grid([C, C, cell("#BDEBFF", B), C, cell("#BDEBFF", B), C, C, C, cell("#BDEBFF", B), C, cell("#BDEBFF", B), C], 4),
    "die": one(dying(), "-4 -2 66 62"), "dies": grid([g(0, 0, dying(), .85)] * 6, 3, 58), "news2": grid([cell("#BDEBFF", B)] * 2, 2),
    "skin_bad": grid([C, bad(), C, bad(), bad(), C, bad(), C, C, bad(), C, bad()], 4), "skin_ok": grid([C, g(0, 0, dying(), .8), C, C, g(0, 0, dying(), .8), C, C, C, C, g(0, 0, dying(), .8), C, C], 4),
    "guard": one(guard(), "0 0 60 70"), "guard_down": one(g(70, 0, guard(GY, "down"), 1, 90), "-2 -4 76 68"), "guard_sleep": one(guard("#6E86A8", "sleep") + f'<text x="56" y="16" font-family="Noto Sans CJK JP" font-weight="900" font-size="22" fill="#fff">Z</text>', "0 -4 74 74"),
    "guard_hurt": one(guard(GY, "down") + crack(18, 54, .9), "0 0 60 70"),
    "guard2": guards(2, 2, [O, "#3F7FD9"]), "guard2b": guards(2, 2), "guards40": guards(40, 10), "guards19": guards(19, 7, ["#5CC8F2", "#7BD6D0", "#8FA8F0", "#4FB3E0", "#A7C8F0"]), "guards6": guards(6, 3), "guard_y": one(guard("#E0A91E"), "0 0 60 70"),
    "guards3": ("-2 0 188 72", g(0, 0, guard()) + g(62, 0, guard("#E0A91E")) + g(124, 0, guard("#E0A91E"))),
    "man": one(man(), "4 -1 42 108"), "blueprint": one(blueprint(), "0 0 100 80"), "blueprint_bad": one(blueprint(True), "0 -2 100 84"),
    "btn_go": one(button(GN, '<path d="M50 20V42M39 31H61" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'), "0 2 100 80"),
    "btn_stop": one(button(RD, '<rect x="40" y="22" width="20" height="20" rx="3" fill="#fff"/>'), "0 2 100 80"),
    "tumor": one(tumor(), "6 10 122 112"), "spread": spread(), "kuji": one(kuji(), "0 0 100 104"),
    "carton": one(carton(), "6 -2 68 106"), "carton_bin": one(bin_(carton()), "0 -10 92 130"), "cell_bin": one(bin_(g(2, 20, bad(), 1.5)), "0 -4 92 124"), "fridge": one(fridge(), "0 -2 76 132"),
    "zombie": zombie_dna(), "dna_broken": broken_dna(), "dnas_broken": ("20 0 190 112", broken_dna()[1] + g(65, 0, broken_dna()[1]) + g(130, 0, broken_dna()[1])), "dna_switch": switch(),
    "mito_hole": one(mito(True), "0 -2 130 74"), "hyrax": one(hyrax(), "4 6 102 70"), "molerat": one(molerat(), "0 14 122 62"),
    "copies": copies(), "sperm": one(sperm(), "0 4 118 40"), "oldmouse": one(oldmouse(), "-10 6 126 76"),
    "old": one(cell("#CFC3AE", "#8A7A62", True), "-3 -3 58 56"),
    "men4": ("0 -1 196 108", "".join(g(i * 49, 0, man(RD if i == 0 else GY)) for i in range(4))),
    "women6": ("0 -1 296 108", "".join(g(i * 49, 0, woman(RD if i == 0 else GY)) for i in range(6))),
})
if __name__ == "__main__":
    os_.main()
