"""偽薬の回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_giyaku_figs.py scripts/naze_giyaku_scenes.txt <作業フォルダ>
色: 薄赤=痛み、水色=体の痛み止め・楽、オレンジ=本物の薬、白い粒=偽薬。部品と書き出しは naze_osu_figs.py を使う"""
import importlib.util, math
from pathlib import Path

spec = importlib.util.spec_from_file_location("osu_figs", Path(__file__).with_name("naze_osu_figs.py"))
os_ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(os_)
B, O, RD, Y, GN, GY, INK, W, g = os_.B, os_.O, os_.RD, os_.Y, os_.GN, os_.GY, os_.INK, os_.W, os_.g
SK, SKD, BODY = "#FFE0C2", "#E9B98F", "#6E7F99"
txt = lambda x, y, s, size=20, c=INK: f'<text x="{x}" y="{y}" font-family="Noto Sans CJK JP" font-weight="900" font-size="{size}" text-anchor="middle" fill="{c}">{s}</text>'
line = lambda d, c, w=6, dash="": f'<path d="{d}" stroke="#fff" stroke-width="{w+5}" fill="none" stroke-linecap="round" stroke-linejoin="round" {dash}/><path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" {dash}/>'


def fake():
    """偽薬: 割れ目の入った白い丸い錠剤"""
    return f'<ellipse cx="50" cy="56" rx="44" ry="34" fill="#C9D0DB" {W}/><ellipse cx="50" cy="44" rx="44" ry="34" fill="#FFFFFF" stroke="#AEB7C4" stroke-width="2.5"/><path d="M12 50L88 38" stroke="#AEB7C4" stroke-width="5" stroke-linecap="round"/><path d="M24 28Q36 18 52 17" stroke="#E3E8EF" stroke-width="5" fill="none" stroke-linecap="round"/>'


def real():
    """本物: オレンジと黄のカプセル"""
    return f'<g transform="rotate(-28 60 36)"><path d="M60 12H92A24 24 0 0 1 92 60H60Z" fill="#FFF1D6" {W}/><path d="M60 12H28A24 24 0 0 0 28 60H60Z" fill="{O}" {W}/><path d="M26 22H50" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".75"/></g>'


def sugar():
    c = lambda x, y: f'<path d="M{x} {y+12}L{x+22} {y}L{x+44} {y+12}L{x+22} {y+24}Z" fill="#fff" stroke="#B8C2D0" stroke-width="2"/><path d="M{x} {y+12}V{y+38}L{x+22} {y+50}V{y+24}Z" fill="#DDE4EE" stroke="#B8C2D0" stroke-width="2"/><path d="M{x+44} {y+12}V{y+38}L{x+22} {y+50}V{y+24}Z" fill="#C7D1DE" stroke="#B8C2D0" stroke-width="2"/>'
    return c(0, 40) + c(46, 40) + c(23, 2)


def man(c=GY, face=True):
    s = f'<circle cx="25" cy="18" r="16" fill="{SK}" {W}/><path d="M9 15Q10 0 25 0Q40 0 41 15Q25 8 9 15Z" fill="#5B4636"/><path d="M3 92V58Q3 38 25 38Q47 38 47 58V92Z" fill="{c}" {W}/>'
    if face:
        s += f'<circle cx="19" cy="20" r="2.2" fill="{INK}"/><circle cx="31" cy="20" r="2.2" fill="{INK}"/><path d="M20 27Q25 30 30 27" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    return s


def doctor():
    return man("#FFFFFF") + f'<path d="M18 40L25 56L32 40" fill="{B}" stroke="#AEB7C4" stroke-width="1.5"/><path d="M25 56V92" stroke="#AEB7C4" stroke-width="2"/><path d="M12 42Q8 66 18 66M38 42Q42 62 34 68" stroke="{INK}" stroke-width="2.6" fill="none" stroke-linecap="round"/><circle cx="34" cy="70" r="4" fill="{GY}" stroke="{INK}" stroke-width="1.5"/>'


bubble = lambda s: f'<path d="M8 0H52Q60 0 60 8V34Q60 42 52 42H22L10 54L12 42H8Q0 42 0 34V8Q0 0 8 0Z" fill="#fff" stroke="{INK}" stroke-width="2"/>{s}'
q = bubble(txt(30, 32, "？", 30))


