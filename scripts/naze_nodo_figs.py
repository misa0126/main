"""のどの交差点の回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_nodo_figs.py scripts/naze_nodo_scenes.txt <作業フォルダ>
色: 水色=空気、オレンジ=食べ物、黄=交差点・答え、薄赤=危ない。人も魚も左向き(魚を立てると、そのまま人の首と同じ並びになる)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("osu_figs", Path(__file__).with_name("naze_osu_figs.py"))
os_ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(os_)
B, O, RD, Y, GN, GY, INK, W, g = os_.B, os_.O, os_.RD, os_.Y, os_.GN, os_.GY, os_.INK, os_.W, os_.g
SKIN, HOLE = "#F8DDB0", "#8A5A48"


def tube(d, c, w=13, edge="#fff"):
    return f'<path d="{d}" stroke="{edge}" stroke-width="{w+5}" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


def flow(d, c, w=8, dash=""):
    """矢じり付きの流れ"""
    return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linejoin="round" marker-end="url(#m{c[1:]})" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'


DEFS = "<defs>" + "".join(f'<marker id="m{c[1:]}" viewBox="0 0 10 10" refX="4" refY="5" markerWidth="2.6" markerHeight="2.6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="{c}"/></marker>' for c in (B, O, Y, RD, "#ffffff")) + "</defs>"

# ---- 横顔の断面(200×240) ----
FACE = "M52 14Q92 -8 140 10Q186 30 184 84Q182 122 168 144L172 240H70V196Q62 188 44 188Q30 186 32 172L34 160L26 154L34 144L24 138L34 128L30 116L8 108Q8 100 26 76Q26 34 52 14Z"
NOSE = "M24 100Q60 84 100 90Q128 96 130 126"
MOUTH = "M36 142Q70 132 104 140Q122 144 130 156"
TRA, ESO = "M130 126Q132 150 116 164Q102 174 100 190V236", "M130 156Q142 172 142 190V236"
AIR = "M24 100Q60 84 100 90Q128 96 131 124Q132 150 116 164Q102 174 100 190V218"
FOOD = "M36 142Q70 132 104 140Q142 150 142 190V218"


def head(show="both", mark=False, lid=False, extra="", hole=True, low=0):
    s = DEFS + f'<path d="{FACE}" fill="{SKIN}" {W}/><circle cx="46" cy="72" r="5" fill="{INK}"/>'
    s += f'<path d="{NOSE}" stroke="{HOLE}" stroke-width="17" fill="none" stroke-linecap="round"/><path d="{MOUTH}" stroke="{HOLE}" stroke-width="17" fill="none" stroke-linecap="round"/><path d="{TRA}" stroke="{HOLE}" stroke-width="19" fill="none"/><path d="{ESO}" stroke="{HOLE}" stroke-width="17" fill="none"/>'
    if mark:
        s += f'<circle cx="126" cy="150" r="24" fill="{Y}" opacity=".55"/><circle cx="126" cy="150" r="24" stroke="{Y}" stroke-width="5" fill="none"/>'
    if show in ("both", "air"):
        s += flow(AIR, B)
    if show in ("both", "food"):
        s += flow(FOOD, O)
    if show == "pipes":
        s += f'<path d="M100 186V240" stroke="{B}" stroke-width="15"/><path d="M142 186V240" stroke="{O}" stroke-width="15"/>'
    if lid:
        s += f'<path d="M86 176Q102 164 118 178" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M86 176Q102 164 118 178" stroke="{RD}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    return s + extra


X = lambda x, y, k=1: g(x, y, f'<path d="M-9 -9L9 9M9 -9L-9 9" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M-9 -9L9 9M9 -9L-9 9" stroke="{RD}" stroke-width="6" stroke-linecap="round"/>', k)


def throat(high):
    """のどぼとけの高さの比べ。高い=鼻の出口のすぐ下に気管の入り口、低い=間に広い部屋"""
    y, x = (138, 114) if high else (196, 104)
    s = DEFS + f'<path d="{FACE}" fill="{SKIN}" {W}/><circle cx="46" cy="72" r="{8 if high else 5}" fill="{INK}"/><path d="{NOSE}" stroke="{HOLE}" stroke-width="17" fill="none" stroke-linecap="round"/><path d="{MOUTH}" stroke="{HOLE}" stroke-width="17" fill="none" stroke-linecap="round"/><path d="M130 126V170Q144 186 144 200V240" stroke="{HOLE}" stroke-width="17" fill="none"/>'
    if not high:
        s += f'<path d="M116 146Q130 138 146 148L148 194H98Z" fill="{Y}" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>'
    s += f'<path d="M{x} {y+8}Q104 {y+30} 104 240" stroke="{B}" stroke-width="17" fill="none"/><path d="M{x-12} {y+8}L{x} {y-9}L{x+13} {y+8}Z" fill="{B}" {W}/>'
    return s


# ---- 魚(300×150。左向き、おなかが下) ----
FISH = "M10 70Q60 6 150 14Q220 20 250 58L296 24Q286 70 296 118L250 84Q214 128 140 130Q56 130 10 70Z"
GUT = "M14 72Q70 68 120 72T236 72"


def fish(gill=True, air=False, pouch=0, up=False, nose="", nohole=False, eye=True):
    s = DEFS + f'<path d="{FISH}" fill="#7FA7B8" {W}/>' + tube(GUT, O, 13)
    if eye:
        s += f'<circle cx="52" cy="46" r="7" fill="#fff"/><circle cx="50" cy="46" r="4" fill="{INK}"/>'
    if gill:
        s += "".join(f'<path d="M{x} 56Q{x+9} 72 {x} 90" stroke="{B}" stroke-width="5" fill="none" stroke-linecap="round"/>' for x in (78, 89, 100))
    if pouch == 1:
        s += f'<path d="M122 76Q122 92 136 92Q150 92 150 76Z" fill="{B}" {W}/>'
    if pouch == 2:
        s += tube("M124 76Q126 98 146 102", B, 9) + f'<ellipse cx="172" cy="104" rx="34" ry="14" fill="{B}" {W}/>' if not up else tube("M126 68Q130 50 146 44", GY, 7) + f'<ellipse cx="180" cy="42" rx="40" ry="13" fill="#DDE6EE" {W}/>'
    if air:
        s += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{B}" stroke="#fff" stroke-width="2"/>' for x, y, r in ((-14, 66, 9), (34, 71, 5), (128, 71, 6), (146, 73, 5)))
    if nose == "hole":
        s += "".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{INK}" stroke="#fff" stroke-width="2"/>' for x, y in ((24, 50), (36, 38)))
    return s


def fish_cross():
    s = fish(gill=False, pouch=2, eye=False)
    s += f'<circle cx="126" cy="72" r="20" fill="{Y}" opacity=".6"/><circle cx="126" cy="72" r="20" stroke="{Y}" stroke-width="4" fill="none"/>'
    return s + flow("M28 40Q86 40 118 64Q128 80 128 90Q134 100 156 103", B, 7) + f'<circle cx="28" cy="40" r="6" fill="{INK}" stroke="#fff" stroke-width="2"/><circle cx="66" cy="28" r="6" fill="#fff"/><circle cx="64" cy="28" r="3.5" fill="{INK}"/>'


stand = lambda s: ("-140 -24 150 330", g(0, 0, s, 1, 90))


def snout(stage):
    """魚の顔の拡大。後ろの鼻の穴が 顔の外 → 上あごのふち → 口の天井"""
    s = f'<path d="M4 92Q30 20 120 10Q176 8 196 30V160H70Q30 158 22 130L96 112Z" fill="#7FA7B8" {W}/><path d="M22 130L118 108" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M6 94L96 112L22 130Q8 112 6 94Z" fill="{HOLE}"/>'
    s += "".join(f'<path d="M{x} {94+x*.2-1:.0f}l5 9l6 -7Z" fill="#fff"/>' for x in (18, 32, 60, 74)) + f'<circle cx="128" cy="48" r="13" fill="#fff"/><circle cx="125" cy="48" r="7" fill="{INK}"/>'
    s += f'<circle cx="46" cy="56" r="8" fill="{INK}" stroke="#fff" stroke-width="2.5"/>'
    x, y = {0: (82, 42), 1: (49, 99), 2: (88, 108)}[stage]
    if stage:
        s += f'<path d="M46 62Q{48 if stage == 1 else 72} 74 {x} {y-8}" stroke="{B}" stroke-width="7" fill="none" stroke-dasharray="{"" if stage else 6}" stroke-linecap="round"/>'
    else:
        s += f'<path d="M54 53L74 45" stroke="{B}" stroke-width="7" stroke-linecap="round"/>'
    return ("0 4 200 160", s + f'<circle cx="{x}" cy="{y}" r="10" fill="{Y}" stroke="#fff" stroke-width="3"/>')


def beetle():
    s = DEFS + f'<path d="M80 108L66 132M130 112V136M186 108L200 132" stroke="#6B4A32" stroke-width="7" stroke-linecap="round"/><path d="M44 60Q26 22 8 26" stroke="#6B4A32" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M48 58Q60 24 150 22Q236 26 246 80Q240 112 150 114Q60 114 48 92Z" fill="#B98455" {W}/><ellipse cx="40" cy="78" rx="26" ry="22" fill="#8A5E3C" {W}/><circle cx="30" cy="70" r="4" fill="#fff"/>'
    s += tube("M18 86Q60 92 100 82T238 82", O, 10)
    for x in (92, 122, 152, 182, 212):
        s += f'<path d="M{x} 106V94M{x} 100L{x-9} 92M{x} 100L{x+9} 92" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M{x} 106V94M{x} 100L{x-9} 92M{x} 100L{x+9} 92" stroke="{B}" stroke-width="4" stroke-linecap="round"/><circle cx="{x}" cy="108" r="6" fill="{INK}" stroke="{B}" stroke-width="3"/>'
    return s


def worm(gill=False):
    s = DEFS + f'<path d="M14 30Q60 8 130 20Q220 32 262 26Q284 30 262 46Q220 62 130 74Q56 84 14 66Q26 48 14 30Z" fill="#F2B5A7" {W}/>' + tube("M22 48Q120 50 252 38", O, 12)
    c = B if gill else "#fff"
    s += "".join(f'<path d="M{x} 30V66" stroke="{c}" stroke-width="5" stroke-linecap="round"/>' for x in (66, 78, 90, 102)) + "".join(f'<path d="M62 {y}H106" stroke="{c}" stroke-width="3"/>' for y in (38, 48, 58))
    return s + flow("M-34 48H2", B, 7) + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{O}" stroke="#fff" stroke-width="1.5"/>' for x, y in ((-26, 32), (-12, 64), (-30, 66)))


def embryo(k):
    s = tube("M60 6V176" if k < 3 else "M74 6V176", O, 18)
    if k == 1:
        s += f'<path d="M52 66Q26 66 28 84Q32 98 52 92Z" fill="{B}" {W}/>'
    if k == 2:
        s += tube("M52 60Q34 70 34 96", B, 13) + tube("M34 96L16 122M34 96L46 124", B, 11)
    if k == 3:
        s += tube("M38 6V84", B, 14) + tube("M38 84L18 104M38 84L58 104", B, 9)
        for x, m in ((14, 1), (62, -1)):
            s += f'<path d="M{x} 92Q{x-16*m} 104 {x-18*m} 150Q{x-10*m} 162 {x+12*m} 148Q{x+14*m} 104 {x} 92Z" fill="{B}" {W}/>'
    return ("-14 -2 128 186", s)


def tef():
    return ("0 0 110 180", tube("M80 6V176", O, 18) + tube("M34 6V176", B, 16) + tube("M40 90H74", RD, 14))


def lungs_tube():
    return embryo(3)


def pipes(house=True):
    s = f'<path d="M10 74L100 8L190 74V150H10Z" fill="#F6E7CC" {W}/><path d="M4 78L100 6L196 78" stroke="#8A6A55" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M100 60V150" stroke="#C9A87A" stroke-width="4"/>'
    s += f'<rect x="28" y="116" width="52" height="24" rx="4" fill="#8FA8B8" {W}/><path d="M54 116V100H42V106" stroke="{GY}" stroke-width="6" fill="none"/><path d="M118 112H176V126Q176 142 160 142H134Q118 142 118 126Z" fill="#fff" stroke="{GY}" stroke-width="3"/>'
    s += f'<rect x="6" y="150" width="188" height="66" fill="#9A7654" {W}/>' + tube("M54 146V166L148 200V218", O, 11) + tube("M148 146V166L54 200V218", B, 11)
    return ("0 0 200 222", s)


def nerve(fishy=False):
    if fishy:
        s = f'<path d="{FISH}" fill="#7FA7B8" {W}/><ellipse cx="74" cy="40" rx="20" ry="11" fill="#F7A8B8" {W}/>' + "".join(f'<path d="M{x} 66Q{x+9} 84 {x} 102" stroke="{B}" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in (92, 104, 116)) + f'<path d="M84 48Q100 54 104 66" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M84 48Q100 54 104 66" stroke="{Y}" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="46" cy="58" r="6" fill="#fff"/><circle cx="44" cy="58" r="3.5" fill="{INK}"/>'
        return ("0 0 300 140", s)
    s = f'<path d="M56 8Q92 -8 130 10Q160 28 156 74Q154 96 142 108V140Q190 146 204 184V262H18V184Q30 146 78 140V118H54Q42 118 44 100L34 92Q36 84 44 74Q38 28 56 8Z" fill="{SKIN}" {W}/><ellipse cx="102" cy="42" rx="42" ry="26" fill="#F7A8B8" {W}/><rect x="86" y="118" width="30" height="20" rx="6" fill="{B}" {W}/><path d="M112 232Q76 206 90 190Q104 180 112 196Q120 180 134 190Q148 206 112 232Z" fill="{RD}" {W}/>'
    p = "M122 62Q142 110 140 164Q138 212 124 204Q112 192 114 142"
    return ("10 0 200 266", s + f'<path d="{p}" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round"/><path d="{p}" stroke="{Y}" stroke-width="6.5" fill="none" stroke-linecap="round"/>')


def snake():
    s = f'<path d="M150 60Q210 40 250 70T330 80" stroke="#fff" stroke-width="58" fill="none" stroke-linecap="round"/><path d="M150 60Q210 40 250 70T330 80" stroke="#6BBF6B" stroke-width="52" fill="none" stroke-linecap="round"/><path d="M190 60Q150 6 76 20Q64 26 74 34Q110 40 124 62Q108 92 74 96Q62 104 76 112Q150 122 196 80Z" fill="#6BBF6B" {W}/><circle cx="128" cy="30" r="7" fill="#fff"/><circle cx="126" cy="30" r="4" fill="{INK}"/><ellipse cx="86" cy="64" rx="46" ry="31" fill="#FFF3D6" stroke="{O}" stroke-width="5"/>'
    return ("-8 0 350 130", DEFS + s + tube("M330 100Q240 112 170 98Q120 104 34 106", B, 10) + f'<circle cx="32" cy="106" r="6" fill="{INK}"/>' + flow("M-4 106H14", B, 6))


def whale(plug=True):
    s = f'<path d="M20 40Q120 -6 240 24Q300 40 330 30Q346 18 356 6Q360 40 340 52Q290 90 236 108Q120 150 24 120Q60 100 128 80Q60 66 20 40Z" fill="#5B7E9E" {W}/><path d="M20 44Q60 70 128 80Q60 100 24 118Q4 80 20 44Z" fill="#A9DDF2"/><circle cx="118" cy="52" r="5" fill="#fff"/>' + tube("M140 82Q200 84 262 70", O, 11)
    s += "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{O}"/>' for x, y in ((36, 66), (58, 92), (40, 98), (70, 76), (26, 84)))
    if plug:
        s += f'<ellipse cx="134" cy="80" rx="15" ry="21" fill="{RD}" {W}/>'
    return ("4 0 358 140", s)


def dolphin():
    s = f'<path d="M4 88Q30 72 60 70Q84 28 150 24L176 2Q184 14 182 28Q250 40 300 78L340 62Q334 86 344 112L298 96Q220 128 140 122Q80 118 56 98Q28 98 4 88Z" fill="#7FB0D0" {W}/><circle cx="76" cy="66" r="5" fill="{INK}"/>'
    s += tube("M10 88Q70 92 108 84", O, 10) + tube("M108 84Q126 66 146 84T190 92H262", O, 7) + tube("M108 84Q126 104 146 88", O, 7)
    s += tube("M112 32Q122 60 127 84Q134 104 172 108", B, 9) + f'<ellipse cx="196" cy="108" rx="30" ry="11" fill="{B}" {W}/>'
    return ("0 0 348 130", s)


def cords(open_):
    s = f'<path d="M14 6V170M106 6V170" stroke="#fff" stroke-width="16" stroke-linecap="round"/><path d="M14 6V170M106 6V170" stroke="{HOLE}" stroke-width="10" stroke-linecap="round"/>'
    if open_:
        s += f'<path d="M20 70L38 44M100 70L82 44" stroke="{RD}" stroke-width="14" stroke-linecap="round"/>' + flow("M60 160V34", B, 16) + f'<circle cx="60" cy="-10" r="9" fill="{O}" stroke="#fff" stroke-width="3"/>'
    else:
        s += f'<path d="M20 78H57M100 78H63" stroke="{RD}" stroke-width="14" stroke-linecap="round"/><circle cx="60" cy="58" r="9" fill="{O}" stroke="#fff" stroke-width="3"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{B}"/>' for x in (34, 52, 70, 88) for y in (102, 120, 138, 156))
    return ("0 -22 120 200", DEFS + s)


def mochi():
    return f'<path d="M10 52Q6 20 52 18Q100 18 98 52Q96 72 52 72Q12 72 10 52Z" fill="#fff" stroke="#D9CDBB" stroke-width="3"/><path d="M26 38Q34 28 50 28" stroke="#EFE6D8" stroke-width="5" fill="none" stroke-linecap="round"/>'


surg = head("none", extra=f'<path d="M66 208H100" stroke="{HOLE}" stroke-width="19"/><rect x="86" y="180" width="28" height="9" rx="4" fill="{RD}" {W}/>' + flow(FOOD, O) + flow("M40 208H92Q100 208 100 216V222", B))
surg_novoice = head("none", extra=f'<path d="M66 208H100" stroke="{HOLE}" stroke-width="19"/>' + flow("M100 236V212Q100 208 92 208H48", B) + X(100, 178, 1.2))
stuffy = head("none", extra=X(26, 98, 1.2) + flow("M22 142Q70 132 104 140Q122 146 116 164Q102 174 100 190V218", B))
smell = head("none", extra=f'<circle cx="62" cy="136" r="9" fill="{O}" stroke="#fff" stroke-width="2.5"/>' + flow("M76 134Q122 144 130 124Q128 96 100 90Q70 86 44 92", Y))
palate = head("air", extra=f'<path d="M42 118Q74 108 108 116" stroke="#fff" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M42 118Q74 108 108 116" stroke="{Y}" stroke-width="8" fill="none" stroke-linecap="round"/>')
swallow = head("food", lid=True, extra=f'<path d="M104 104Q122 112 138 110" stroke="#fff" stroke-width="13" stroke-linecap="round" fill="none"/><path d="M104 104Q122 112 138 110" stroke="{RD}" stroke-width="8" stroke-linecap="round" fill="none"/>')
HB = "0 -4 192 246"
one = lambda s, vb: (vb, s)
FB = "-26 4 326 134"
os_.FIG.clear()
os_.FIG.update({
    "h_pipes": one(head("pipes"), HB), "h_air": one(head("air"), HB), "h_food": one(head("food"), HB), "h_both": one(head("both"), HB), "h_cross": one(head("both", True), HB),
    "h_swallow": one(swallow, HB), "h_lid": one(head("food", lid=True), HB), "h_palate": one(palate, HB), "h_surg": one(surg, HB), "h_novoice": one(surg_novoice, HB), "h_stuffy": one(stuffy, HB), "h_smell": one(smell, HB),
    "t_high": one(throat(True), HB), "t_low": one(throat(False), HB),
    "f_gill": one(fish(), FB), "f_air": one(fish(air=True), FB), "f_pouch": one(fish(pouch=1), FB), "f_lung": one(fish(pouch=2), FB), "f_bladder": one(fish(pouch=2, up=True), FB), "f_nose": one(fish(nose="hole"), FB), "f_cross": one(fish_cross(), FB),
    "f_stand": stand(fish(gill=False, pouch=2)), "s_out": snout(0), "s_edge": snout(1), "s_in": snout(2),
    "beetle": one(beetle(), "2 14 250 126"), "worm": one(worm(), "-42 8 326 76"), "worm_gill": one(worm(True), "-42 8 326 76"),
    "e0": embryo(0), "e1": embryo(1), "e2": embryo(2), "e3": embryo(3), "tef": tef(), "pipes": pipes(), "nerve": nerve(), "nerve_fish": nerve(True),
    "snake": snake(), "whale": whale(), "dolphin": dolphin(), "cords0": cords(False), "cords1": cords(True), "mochi": one(mochi(), "4 12 100 66"),
})
if __name__ == "__main__":
    os_.main()
