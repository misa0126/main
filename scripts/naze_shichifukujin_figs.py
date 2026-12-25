"""七福神の回の自作の絵(同じ絵柄の7人・昔の姿・宝船・小さな舟など)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_shichifukujin_figs.py scripts/naze_shichifukujin_scenes.txt <作業フォルダ>
色: オレンジ=インド、緑=中国、水色=日本、薄赤=恐ろしい・災い、黄=福"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("os_", Path(__file__).with_name("naze_osu_figs.py"))
os_ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(os_)
W, g, INK = os_.W, os_.g, os_.INK
O, GN, B, RD, Y, GOLD = "#FF9F3F", "#5DBB6A", "#5CC8F2", "#E8605C", "#FFE45C", "#FFD34D"
SK, HAIR, WD = "#F3C9A0", "#3A2A26", "#A9764A"
w = 'stroke="#fff" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"'


def god(robe, hat="", back="", hair=False, face="smile", trim="#fff", front="", skin=SK, arms=True):
    """丸い頭の神様(60×92)。back=体の後ろ、front=手前の持ち物、hat=頭の上"""
    s = back + f'<path d="M30 40Q10 42 6 88Q30 94 54 88Q50 42 30 40Z" fill="{robe}" {W}/>'
    s += f'<path d="M22 43L30 56L38 43" stroke="{trim}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>'
    if arms:
        s += f'<path d="M13 60Q19 71 27 68M47 60Q41 71 33 68" stroke="{trim}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".85"/>'
    s += f'<ellipse cx="13" cy="29" rx="3.5" ry="6" fill="{skin}"/><ellipse cx="47" cy="29" rx="3.5" ry="6" fill="{skin}"/><circle cx="30" cy="26" r="17" fill="{skin}" {W}/>'
    if hair:
        s += f'<path d="M13.500 27Q12 9 30 9Q48 9 46.500 27Q42 16 30 17Q18 16 13.500 27Z" fill="{HAIR}"/>'
    if face == "smile":
        s += f'<path d="M20 27Q23.500 23.500 27 27M33 27Q36.500 23.500 40 27" stroke="{INK}" stroke-width="2.1" fill="none" stroke-linecap="round"/><path d="M24 33Q30 39 36 33" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round"/><circle cx="18.500" cy="32" r="2.600" fill="#F08C7A" opacity=".55"/><circle cx="41.500" cy="32" r="2.600" fill="#F08C7A" opacity=".55"/>'
    else:
        eye = "#FFF3B0" if face == "dark" else INK
        s += f'<circle cx="23.500" cy="28" r="2.300" fill="{eye}"/><circle cx="36.500" cy="28" r="2.300" fill="{eye}"/><path d="M18 20L27 24M42 20L33 24" stroke="{eye}" stroke-width="2.600" stroke-linecap="round"/><path d="M24.500 37Q30 32.500 35.500 37" stroke="{eye}" stroke-width="2.200" fill="none" stroke-linecap="round"/>'
    return s + front + hat


hand = lambda x, y, c=SK: f'<circle cx="{x}" cy="{y}" r="4.2" fill="{c}" {w}/>'
sack = f'<path d="M34 46Q34 36 46 34L52 34Q70 40 68 62Q66 74 50 72Q38 70 34 46Z" fill="#F4EDDC" stroke="#C9B98F" stroke-width="2"/><path d="M42 38Q48 42 54 38" stroke="#C9B98F" stroke-width="2.4" fill="none"/>'
mallet = g(4, 50, f'<path d="M6 8V24" stroke="{WD}" stroke-width="4" stroke-linecap="round"/><rect x="-6" y="-4" width="24" height="14" rx="4" fill="{GOLD}" {w}/><path d="M-1 -4V10M13 -4V10" stroke="#C98F1E" stroke-width="2"/>')
zukin = lambda c: f'<path d="M13 21Q4 14 12 7Q18 -1 30 1Q42 -1 48 7Q56 14 47 21Q30 12 13 21Z" fill="{c}" {W}/>'
beard = lambda c, k=54: f'<path d="M15 31Q16 {k-6} 30 {k}Q44 {k-6} 45 31Q40 37 36 36Q30 33 24 36Q20 37 15 31Z" fill="{c}" {w}/><path d="M26 39Q30 42 34 39" stroke="{INK}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
staff = f'<path d="M57 26V90" stroke="{WD}" stroke-width="4" stroke-linecap="round"/><circle cx="57" cy="24" r="4.500" fill="{WD}"/>'
bale = lambda x, y, k=1: g(x, y, f'<rect x="0" y="0" width="34" height="19" rx="8" fill="#E8C77A" {w}/><path d="M9 1V18M17 0V19M25 1V18" stroke="#B98B3E" stroke-width="2.4"/><circle cx="17" cy="9.500" r="0"/>', k)

tai = g(33, 62, f'<path d="M2 11Q8 -2 24 2Q32 5 34 11Q30 20 18 21Q6 21 2 11Z" fill="{RD}" {w}/><path d="M2 11L-7 3Q-4 11 -7 19Z" fill="{RD}" {w}/><circle cx="26" cy="9" r="2" fill="#fff"/><circle cx="26.500" cy="9" r="1" fill="{INK}"/><path d="M12 3Q17 -4 23 2" fill="{RD}" {w}/>')
eb = god(B, f'<path d="M15 16Q17 -8 33 -6Q47 -4 43 8Q40 3 36 5Q43 10 45 16Q30 9 15 16Z" fill="#2E3A52" {W}/>',
         f'<path d="M7 66L-7 -4" stroke="{WD}" stroke-width="3" stroke-linecap="round"/><path d="M-7 -4Q-12 14 -10 30" stroke="#E8ECF2" stroke-width="1.4" fill="none"/>', front=tai + hand(8, 66) + hand(34, 72))
da = god(O, zukin("#C9682A"), sack, front=mallet + hand(10, 70) + hand(48, 62), arms=False)
da_t = g(0, 0, god(O, zukin("#C9682A"), sack, front=mallet + hand(10, 70) + hand(48, 62), arms=False)) + bale(-6, 82) + bale(32, 82)
skulls = "".join(f'<g transform="translate({x} {y})"><circle r="4" fill="#fff"/><rect x="-2.300" y="2" width="4.600" height="3.600" rx="1" fill="#fff"/><circle cx="-1.500" cy="0" r="1" fill="{INK}"/><circle cx="1.500" cy="0" r="1" fill="{INK}"/></g>' for x, y in ((16, 48), (23, 54), (31, 56), (39, 53), (45, 47)))
flame = f'<path d="M30 -14Q34 -4 44 -8Q42 2 54 4Q50 12 60 20Q52 28 58 40H2Q8 28 0 20Q10 12 6 4Q18 2 16 -8Q26 -4 30 -14Z" fill="{RD}" opacity=".9"/>'
trident = lambda x: f'<path d="M{x} 6V88" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round"/><path d="M{x-7} 0V9Q{x-7} 15 {x} 15Q{x+7} 15 {x+7} 9V0M{x} 14V-5" stroke="{GOLD}" stroke-width="3" fill="none" stroke-linecap="round"/>'
dk = "#46506E"
da_k = god("#7A3340", f'<path d="M20 12Q22 -2 30 -3Q38 -2 40 12Q30 7 20 12Z" fill="#241E2C" {w}/>', flame + trident(63), face="dark", skin=dk, trim="#FFB08A", front=skulls + hand(58, 60, dk) + hand(18, 68, dk), arms=False)
stool = f'<rect x="8" y="80" width="44" height="7" rx="2" fill="{WD}" {w}/><path d="M13 87V100M47 87V100" stroke="{WD}" stroke-width="5" stroke-linecap="round"/>'
gbag = g(2, 58, f'<path d="M8 8Q-3 16 1 25Q10 31 20 25Q24 16 14 8Z" fill="{GOLD}" {w}/><path d="M6 7H16" stroke="#C98F1E" stroke-width="3.500" stroke-linecap="round"/>')
da_i = god("#5A3A2A", f'<path d="M20 12Q22 0 30 -1Q38 0 40 12Q30 7 20 12Z" fill="#241A14" {w}/>', stool, face="dark", skin="#33251E", trim="#C98F4A", front=gbag + hand(24, 74, "#33251E") + hand(46, 70, "#33251E"), arms=False).replace(f'<path d="M24.500 37Q30 32.500 35.500 37"', '<path d="M24.500 34Q30 38 35.500 34"').replace('<path d="M18 20L27 24M42 20L33 24"', '<path d="M19 22H27M41 22H33"')
crown = f'<path d="M16 14L18 3L24 9L30 -3L36 9L42 3L44 14Q30 8 16 14Z" fill="{GOLD}" {w}/>'
helm = f'<path d="M12 24Q10 2 30 1Q50 2 48 24Q40 13 30 14Q20 13 12 24Z" fill="#8A93A6" {W}/><path d="M30 1V-8" stroke="{GOLD}" stroke-width="4" stroke-linecap="round"/><path d="M20 10Q30 0 40 10" stroke="{GOLD}" stroke-width="3" fill="none"/>'
pagoda = g(-2, 40, f'<rect x="4" y="14" width="13" height="12" fill="{GOLD}" {w}/><path d="M0 14L10.500 5L21 14Z" fill="#C9682A" {w}/><path d="M10.500 5V-2" stroke="{GOLD}" stroke-width="3" stroke-linecap="round"/>')
armor = '<path d="M14 58H46M12 68H48M10 78H50" stroke="#FFD9A8" stroke-width="2.600" opacity=".9"/><path d="M8 50Q16 40 24 45M52 50Q44 40 36 45" stroke="#8A93A6" stroke-width="6" fill="none" stroke-linecap="round"/>'
bi = god(O, helm, trident(60), face="stern", front=armor + pagoda + hand(9, 69) + hand(55, 60), arms=False)
bi_i = god(O, crown, "", front=g(20, 50, f'<path d="M10 9Q-5 18 0 31Q12 38 24 31Q29 18 14 9Z" fill="{GOLD}" {w}/><path d="M7 8H17" stroke="#C98F1E" stroke-width="4" stroke-linecap="round"/><circle cx="12" cy="22" r="5" fill="none" stroke="#C98F1E" stroke-width="2.200"/>') + hand(17, 70) + hand(47, 70), arms=False, hair=True)
lady = f'<path d="M12 28Q6 58 14 64Q18 50 16 34ZM48 28Q54 58 46 64Q42 50 44 34Z" fill="{HAIR}"/>'
topk = lambda c: f'<ellipse cx="30" cy="3" rx="8" ry="7" fill="{HAIR}" {w}/><path d="M18 14Q30 6 42 14" stroke="{GOLD}" stroke-width="3.600" fill="none" stroke-linecap="round"/><circle cx="30" cy="10" r="3" fill="{c}"/>'
biwa = g(16, 50, f'<path d="M0 22Q-3 8 14 8L32 -4L34 -1L19 14Q22 30 10 31Q2 31 0 22Z" fill="{WD}" {w}/><circle cx="9" cy="20" r="3" fill="#5B3B22"/><path d="M6 25L31 -2" stroke="#FFF3D6" stroke-width="1.300"/>')
be = god(O, topk(RD), lady, hair=True, trim="#FFF0C8", front=biwa + hand(24, 74) + hand(46, 52), arms=False)


def eight():
    ends = ((-24, 12), (-36, 32), (-39, 54), (-35, 76))
    tools = (f'<path d="M0 6V-20M-4 -16L0 -24L4 -16" stroke="#E6EBF2" stroke-width="3.400" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
             f'<path d="M-3 -14Q-14 0 -3 14" stroke="{GOLD}" stroke-width="3.200" fill="none" stroke-linecap="round"/><path d="M-3 -14L-3 14" stroke="#fff" stroke-width="1.200"/>',
             f'<path d="M0 8V-14" stroke="{WD}" stroke-width="3.400" stroke-linecap="round"/><path d="M0 -14Q-12 -16 -11 -3L0 -6Z" fill="#C9D2DE" {w}/>',
             f'<circle r="7" fill="none" stroke="{GOLD}" stroke-width="3.400"/>')
    s = ""
    for (x, y), t in zip(ends, tools):
        for m in (1, -1):
            hx = 30 + x * m
            s += f'<path d="M30 56Q{30+x*m*.62} {(y+62)/2+4} {hx} {y}" stroke="{SK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
            s += f'<g transform="translate({hx} {y}) scale({m} 1)">{t}</g>' + hand(hx, y)
    return god(O, topk(RD), s + lady, hair=True, face="stern", trim="#FFF0C8", arms=False)


longhead = f'<path d="M14 24Q8 -26 30 -27Q52 -26 46 24Q30 14 14 24Z" fill="{SK}" {W}/><path d="M20 21Q30 15 40 21" stroke="{SK}" stroke-width="6" fill="none"/><path d="M21 -4Q30 -8 39 -4M20 4Q30 0 40 4" stroke="#D9A77E" stroke-width="1.800" fill="none" stroke-linecap="round"/>'
fu = god(GN, longhead + beard("#fff", 52), staff, front=hand(55, 62))
ju = god("#3F9A72", f'<path d="M13 20Q10 -1 30 -2Q50 -1 47 20Q30 10 13 20Z" fill="#5A6B5E" {W}/><rect x="17" y="-5" width="26" height="10" rx="4" fill="#5A6B5E" {w}/>' + beard("#fff", 66), staff, trim="#CFF0D8", front=g(6, 62, f'<circle cx="8" cy="8" r="8" fill="#FFB3A8" {w}/><path d="M8 0Q12 -6 17 -4Q14 2 8 0Z" fill="{GN}"/>') + hand(55, 62))
ho = god("#7CC46A", "", sack, front=f'<ellipse cx="29" cy="67" rx="17" ry="15" fill="{SK}" stroke="#D9A77E" stroke-width="1.600"/><circle cx="29" cy="70" r="1.700" fill="#B98258"/>' + hand(50, 58), arms=False)
monk = god("#C98A4B", "", staff, face="smile", trim="#FFE7C2", front='<path d="M14 46Q34 58 48 84" stroke="#8A5A2E" stroke-width="5" fill="none" opacity=".8"/>' + hand(55, 62))
mizura = f'<ellipse cx="11" cy="31" rx="5" ry="8.500" fill="{HAIR}" {w}/><ellipse cx="49" cy="31" rx="5" ry="8.500" fill="{HAIR}" {w}/>'
okuni = god(B, "", sack, hair=True, front=mizura + f'<path d="M22 58Q30 66 38 58" stroke="{GN}" stroke-width="4" fill="none" stroke-linecap="round" stroke-dasharray="1 6"/>' + hand(48, 60))
kichi = god(O, topk(O) + crown, lady, hair=True, trim="#FFF0C8", front=f'<circle cx="30" cy="64" r="7" fill="{GOLD}" {w}/><path d="M30 57Q33 52 30 48Q27 52 30 57Z" fill="{RD}"/>' + hand(22, 70) + hand(38, 70), arms=False)
red = "#D9442F"
shojo = god(GN, f'<path d="M13 28Q6 2 30 1Q54 2 47 28Q42 14 30 15Q18 14 13 28Z" fill="{red}" {w}/>', f'<path d="M12 18Q-4 60 2 84Q30 74 58 84Q64 60 48 18Z" fill="{red}" {w}/>', front=g(32, 60, f'<path d="M-9 0H9Q8 9 0 9Q-8 9 -9 0Z" fill="{RD}" {w}/><ellipse cx="0" cy="0" rx="9" ry="2.500" fill="#fff"/>') + hand(24, 66) + hand(42, 66), arms=False)


def sanmen():
    face = lambda x, inner, k: g(x, 6, inner, k)
    side = lambda hat, hair, ang: f'<circle cx="30" cy="26" r="17" fill="{SK}" {W}/>' + (f'<path d="M13.500 27Q12 9 30 9Q48 9 46.500 27Q42 16 30 17Q18 16 13.500 27Z" fill="{HAIR}"/>' if hair else "") + f'<circle cx="23.500" cy="28" r="2.200" fill="{INK}"/><circle cx="36.500" cy="28" r="2.200" fill="{INK}"/><path d="M25 35Q30 {33 if ang else 39} 35 35" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round"/>' + hat
    return face(-19, side(topk(RD), True, False), .86) + face(28, side(helm, False, True), .86) + da


def ship(crew="", sail="宝", c="#fff", dark=False):
    hull, h2 = ("#6B4A8A", "#4E3568") if dark else ("#C9682A", "#9A4A1C")
    s = f'<path d="M112 -34V120" stroke="{WD}" stroke-width="6"/><path d="M46 -28Q38 40 50 96H174Q186 40 178 -28Q112 -16 46 -28Z" fill="{c}" stroke="#C9B98F" stroke-width="2.500"/>'
    s += f'<text x="112" y="34" font-size="52" font-weight="900" font-family="Noto Serif CJK JP,Noto Serif JP,Noto Sans CJK JP,IPAMincho,serif" text-anchor="middle" fill="#C0392B">{sail}</text>' if sail else ""
    s += crew + f'<path d="M4 104Q0 92 -8 84Q8 86 18 108H206Q218 90 232 82Q226 96 222 108Q214 146 188 150H40Q12 146 4 104Z" fill="{hull}" {W}/><path d="M16 122H212" stroke="{h2}" stroke-width="5"/>'
    return s + f'<path d="M-14 152Q4 140 22 152T58 152T94 152T130 152T166 152T202 152T238 152" stroke="{B}" stroke-width="7" fill="none" stroke-linecap="round"/>'


order = (fu, ju, be, da, eb, bi, ho)
crew = "".join(g(4 + i * 28.5, 50 + (i % 2) * 5, x, .66) for i, x in enumerate(order))
cloud = lambda: g(48, 40, f'<path d="M20 58Q-4 56 2 36Q6 22 22 24Q28 2 54 6Q74 -6 92 12Q118 8 122 32Q132 54 108 58Z" fill="#7D6A9C" {W}/><path d="M36 26L50 32M86 26L72 32" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="46" cy="36" r="4" fill="#fff"/><circle cx="76" cy="36" r="4" fill="#fff"/><path d="M50 49Q61 42 72 49" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>')
trio = lambda a: "".join(g(i * 62, 0, x) for i, x in enumerate(a))
mini = lambda c: f'<path d="M4 40Q4 20 20 20Q36 20 36 40Z" fill="{c}" {w}/><circle cx="20" cy="13" r="10" fill="{SK}" {w}/><path d="M15 13.500Q16.500 11.500 18 13.500M22 13.500Q23.500 11.500 25 13.500" stroke="{INK}" stroke-width="1.500" fill="none" stroke-linecap="round"/><path d="M17 17Q20 19 23 17" stroke="{INK}" stroke-width="1.400" fill="none" stroke-linecap="round"/><path d="M10.500 9Q20 -4 29.500 9Q20 5 10.500 9Z" fill="{HAIR}"/>'
kami = "".join(g((i % 6) * 40 + (20 if i // 6 % 2 else 0), i // 6 * 34, mini((B, "#fff", "#9ADCF5", "#D7EEF7")[(i * 3 + i // 6) % 4])) for i in range(24))
pod = f'<path d="M-6 44Q30 78 92 42Q84 90 38 88Q4 84 -6 44Z" fill="#8DBB5A" {W}/><path d="M6 58Q36 78 80 58" stroke="#5F8A38" stroke-width="3" fill="none"/><path d="M92 42Q102 36 100 28" stroke="#5F8A38" stroke-width="4" fill="none" stroke-linecap="round"/>'
suku = god("#B9A06A", f'<path d="M22 11Q18 0 10 -4M38 11Q42 0 50 -4" stroke="{HAIR}" stroke-width="2.400" fill="none" stroke-linecap="round"/>', f'<path d="M8 46Q-14 60 -6 80Q12 76 22 56ZM52 46Q74 60 66 80Q48 76 38 56Z" fill="#E9DCA8" opacity=".9" {w}/>', hair=True)
sea = lambda x0, x1, y: f'<path d="M{x0} {y}' + "".join(f'q9 -9 18 0t18 0' for _ in range(int((x1 - x0) / 36))) + f'" stroke="{B}" stroke-width="6" fill="none" stroke-linecap="round"/>'
ashi = f'<path d="M-4 26Q40 44 112 22Q104 56 52 58Q10 56 -4 26Z" fill="#CDB56A" {W}/>' + "".join(f'<path d="M{x} {34 + (3 if 20 < x < 80 else 0)}Q{x+4} 46 {x+2} 55" stroke="#8F7A38" stroke-width="2.400" fill="none"/>' for x in range(14, 100, 12)) + f'<path d="M34 34Q36 14 54 14Q72 14 74 33Q54 40 34 34Z" fill="#F4EDDC" {w}/>' + sea(-10, 120, 62)
net = "".join(f'<path d="M{x} 6Q{50+(x-50)*.9} 60 {50+(x-50)*.55} 104" stroke="#D8E2EA" stroke-width="2"/>' for x in range(-6, 107, 16)) + "".join(f'<path d="M{-6+k*3.300} {8+k*16}Q50 {20+k*16} {106-k*3.300} {8+k*16}" stroke="#D8E2EA" stroke-width="2" fill="none"/>' for k in range(7))
zo = god("#C9A24A", f'<path d="M15 16Q17 -8 33 -6Q47 -4 43 8Q40 3 36 5Q43 10 45 16Q30 9 15 16Z" fill="#A8842F" {w}/>', skin="#E2BE66", trim="#FFF0B8")
ami = f'<g fill="none">{net}</g>' + g(24, 14, zo, .86) + f'<g fill="none" opacity=".55">{net}</g><path d="M-10 4Q50 -8 110 4" stroke="{WD}" stroke-width="5" fill="none" stroke-linecap="round"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{O}" {w}/>' for x, y in ((-6, 3), (22, -1), (50, -2), (78, -1), (106, 3)))
koshi = f'<path d="M-30 84H130" stroke="{WD}" stroke-width="7" stroke-linecap="round"/><rect x="14" y="36" width="72" height="52" rx="3" fill="#C9682A" {W}/><rect x="24" y="42" width="52" height="42" fill="#3A2A22"/>' + g(34, 40, zo, .5) + f'<path d="M-2 38Q20 30 30 12H70Q80 30 102 38Z" fill="{GOLD}" {W}/><path d="M50 12V0" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/><circle cx="50" cy="-2" r="5" fill="{GOLD}" {w}/>'
ichi = f'<path d="M10 40V104M110 40V104" stroke="{WD}" stroke-width="6"/><rect x="2" y="72" width="116" height="30" fill="{WD}" {W}/>' + "".join(f'<path d="M{x} 14H{x+20}V38Q{x+10} 48 {x} 38Z" fill="{c}" {w}/>' for x, c in ((0, RD), (20, "#fff"), (40, RD), (60, "#fff"), (80, RD), (100, "#fff"))) + "".join(f'<circle cx="{x}" cy="66" r="8" fill="{c}" {w}/>' for x, c in ((18, O), (34, O), (26, O))) + g(50, 54, f'<path d="M2 11Q10 0 24 3Q32 6 34 11Q30 19 18 20Q6 20 2 11ZM2 11L-7 4V18Z" fill="{B}" {w}/>') + g(94, 50, f'<path d="M4 4H12V9Q20 14 16 24H0Q-4 14 4 9Z" fill="{GN}" {w}/>')
tera = f'<path d="M24 58H136V108H24Z" fill="#8A5A3A" {W}/><path d="M0 60Q30 46 44 18H116Q130 46 160 60Z" fill="#4A4F5E" {W}/><path d="M66 108V76H94V108Z" fill="#2E211B"/>' + "".join(g(x, y, f'<path d="M0 30Q-14 18 -2 4Q0 10 4 8Q2 -6 12 -14Q12 0 20 6Q26 18 16 30Z" fill="{RD}"/><path d="M4 30Q-2 22 6 14Q14 20 12 30Z" fill="{Y}"/>', k) for x, y, k in ((22, 30, 1.2), (70, 0, 1.3), (118, 30, 1.2), (30, 84, .9), (112, 84, .9)))
tsuru = f'<path d="M22 60V92M32 60V92M22 92H16M32 92H26" stroke="#D9A05B" stroke-width="3.200" stroke-linecap="round" fill="none"/><path d="M4 52Q-6 60 -8 66Q14 70 38 62Q50 54 46 42Q26 34 4 52Z" fill="#fff" stroke="#AEB6C2" stroke-width="2"/><path d="M4 52Q-6 58 -8 66Q6 68 16 62Z" fill="{INK}"/><path d="M42 46Q54 34 46 18" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M45 36Q50 28 47 22" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="46" cy="13" r="7" fill="#fff" stroke="#AEB6C2" stroke-width="1.500"/><path d="M40 9Q46 3 52 9Z" fill="{RD}"/><path d="M52 13L68 17L52 18Z" fill="#C9B26A"/><circle cx="48" cy="12.500" r="1.400" fill="{INK}"/>'
tabi = god(Y, f'<path d="M4 18Q30 -14 56 18Q30 10 4 18Z" fill="#E3C98A" {W}/>', sack, trim="#fff", front=hand(48, 60) + hand(12, 68))

P = "-12 -10 84 106"
os_.FIG = {
    "eb": ("-14 -10 86 106", eb), "da": ("-6 -4 78 98", da), "da_t": ("-10 -4 82 108", da_t), "da_k": ("-4 -16 78 110", da_k), "da_i": ("-4 -6 68 108", da_i),
    "bi": ("-6 -10 76 104", bi), "bi_i": ("0 -5 60 98", bi_i), "be": ("0 -6 60 100", be), "be8": ("-22 -14 104 110", eight()),
    "fu": ("0 -30 66 124", fu), "ju": ("0 -7 66 100", ju), "ho": ("0 4 72 90", ho), "monk": ("0 4 66 90", monk), "okuni": ("0 4 72 90", okuni),
    "kichi": ("0 -6 60 100", kichi), "shojo": ("-6 -3 72 98", shojo), "tabi": ("0 -4 72 98", tabi), "sanmen": ("-24 -6 108 100", sanmen()),
    "fune": ("-18 -38 262 198", ship(crew)), "fune_0": ("-18 -38 262 198", ship("", "")), "fune_y": ("-18 -38 262 198", ship(cloud(), "", "#D9D2E6", True)),
    "g_in": ("-8 -12 200 106", trio((da, bi, be))), "g_cn": ("-4 -32 206 126", trio((fu, ju, ho))), "kami": ("-2 -2 266 150", kami),
    "sukuna": ("-18 -10 124 112", g(20, -4, suku, .8) + pod), "ashi": ("-14 6 134 66", ashi), "ami": ("-16 -12 132 122", ami), "koshi": ("-36 -10 172 102", koshi),
    "ichi": ("-4 8 128 100", ichi), "tera": ("-6 -26 172 142", tera), "tsuru": ("-12 0 84 96", tsuru),
}
os_.MAPS = {}

if __name__ == "__main__":
    os_.main()