def drop(x, y, c, k=1):
    return g(x, y, f'<path d="M0 -14Q11 2 0 8Q-11 2 0 -14Z" fill="{c}" {W}/>', k)


def drip():
    return f'<path d="M50 4V124M30 124H70M30 6H78" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M50 4V124M30 124H70M30 6H78" stroke="#8E97A6" stroke-width="5" stroke-linecap="round"/><path d="M62 12H96V56Q96 62 90 62H68Q62 62 62 56Z" fill="#EAF2FA" {W}/><path d="M64 28H94V54Q94 60 88 60H70Q64 60 64 54Z" fill="#fff" stroke="#B8C2D0" stroke-width="1.5"/>' + txt(79, 50, "偽", 20) + line("M79 64V84Q79 104 104 104", "#DDE4EE", 3)


def ampoule(c, label, size=18):
    return f'<path d="M22 2H46V18L58 34V100Q58 108 50 108H18Q10 108 10 100V34L22 18Z" fill="#EAF2FA" {W}/><path d="M12 48H56V99Q56 106 49 106H19Q12 106 12 99Z" fill="{c}"/><rect x="20" y="0" width="28" height="10" rx="3" fill="#8E97A6" {W}/>' + (f'<rect x="12" y="62" width="44" height="26" fill="#fff"/>' + txt(34, 81, label, size) if label else "")


def key(c, bow="ring", flip=False):
    """歯の形はどれも同じ(同じ鍵穴に合う)。持ち手だけが違う"""
    s = f'<path d="M44 24H112V36H106V46H96V36H88V42H78V36H44Z" fill="{c}" {W}/>'
    if bow == "flower":
        s += "".join(g(24, 30, f'<ellipse cx="0" cy="-15" rx="12" ry="14" fill="{RD}" {W}/>', 1, a) for a in (0, 90, 180, 270)) + f'<circle cx="24" cy="30" r="8" fill="{INK}"/><circle cx="24" cy="30" r="4" fill="{Y}"/>'
    else:
        s += f'<circle cx="24" cy="30" r="22" fill="{c}" {W}/>' + (txt(24, 40, "？", 28) if bow == "q" else f'<path d="M24 20C18 12 8 20 24 38C40 20 30 12 24 20Z" fill="#fff"/>' if bow == "heart" else f'<circle cx="20" cy="30" r="8" fill="{INK}"/>')
    return f'<g transform="translate(116 0) scale(-1 1)">{s}</g>' if flip else s


def hole(plug=False):
    """受け皿(鍵穴)の付いた細胞の表面"""
    s = f'<rect x="4" y="4" width="92" height="92" rx="20" fill="#F3B7C6" {W}/><circle cx="50" cy="40" r="17" fill="{INK}"/><path d="M42 48L36 78H64L58 48Z" fill="{INK}"/>'
    if plug:
        s += f'<path d="M28 18H72Q80 18 80 26V74Q80 82 72 82H28Q20 82 20 74V26Q20 18 28 18Z" fill="{RD}" {W}/><path d="M34 34L66 66M66 34L34 66" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
    return s


BRAIN = f'<path d="M20 74Q2 70 6 50Q-2 32 16 24Q22 4 44 8Q62 -4 78 12Q100 12 102 34Q116 48 104 64Q100 82 82 80Q74 90 60 82Q38 90 20 74Z" fill="#F7A8B8" {W}/><path d="M30 26Q42 22 46 34M60 14Q56 28 68 34M88 26Q78 32 84 44M22 52Q34 44 42 54M58 48Q70 46 72 60M88 62Q80 58 74 68M46 70Q50 60 60 64" stroke="#D9788E" stroke-width="4" fill="none" stroke-linecap="round"/>'
mini_hole = f'<circle cx="0" cy="-3" r="6" fill="{INK}"/><path d="M-3 0L-6 12H6L3 0Z" fill="{INK}"/>'


