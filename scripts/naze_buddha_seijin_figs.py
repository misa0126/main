"""聖人ヨサファトの回の自作の絵(着がえる王子・電池のおもちゃ・箱・井戸のたとえ)と旅の地図。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_buddha_seijin_figs.py scripts/naze_buddha_seijin_scenes.txt <作業フォルダ> [Natural Earth を置くフォルダ]
色: オレンジ=仏教、水色=キリスト教、緑=イスラム、紫=マニ教、薄赤=苦しみ・獣、黄=結論"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("os_", Path(__file__).with_name("naze_osu_figs.py"))
os_ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(os_)
W, g, INK = os_.W, os_.g, os_.INK
O, B, GN, PU, RD, Y = "#FF9F3F", "#5CC8F2", "#5DBB6A", "#A98BE0", "#E8605C", "#FFE45C"
SK, HAIR, GOLD = "#F3C9A0", "#3A2A26", "#FFD34D"


def person(robe, hat="", back="", hair=True, face="smile", trim="#fff", chest=""):
    """丸い頭の人(60×92)。back=頭の後ろ、hat=頭の上"""
    s = back + f'<path d="M30 40Q12 42 8 88Q30 93 52 88Q48 42 30 40Z" fill="{robe}" {W}/>'
    s += f'<path d="M14 60Q20 70 28 66M46 60Q40 70 32 66" stroke="{trim}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".85"/>'
    s += f'<circle cx="30" cy="26" r="17" fill="{SK}" {W}/>'
    if hair:
        s += f'<path d="M13.5 25Q12 9 30 9Q48 9 46.5 25Q42 15 30 16Q18 15 13.5 25Z" fill="{HAIR}"/>'
    s += f'<circle cx="24" cy="27" r="2.1" fill="{INK}"/><circle cx="36" cy="27" r="2.1" fill="{INK}"/>'
    m = {"smile": "M25 33Q30 37 35 33", "frown": "M25 35Q30 31 35 35"}[face]
    s += f'<path d="{m}" stroke="{INK}" stroke-width="1.9" fill="none" stroke-linecap="round"/>'
    if face == "frown":
        s += f'<path d="M20 21L27 24M40 21L33 24" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>'
    return s + chest + hat


halo = f'<circle cx="30" cy="25" r="23" fill="{GOLD}" opacity=".35"/><circle cx="30" cy="25" r="23" fill="none" stroke="{GOLD}" stroke-width="3.5"/>'
cross = '<path d="M30 48V64M24.5 53H35.5" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/>'
bun = f'<circle cx="30" cy="6" r="6.5" fill="{HAIR}" stroke="#fff" stroke-width="2"/><path d="M15 17Q30 9 45 17" stroke="{GOLD}" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="30" cy="12.5" r="3" fill="{RD}"/>'
diadem = f'<path d="M16 16L18 5L24 11L30 2L36 11L42 5L44 16Q30 10 16 16Z" fill="{GOLD}" {W}/>'
turban = f'<path d="M12 20Q8 2 30 1Q52 2 48 20Q30 10 12 20Z" fill="#fff" stroke="#cfd6dc" stroke-width="1.5"/><path d="M14 15Q28 12 40 3M22 15Q36 12 46 9" stroke="#b9c4cc" stroke-width="2" fill="none"/><circle cx="30" cy="10" r="3.2" fill="{GN}"/>'
mcap = f'<path d="M15 18L19 0H41L45 18Q30 11 15 18Z" fill="#fff" stroke="#cfd6dc" stroke-width="1.5"/><path d="M17 11Q30 5 43 11" stroke="{PU}" stroke-width="3" fill="none"/>'
kippa = '<path d="M17 14Q20 6 30 6Q40 6 43 14Q30 9 17 14Z" fill="#F0E6D0" stroke="#fff" stroke-width="1.5"/>'
beard = lambda c: f'<path d="M14 28Q14 50 30 54Q46 50 46 28Q42 36 36 34Q30 31 24 34Q18 36 14 28Z" fill="{c}" stroke="#fff" stroke-width="1.5"/>'
hood = '<path d="M11 32Q8 5 30 5Q52 5 49 32Q46 14 30 14Q14 14 11 32Z" fill="#8A6A4F" stroke="#fff" stroke-width="2.5"/>'
staff = '<path d="M57 34V90" stroke="#C79A62" stroke-width="4" stroke-linecap="round"/>'

pr = {"b": person(O, bun), "i": person(GN, turban, hair=False), "m": person(PU, mcap, hair=False), "c": person(B, diadem, halo, chest=cross),
      "h": person("#E9E2D2", kippa, trim="#8FA3C8"), "y": person("#F0EBDD", diadem, trim="#C9BFA6"), "s": person("#9A7B5E", "", halo, chest=cross)}
king = lambda c, f: person(c, beard("#6B4A3A") + diadem, face=f)
sensei = person("#8A6A4F", beard("#F2F2F2") + hood, staff, hair=False)


def battery(c):
    return f'<rect x="13" y="0" width="14" height="8" rx="2" fill="#E6E9EE" {W}/><rect x="4" y="7" width="32" height="56" rx="5" fill="{c}" {W}/><rect x="4" y="7" width="32" height="13" rx="4" fill="#fff" opacity=".45"/><path d="M20 26V38M14 32H26M14 52H26" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'


def toy(c=None):
    """台の上の王子。台に電池の入る穴がある"""
    s = g(20, 0, pr["y"]) + f'<rect x="4" y="88" width="92" height="44" rx="8" fill="#6E7F99" {W}/><rect x="16" y="96" width="68" height="28" rx="5" fill="#26303F"/>'
    return s + (g(69.5, 97.6, battery(c), .62, 90) if c else '<path d="M44 110H56" stroke="#8FA0B8" stroke-width="3" stroke-dasharray="4 4"/>')


def palace():
    P, D = "#F3DDB3", "#D9A35B"
    dome = lambda x, y, r: f'<path d="M{x-r} {y}Q{x-r*1.15} {y-r} {x} {y-r*1.7}Q{x+r*1.15} {y-r} {x+r} {y}Z" fill="{D}" {W}/><path d="M{x} {y-r*1.7}V{y-r*1.7-9}" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>'
    s = dome(120, 52, 30) + dome(28, 58, 17) + dome(212, 58, 17)
    s += f'<rect x="10" y="58" width="36" height="92" fill="{P}" {W}/><rect x="194" y="58" width="36" height="92" fill="{P}" {W}/><rect x="42" y="52" width="156" height="98" fill="{P}" {W}/>'
    s += "".join(f'<path d="M{x} 92V78Q{x+8} 66 {x+16} 78V92Z" fill="{D}"/>' for x in (20, 204, 56, 168))
    return s + '<path d="M84 150V92Q120 52 156 92V150Z" fill="#5B4636"/>'


def box(c, d, tar=False):
    s = f'<path d="M4 26Q4 8 20 8H60Q76 8 76 26V30H4Z" fill="{c}" {W}/><rect x="4" y="28" width="72" height="34" rx="3" fill="{c}" {W}/><path d="M4 30H76" stroke="{d}" stroke-width="4"/>'
    if tar:
        s += '<path d="M10 30V44Q14 50 18 44V38Q22 34 26 40V52Q31 58 35 51V36Q44 32 50 40V46Q55 52 60 45V34Q66 34 70 40V30Z" fill="#120E10"/>'
    else:
        s += '<path d="M14 14L22 22M64 12L58 20" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>'
    return s + f'<rect x="34" y="24" width="12" height="15" rx="3" fill="{d}" {W}/>'


def letter(n):
    dots = "".join(f'<circle cx="{x}" cy="72" r="6.5" fill="{O if n == 1 else B}"/>' for x in ((58,) if n == 1 else (48, 68)))
    p = "M84 12Q90 30 86 42Q82 52 66 52H10"
    return f'<path d="{p}" stroke="#101018" stroke-width="17" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="{p}" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + dots


def well():
    """地面の切り口。穴の上の木の枝に男がつかまる(獣・ネズミ・竜・ハチミツは別の絵で足す)"""
    E, D = "#A9764A", "#3A2A22"
    s = f'<path d="M0 46H78V150H0Z" fill="{E}"/><path d="M162 46H220V150H162Z" fill="{E}"/><path d="M78 140H162V150H78Z" fill="{E}"/>'
    s += f'<rect x="78" y="46" width="84" height="94" fill="{D}"/><path d="M0 46H78M162 46H220" stroke="#6FBF5B" stroke-width="7"/><path d="M78 46V140H162V46" stroke="#7B5232" stroke-width="3" fill="none"/>'
    s += f'<path d="M28 52Q32 84 70 80Q104 84 98 60L84 50Z" fill="#4A352A"/>'
    s += '<path d="M66 48Q62 62 54 74M68 48Q68 64 68 78M71 48Q76 62 84 72" stroke="#8B5A33" stroke-width="5" fill="none" stroke-linecap="round"/>'
    s += '<path d="M61 50Q66 30 62 8H76Q74 22 80 18L146 14L147 20L84 27Q76 30 77 50Z" fill="#8B5A33" stroke="#fff" stroke-width="1.6"/>'
    s += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#5DBB6A" stroke="#fff" stroke-width="1.2"/>' for x, y, r in ((58, 8, 10), (72, 5, 11), (86, 9, 8), (148, 14, 8), (158, 17, 6)))
    s += '<path d="M112 20L117 44M128 19L123 44" stroke="#F3C9A0" stroke-width="5" stroke-linecap="round"/>'
    s += '<path d="M112 48Q120 40 128 48L129 72Q120 76 111 72Z" fill="#7FA8D8" stroke="#fff" stroke-width="1.6"/><path d="M116 73L113 88M124 73L128 87" stroke="#F3C9A0" stroke-width="5" stroke-linecap="round"/>'
    return s + '<circle cx="120" cy="38" r="9" fill="#F3C9A0" stroke="#fff" stroke-width="1.6"/><path d="M111.500 36Q112 28 120 28.500Q128 28 128.500 36Q120 31 111.500 36Z" fill="#3A2A26"/><circle cx="117" cy="38" r="1.3" fill="#2B2B33"/><circle cx="123" cy="38" r="1.3" fill="#2B2B33"/><ellipse cx="120" cy="42.500" rx="1.800" ry="2.200" fill="#2B2B33"/>'


def mouse(c, e):
    return f'<path d="M8 26Q-4 24 2 12" stroke="{c}" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M6 28Q6 8 28 9Q44 12 48 24Q46 30 36 30H12Q6 32 6 28Z" fill="{c}" stroke="{e}" stroke-width="2"/><circle cx="31" cy="10" r="7" fill="{c}" stroke="{e}" stroke-width="2"/><circle cx="39" cy="19" r="2" fill="{e}"/><circle cx="48" cy="24" r="2" fill="#F2A0A0"/>'


def beast():
    """何の獣かまだ言わない所の、赤い目の影"""
    return f'<path d="M4 58Q0 26 14 16L12 2L28 9Q40 5 52 9L68 2L66 16Q80 26 76 58Q58 62 40 58Q22 62 4 58Z" fill="#6E2A3C" stroke="{RD}" stroke-width="2.5" stroke-linejoin="round"/><path d="M20 24L35 30Q30 37 23 34ZM60 24L45 30Q50 37 57 34Z" fill="#FFFF80"/><path d="M24 44H56L52 51L47 45L42 52L37 45L32 52L28 45Z" fill="#fff"/>'


os_.FIG = {
    **{"pr_" + k: ("0 -3 62 98", v) for k, v in pr.items()},
    "king": ("0 -3 62 98", king("#A5474A", "frown")), "king_c": ("0 -3 62 98", king(B, "smile")), "sensei": ("0 -3 62 98", sensei),
    "den_b": ("0 -3 40 70", battery(O)), "den_c": ("0 -3 40 70", battery(B)),
    "omo_0": ("0 -3 100 140", toy()), "omo_b": ("0 -3 100 140", toy(O)), "omo_c": ("0 -3 100 140", toy(B)),
    "palace": ("4 -10 232 164", palace()), "box_g": ("0 4 80 62", box("#F2B632", "#B9791A")), "box_t": ("0 4 80 62", box("#5C4636", "#2A1E18", True)),
    "ar_b": ("0 0 100 84", letter(1)), "ar_y": ("0 0 100 84", letter(2)), "ana": ("0 -6 220 156", well()),
    "mouse_w": ("-4 0 56 34", mouse("#fff", "#55504E")), "mouse_k": ("-4 0 56 34", mouse("#2B2B33", "#fff")), "kemono": ("0 -2 82 66", beast()),
    "shirt": ("0 0 104 92", f'<path d="M34 6Q52 20 70 6L98 22L88 42L78 37V86H26V37L16 42L6 22Z" fill="#fff" stroke="#AEB6C2" stroke-width="2.5" stroke-linejoin="round"/><path d="M46 42Q56 36 60 46Q66 56 54 58Q42 58 46 42Z" fill="#D9891F"/><circle cx="68" cy="50" r="3.5" fill="#D9891F"/><circle cx="42" cy="66" r="3" fill="#D9891F"/><circle cx="60" cy="68" r="4" fill="#D9891F"/>'),
    "mitsu": ("0 0 24 36", f'<path d="M12 2Q24 20 22 25A10 10 0 0 1 2 25Q0 20 12 2Z" fill="#FFB92E" {W}/>'),
}
os_.MAPS = {"map_tabi": lambda p, n: os_.region(p, n, 72, 33, 57, (), (), (
    ("IN", 80, 24), ("TU", 89, 43), ("BG", 44, 33), ("GE", 44, 42), ("GR", 24, 40), ("RO", 10, 47), ("CH", 112, 35), ("JP", 130, 33)))}

if __name__ == "__main__":
    os_.main()