def medbox(opened=True):
    s = f'<path d="M10 40L18 12H92L100 40Z" fill="#E8EEF5" {W}/>' if opened else ""
    s += g(34, 22, key(B, "heart"), .42) + g(62, 14, f'<circle cx="8" cy="12" r="11" fill="{B}" {W}/>')
    return s + f'<rect x="6" y="40" width="98" height="58" rx="8" fill="#fff" stroke="#AEB7C4" stroke-width="2.5"/><circle cx="55" cy="69" r="20" fill="{B}"/><path d="M55 57V81M43 69H67" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'


BODYP = "M60 48Q92 50 96 78L102 128Q96 136 90 128L84 92V214Q84 222 74 222Q66 222 66 214V148H54V214Q54 222 46 222Q36 222 36 214V92L30 128Q24 136 18 128L24 78Q28 50 60 48Z"


def body(inner="", c=BODY):
    return f'<circle cx="60" cy="24" r="23" fill="{c}" {W}/><path d="{BODYP}" fill="{c}" {W}/>{inner}'


def route(n):
    """足の小指 → 背骨 → 脳。1:背骨まで 2:脳まで上る 3:下りの道 4:背骨で弱まる"""
    s = body(g(38, 7, BRAIN, .4), "#4C5A73") + f'<path d="M60 48V142" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".9"/>' + "".join(f'<rect x="54.5" y="{y}" width="11" height="8" rx="3" fill="#D6DEEA"/>' for y in range(50, 142, 11))
    up = lambda d, w=6: line(d, RD, w)
    head = lambda x, y, c, a: f'<path d="M{x-8} {y+a*10}L{x} {y}L{x+8} {y+a*10}" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M{x-8} {y+a*10}L{x} {y}L{x+8} {y+a*10}" stroke="{c}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    s += up("M75 214V150Q75 140 62 138")
    if n >= 2 and n < 4:
        s += up("M54 136V52") + head(54, 48, RD, 1)
    if n >= 3:
        s += line("M68 46V122", B, 6) + head(68, 128, B, -1)
    if n == 4:
        s += line("M54 118V56", RD, 2, 'stroke-dasharray="3 8"') + f'<circle cx="60" cy="136" r="15" fill="{B}" {W}/><path d="M52 136H68" stroke="#fff" stroke-width="6" stroke-linecap="round"/>'
    return s + g(75, 217, f'<path d="M0 -15L4 -5L15 -6L6 1L11 12L0 5L-11 12L-6 1L-15 -6L-4 -5Z" fill="{Y}" stroke="{RD}" stroke-width="2.5" stroke-linejoin="round"/>')


def knob(up=False):
    """痛みの音量つまみ。左の水色が小、右の赤が大"""
    s = f'<rect x="0" y="0" width="120" height="112" rx="16" fill="#3C4A61" {W}/>'
    n = 11
    for i in range(n):
        a = math.radians(140 + i * 26)
        on = i <= (9 if up else 2)
        c = (RD if i > 6 else O if i > 3 else B) if on else "#75829A"
        s += f'<circle cx="{60+44*math.cos(a):.1f}" cy="{60+44*math.sin(a):.1f}" r="5" fill="{c}"/>'
    a = math.radians(140 + (9 if up else 1.5) * 26)
    return s + f'<circle cx="60" cy="60" r="29" fill="#E8EEF5" stroke="#AEB7C4" stroke-width="3"/><path d="M{60+6*math.cos(a):.1f} {60+6*math.sin(a):.1f}L{60+24*math.cos(a):.1f} {60+24*math.sin(a):.1f}" stroke="{RD if up else B}" stroke-width="8" stroke-linecap="round"/>'


def alarm(loud=True):
    c = RD if loud else "#8E97A6"
    s = f'<circle cx="60" cy="50" r="33" fill="{c}" {W}/><circle cx="60" cy="50" r="13" fill="#fff"/><circle cx="60" cy="50" r="6" fill="{INK}"/>'
    if loud:
        return s + "".join(line(d, Y, 5) for d in ("M18 30Q8 50 18 70", "M4 20Q-10 50 4 80", "M102 30Q112 50 102 70", "M116 20Q130 50 116 80"))
    return s + line("M20 40Q16 50 20 60", B, 4) + line("M100 40Q104 50 100 60", B, 4)


def rod(c, d, grain=False):
    s = f'<g transform="rotate(38 50 50)"><path d="M43 -4Q50 -10 57 -4L54 96L50 108L46 96Z" fill="{c}" {W}/>' + (f'<path d="M48 4Q52 30 48 60M53 20Q50 50 52 82" stroke="{d}" stroke-width="1.8" fill="none"/>' if grain else f'<path d="M47 2V88" stroke="{d}" stroke-width="3" stroke-linecap="round"/>') + "</g>"
    return s


def knee(op=False):
    s = f'<path d="M0 22Q46 10 78 24Q104 36 100 62L94 112H58L60 78Q58 66 44 66H0Z" fill="{SK}" {W}/><path d="M66 34Q82 36 86 52" stroke="{SKD}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if op:
        s += '<circle cx="72" cy="54" r="15" fill="#fff" stroke="#D9788E" stroke-width="3"/><path d="M62 54H82" stroke="#D9788E" stroke-width="3"/>' + line("M80 48L118 12", "#8E97A6", 6) + line("M62 62L30 100", "#8E97A6", 6)
    else:
        s += f'<path d="M70 48L84 60" stroke="{RD}" stroke-width="4" stroke-linecap="round"/><path d="M72 58L79 49M79 63L86 54" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
    return s


def syr(c):
    return f'<path d="M28 0V-10M18 -10H38" stroke="#fff" stroke-width="8" stroke-linecap="round"/><path d="M28 0V-10M18 -10H38" stroke="#8E97A6" stroke-width="5" stroke-linecap="round"/><rect x="14" y="0" width="28" height="62" rx="4" fill="#EAF2FA" {W}/><rect x="17" y="18" width="22" height="41" fill="{c}"/><path d="M23 62H33V70H23Z" fill="#8E97A6"/><path d="M28 70V92" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M28 70V92" stroke="#8E97A6" stroke-width="3" stroke-linecap="round"/><path d="M14 30H22M14 42H22" stroke="{INK}" stroke-width="2"/>'


def box(named, isreal):
    c = "#2F6FC4" if named else "#D5DBE4"
    s = f'<path d="M0 16L14 2H124L110 16Z" fill="{"#5C94DD" if named else "#EEF1F5"}" {W}/><path d="M110 16L124 2V62L110 78Z" fill="{"#1F4F92" if named else "#B4BDCA"}" {W}/><rect x="0" y="16" width="110" height="62" fill="{c}" {W}/>'
    s += f'<circle cx="24" cy="47" r="15" fill="{Y}"/><path d="M24 36L27.500 43.500L35.500 44.500L29.500 50L31 58L24 54L17 58L18.500 50L12.500 44.500L20.500 43.500Z" fill="#fff"/>' + txt(73, 55, "有名", 24, "#fff") if named else ""
    if not named:
        s += '<rect x="18" y="40" width="74" height="14" rx="3" fill="#fff" opacity=".7"/>'
    return s + g(136, 22, real(), .62) if isreal else s + g(140, 24, fake(), .62)


def bottle(c, pill, label=""):
    s = f'<rect x="12" y="0" width="46" height="18" rx="4" fill="#fff" stroke="#AEB7C4" stroke-width="2.5"/><path d="M8 24H62Q68 24 68 32V96Q68 104 60 104H10Q2 104 2 96V32Q2 24 8 24Z" fill="{c}" {W}/>'
    if pill:
        s += f'<rect x="2" y="40" width="66" height="44" fill="#fff"/>' + (txt(35, 71, label, 24) if label else g(13, 42, pill, .42))
    return s


def ume():
    return f'<circle cx="50" cy="52" r="42" fill="#D8344A" {W}/><path d="M50 14Q42 40 52 60M50 14Q30 28 28 54M50 14Q74 28 74 58M36 74Q50 66 64 76" stroke="#A31F35" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M50 14Q56 2 70 4Q66 16 50 14Z" fill="#7B9E4B" {W}/>'


def toe():
    """タンスの角と足(小指)"""
    s = f'<rect x="0" y="0" width="92" height="118" rx="4" fill="#A86F3D" {W}/><rect x="10" y="10" width="72" height="28" fill="#C48A52"/><rect x="10" y="46" width="72" height="28" fill="#C48A52"/><rect x="10" y="82" width="72" height="24" fill="#C48A52"/><circle cx="46" cy="24" r="4" fill="{Y}"/><circle cx="46" cy="60" r="4" fill="{Y}"/><circle cx="46" cy="94" r="4" fill="{Y}"/>'
    s += f'<path d="M200 76H232V110Q232 118 222 118H128Q112 118 112 106Q112 94 130 92Q176 90 200 76Z" fill="{SK}" {W}/><path d="M124 94V104M136 92V102M148 90V99" stroke="{SKD}" stroke-width="3" stroke-linecap="round"/><path d="M198 0H234V78H198Z" fill="#4C5A73" {W}/>'
    return s + g(102, 92, f'<path d="M0 -26L7 -9L26 -12L11 2L20 20L0 9L-16 22L-10 4L-24 -8L-7 -9Z" fill="{Y}" stroke="{RD}" stroke-width="3.5" stroke-linejoin="round"/>')


def head_front():
    s = f'<path d="M30 120V96Q6 78 8 48Q12 4 60 4Q104 6 104 48L116 68Q116 74 106 74V90Q106 100 94 100H82V120Z" fill="#6E7F99" {W}/>'
    return s + g(19, 14, BRAIN, .7) + f'<path d="M70 16Q92 18 92 44Q90 54 76 50Q64 34 70 16Z" fill="{Y}" {W}/>'


def needle():
    return f'<path d="M8 74Q50 60 92 74V96H8Z" fill="{SK}" {W}/>' + "".join(f'<path d="M{x} 70V28" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M{x} 70V28" stroke="#8E97A6" stroke-width="3.5" stroke-linecap="round"/><path d="M{x} 28V6" stroke="{O}" stroke-width="8" stroke-linecap="round"/>' for x in (28, 50, 72))


def sham(pushed=False):
    """偽のはり: 押すと針が柄の中に引っこみ、皮膚に刺さらない"""
    top = 26 if pushed else 4
    tip = 82
    return f'<path d="M4 84Q50 78 96 84V104H4Z" fill="{SK}" {W}/><path d="M50 {top+40}V{tip}" stroke="#fff" stroke-width="8" stroke-linecap="round"/><path d="M50 {top+40}V{tip}" stroke="#8E97A6" stroke-width="4" stroke-linecap="round"/><rect x="38" y="{top}" width="24" height="44" rx="5" fill="#E8EDF4" {W}/>' + (f'<path d="M50 {top+8}V{top+44}" stroke="#8E97A6" stroke-width="4" stroke-dasharray="5 4"/>' if pushed else f'<path d="M44 {top+8}H56M44 {top+16}H56" stroke="#AEB7C4" stroke-width="3" stroke-linecap="round"/>')


def pill(c):
    return f'<ellipse cx="50" cy="56" rx="44" ry="34" fill="#00000055" {W}/><ellipse cx="50" cy="56" rx="44" ry="34" fill="{c}"/><ellipse cx="50" cy="56" rx="44" ry="34" fill="#000" opacity=".22"/><ellipse cx="50" cy="44" rx="44" ry="34" fill="{c}"/><path d="M24 28Q36 18 52 17" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'


def airway():
    return f'<circle cx="50" cy="50" r="47" fill="#F3A6A0" {W}/><circle cx="50" cy="50" r="36" fill="#E0796F"/><path d="M50 38Q58 40 60 49Q59 59 49 61Q40 58 41 48Q43 39 50 38Z" fill="{INK}"/>'


def hand_pill():
    return f'<path d="M4 74Q22 58 44 64L74 70Q84 72 82 80L124 62Q134 60 134 70Q128 82 88 104Q74 110 58 104L30 98L4 106Z" fill="{SK}" {W}/>' + g(38, 24, fake(), .5)


def glass():
    return f'<path d="M6 4H74L66 104H14Z" fill="#EAF2FA" opacity=".9" {W}/><path d="M10 32H70L64 100H16Z" fill="{B}"/><path d="M22 42L25 84" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/>'


one = lambda s, vb: (vb, s)
row = lambda items, d, h, y=-2: (f"-3 {y} {len(items)*d+3} {h}", "".join(g(i * d, 0, s) for i, s in enumerate(items)))
os_.FIG.clear()
os_.FIG.update({
    "fake": one(fake(), "3 6 94 88"), "real": one(real(), "0 -4 120 82"), "sugar": one(sugar(), "-2 0 94 92"), "medbox": one(medbox(), "2 8 106 94"),
    "bottle_giyaku": one(bottle("#D9A05B", fake(), "偽薬"), "0 -2 70 108"), "bottles12": ("-3 -2 460 226", "".join(g(i % 6 * 76, i // 6 * 114, bottle(*[("#D9A05B", real()), ("#D9A05B", fake()), ("#B9BEC7", "")][i % 6 // 2])) for i in range(12))),
    "men_real": row([man(O)] * 4, 54, 96), "men_fake": row([man("#EEF1F5")] * 4, 54, 96), "men4of5": row([man(B)] * 4 + [man(GY)], 54, 96),
    "man_q": ("0 -30 116 124", man(GY) + g(50, -26, q)), "doctor_q": ("0 -30 116 124", doctor() + g(50, -26, q)), "doctor": one(doctor(), "0 -2 50 96"),
    "doctor_talk": ("-2 -2 122 96", doctor() + g(68, 0, man(GY)) + ""),
    "rod_metal": one(rod("#C3CBD6", "#fff"), "8 -6 84 112"), "rod_wood": one(rod("#B9783F", "#7A4A20", True), "8 -6 84 112"),
    "knee_op": one(knee(True), "-2 4 126 112"), "knee_cut": one(knee(), "-2 4 106 112"),
    "drip_fake": one(drip(), "26 0 84 130"), "stopper": one(ampoule(RD, "止", 22), "6 -4 56 116"), "morphine": one(ampoule(O, "", 10), "6 -4 56 116"),
    "body_box": one(body(g(37, 62, medbox(), .42)), "14 -2 92 228"), "body_scan": one(body(f'<path d="M60 58V120M42 70Q60 78 78 70M43 84Q60 92 77 84M46 98Q60 105 74 98" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'), "14 -2 92 228"),
    "key_o": one(key(O), "0 5 116 50"), "key_flower": one(key(O, "flower"), "-6 -2 122 64"), "key_b": one(key(B, "heart"), "0 5 116 50"), "key_b_left": one(key(B, "heart", True), "0 5 116 50"), "key_q": one(key("#A9B4C4", "q"), "0 5 116 50"),
    "hole": one(hole(), "2 2 96 96"), "hole_plug": one(hole(True), "2 2 96 96"),
    "brain_holes": ("-2 -2 114 92", BRAIN + "".join(g(x, y, mini_hole) for x, y in ((28, 40), (52, 26), (78, 26), (92, 50), (66, 52), (40, 62), (72, 72)))),
    "toe": one(toe(), "-2 -2 240 122"), **{f"route{n}": one(route(n), "14 -2 92 236") for n in (1, 2, 3, 4)},
    "knob_down": one(knob(), "-2 -2 124 116"), "knob_up": one(knob(True), "-2 -2 124 116"),
    "syr4": ("10 -14 226 110", "".join(g(i * 58, 0, syr(O)) for i in range(4))), "syr_w": one(syr("#fff"), "10 -14 36 110"),
    "head_front": one(head_front(), "4 0 116 122"), "alarm": one(alarm(), "-14 12 148 76"), "alarm_low": one(alarm(False), "10 12 100 76"),
    "box_n_real": one(box(True, True), "-2 0 218 84"), "box_n_fake": one(box(True, False), "-2 0 218 84"), "box_p_real": one(box(False, True), "-2 0 218 84"), "box_p_fake": one(box(False, False), "-2 0 218 84"),
    "sham1": one(sham(), "2 0 96 106"), "sham2": one(sham(True), "2 0 96 106"),
    **{f"pill_{n}": one(pill(c), "3 6 94 88") for n, c in (("red", "#F0605F"), ("yellow", "#FFD84D"), ("blue", "#5AA9F0"), ("green", "#6CC98A"))},
    "needle": one(needle(), "5 0 90 98"), "airway": one(airway(), "0 0 100 100"), "ume": one(ume(), "4 0 92 98"), "hand_pill": one(hand_pill(), "0 22 138 88"), "glass": one(glass(), "2 0 76 108"),
})
if __name__ == "__main__":
    os_.main()
