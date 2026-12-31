"""図解の回で使う小さい絵。よその絵柄(fluent)を混ぜないため、同じ線の太さ・同じ色の組で自分で描いたもの。
使い方: 自作の絵のスクリプトで  ic = zukai_e.ic  とすると、ic("bread", x, y, k) が 32×32 の k 倍で出る(前の fluent の ic と同じ呼び方)。
無い名前は KeyError になる(よその絵柄にもどさない)。足すときは 100×100 の箱に描いて E に入れる"""
INK, W, YE, PK, BL, RED, BROWN, WOOD, CREAM, GRAY, SKIN, GREEN = "#2B2B33", "#fff", "#FFE45C", "#FF8082", "#7FE0FF", "#D9483B", "#A9794F", "#7A4E2B", "#F3E6CF", "#B9BEC7", "#FFDDBF", "#5BAF6A"
_w = 7.0  # 線の太さ。ic が大きさに合わせて変える


def p(d, c, w=1):
    return f'<path d="{d}" fill="{c}" stroke="{INK}" stroke-width="{{w{w}}}" stroke-linejoin="round" stroke-linecap="round"/>'


def f(d, c):
    return f'<path d="{d}" fill="{c}"/>'


def l(d, c=INK, w=1):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{{w{w}}}" stroke-linejoin="round" stroke-linecap="round"/>'


def c(x, y, r, col, line=True):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"' + (f' stroke="{INK}" stroke-width="{{w1}}"' if line else "") + "/>"


def eyes(x1, x2, y, r=4):
    return c(x1, y, r, INK, False) + c(x2, y, r, INK, False)


def baby(hair=True):
    s = c(8, 58, 9, SKIN) + c(92, 58, 9, SKIN) + c(50, 54, 42, SKIN) + c(26, 68, 7, "#FFB9AE", False) + c(74, 68, 7, "#FFB9AE", False) + eyes(35, 65, 57, 4.5) + l("M42 70Q50 78 58 70")
    return s + (l("M50 14Q40 2 52 0Q64 4 54 16", BROWN, 2) if hair else "")


def person(hair, col, more=""):
    return p("M14 100Q14 70 50 70Q86 70 86 100Z", col) + c(50, 40, 30, SKIN) + hair + eyes(40, 60, 42, 3.6) + l("M42 53Q50 60 58 53") + more


BLDG = p("M8 34L50 6L92 34Z", GRAY) + p("M12 34H88V44H12Z", "#DDE2EA") + "".join(p(f"M{x} 44H{x+11}V82H{x}Z", "#DDE2EA") for x in (18, 44, 71)) + p("M6 82H94V94H6Z", GRAY)
FLAME = p("M50 4Q58 26 74 40Q92 62 76 84Q64 98 48 96Q18 92 18 62Q20 44 32 34Q34 48 42 50Q38 26 50 4Z", "#F2923A") + f("M50 48Q66 62 62 78Q56 90 46 88Q34 84 36 70Q42 66 44 58Z", YE)
HOUSE = p("M16 46H84V94H16Z", CREAM) + p("M4 50L50 8L96 50L88 58L50 24L12 58Z", RED) + p("M42 64H60V94H42Z", WOOD) + p("M24 60H36V72H24Z", BL) + p("M68 60H78V72H68Z", BL)
CAKE = p("M10 52H90V88H10Z", BROWN) + p("M10 52Q10 40 22 40H78Q90 40 90 52V62Q82 72 74 62Q66 74 58 62Q50 72 42 62Q34 74 26 62Q18 72 10 62Z", "#FFF3DC") + "".join(p(f"M{x} 20H{x+7}V40H{x}Z", q) + p(f"M{x+3.5} 4Q{x+10} 14 {x+3.5} 18Q{x-3} 14 {x+3.5} 4Z", YE, 0) for x, q in ((24, PK), (47, BL), (70, PK))) + p("M4 88H96V96H4Z", "#DDE2EA")
E = {
    "bread": p("M12 40Q2 18 30 14H70Q98 18 88 40V88H12Z", "#D9954A") + p("M22 42Q14 26 34 24H66Q86 26 78 42V78H22Z", "#FFE9BF"),
    "cheese-wedge": p("M6 52L70 14Q92 26 94 52V84H6Z", "#F7B92E") + p("M6 52H94V84H6Z", YE) + c(28, 68, 7, "#E0982A", False) + c(56, 64, 6, "#E0982A", False) + c(76, 74, 7, "#E0982A", False),
    "cigarette": p("M4 52H70V68H4Z", W) + p("M4 52H26V68H4Z", "#E0A25C") + f("M66 54H72V66H66Z", RED) + l("M80 48q8 -10 0 -20t2 -18", GRAY),
    "hut": p("M18 50H82V92H18Z", BROWN) + p("M4 54L50 10L96 54Z", "#E0A25C") + p("M42 62H60V92H42Z", WOOD),
    "leaf-fluttering-in-wind": p("M14 80Q10 26 86 12Q92 78 34 82Z", GREEN) + l("M8 92L64 34", INK),
    "telephone-receiver": p("M14 8Q26 2 34 14L40 30Q38 38 30 42Q38 60 58 70Q64 60 72 62L88 70Q96 78 90 88Q76 100 54 88Q18 68 8 30Q6 14 14 8Z", RED),
    "money-bag": p("M38 24Q8 44 10 74Q12 96 50 96Q88 96 90 74Q92 44 62 24Z", "#E2C48A") + p("M34 6H66L62 24H38Z", "#E2C48A") + l("M36 25H64", RED, 2) + l("M38 48L50 62L62 48M50 62V82M38 66H62M38 74H62", WOOD),
    "bank": BLDG,
    "shield": p("M50 4Q70 16 92 16Q94 72 50 96Q6 72 8 16Q30 16 50 4Z", BL) + l("M30 48L46 64L72 34", W, 2),
    "sparkles": "".join(p(f"M{x} {y-r}Q{x} {y} {x+r} {y}Q{x} {y} {x} {y+r}Q{x} {y} {x-r} {y}Q{x} {y} {x} {y-r}Z", YE, 0) for x, y, r in ((40, 56, 38), (80, 22, 18), (80, 82, 14))),
    "magnifying-glass-tilted-left": l("M62 62L90 90", INK, 3) + l("M64 64L88 88", BROWN, 2) + c(40, 40, 32, "#DDF1FA") + l("M22 38Q24 24 38 22", W),
    "balance-scale": p("M46 12H54V84H46Z", "#D9A72E") + p("M26 84H74V94H26Z", "#D9A72E") + l("M14 24H86", INK, 2) + l("M16 26L4 60M16 26L28 60M84 26L72 60M84 26L96 60") + p("M0 60H32Q28 76 16 76Q4 76 0 60Z", YE) + p("M68 60H100Q96 76 84 76Q72 76 68 60Z", YE),
    "desktop-computer": p("M6 10H94V70H6Z", "#4A5578") + p("M14 18H86V62H14Z", BL) + p("M40 70H60V82H40Z", GRAY) + p("M24 82H76V92H24Z", GRAY),
    "roll-of-paper": p("M20 14H78V74H20Z", W) + p("M56 40H78V96H56Z", W) + f'<ellipse cx="20" cy="44" rx="12" ry="30" fill="#DDE2EA" stroke="{INK}" stroke-width="{{w1}}"/>' + c(20, 44, 5, WOOD),
    "office-worker": person(p("M20 38Q18 8 50 8Q82 8 80 38Q66 28 60 20Q40 30 20 38Z", "#3A2E28"), "#4A5578", p("M46 72H54L58 92L50 100L42 92Z", RED)),
    "baby": baby(),
    "bellhop-bell": p("M12 72Q14 32 50 32Q86 32 88 72Z", YE) + p("M6 72H94V84H6Z", "#D9A72E") + c(50, 26, 7, "#D9A72E"),
    "birthday-cake": CAKE,
    "elephant": p("M20 40Q18 14 48 14Q90 14 92 50V88H76V68H54V88H38V62Q28 62 24 78Q18 94 6 88Q14 80 14 62Z", GRAY) + p("M46 22Q68 22 66 44Q58 56 44 50Q38 34 46 22Z", "#9AA0AB") + eyes(30, 30, 36, 4),
    "house": HOUSE,
    "monkey-face": c(10, 46, 12, "#E2B58A") + c(90, 46, 12, "#E2B58A") + c(50, 48, 40, BROWN) + p("M50 34Q58 20 74 28Q84 40 74 54Q84 82 50 84Q16 82 26 54Q16 40 26 28Q42 20 50 34Z", "#F2D3AE", 0) + eyes(38, 62, 44, 4.5) + l("M38 66Q50 76 62 66"),
    "mouse-face": c(20, 26, 19, GRAY) + c(80, 26, 19, GRAY) + c(20, 26, 10, "#F2A6A6", False) + c(80, 26, 10, "#F2A6A6", False) + p("M50 22Q86 26 84 58Q74 90 50 92Q26 90 16 58Q14 26 50 22Z", "#DDE2EA") + eyes(36, 64, 52, 5) + c(50, 72, 6, PK, False) + l("M50 78V82M42 84Q50 88 58 84"),
    "old-man": person(p("M20 44Q12 30 24 22Q24 34 24 44ZM80 44Q88 30 76 22Q76 34 76 44Z", "#EEF0F5") + l("M34 32Q40 28 45 32M55 32Q60 28 66 32", "#EEF0F5"), "#6E8B74", p("M36 54Q50 46 64 54Q60 62 50 58Q40 62 36 54Z", "#EEF0F5", 0)),
    "pregnant-woman": p("M34 40Q22 60 28 96H66Q92 84 82 64Q74 52 58 50L54 40Z", "#C48AB0") + p("M22 34Q16 6 44 4Q70 4 66 32Q70 46 60 48L30 50Q20 46 22 34Z", "#7A4E2B") + c(46, 28, 18, SKIN) + eyes(43, 55, 28, 3) + l("M46 36Q50 39 54 36") + l("M44 56Q54 76 74 70", SKIN, 2),
    "ring": l("M50 40A27 27 0 1 0 50.1 40", INK, 3) + l("M50 40A27 27 0 1 0 50.1 40", YE, 2) + p("M34 16H66L74 26L50 46L26 26Z", BL),
    "teddy-bear": c(22, 22, 14, BROWN) + c(78, 22, 14, BROWN) + c(50, 80, 0.1, BROWN, False) + p("M22 98Q18 64 50 62Q82 64 78 98Z", BROWN) + c(50, 42, 34, BROWN) + p("M50 40Q68 42 66 56Q60 68 50 68Q40 68 34 56Q32 42 50 40Z", "#F2D3AE", 0) + eyes(36, 64, 36, 4.5) + c(50, 49, 5, INK, False) + l("M50 53V58M43 61Q50 65 57 61"),
    "wrapped-gift": p("M12 42H88V94H12Z", PK) + p("M6 26H94V44H6Z", RED) + p("M42 26H58V94H42Z", YE) + p("M50 26Q24 28 26 12Q38 0 50 26Q62 0 74 12Q76 28 50 26Z", YE),
    "crown": p("M8 84L4 26L30 48L50 12L70 48L96 26L92 84Z", YE) + c(50, 66, 6, PK) + c(26, 68, 5, BL) + c(74, 68, 5, BL),
    "fire": FLAME,
    "person-in-bed": p("M2 78H98V88H2Z", WOOD) + p("M4 58H34V78H4Z", W) + c(24, 50, 16, SKIN) + l("M16 50q3 4 6 0M27 50q3 4 6 0") + p("M36 56Q38 46 56 46H88Q98 48 96 78H36Z", "#5B8FD6") + l("M6 88V96M94 88V96", WOOD, 2),
    "bicycle": c(22, 66, 18, "none") + c(78, 66, 18, "none") + l("M22 66L40 34H66L78 66M40 34L52 66H22M52 66L66 34L62 24H72M34 32H46", RED),
    "frog": c(24, 26, 16, GREEN) + c(76, 26, 16, GREEN) + p("M50 26Q94 28 92 60Q86 90 50 90Q14 90 8 60Q6 28 50 26Z", GREEN) + c(24, 25, 8, W, False) + c(76, 25, 8, W, False) + eyes(24, 76, 25, 4.5) + l("M22 62Q50 84 78 62"),
    "snake": l("M20 88H74Q92 84 82 70Q74 62 42 62Q22 58 30 42Q36 32 58 30", INK, 4) + l("M20 88H74Q92 84 82 70Q74 62 42 62Q22 58 30 42Q36 32 58 30", GREEN, 3) + p("M48 16Q74 6 88 22Q88 38 66 40Q46 38 48 16Z", GREEN) + eyes(70, 70, 22, 4) + l("M88 28L98 32", RED),
    "bird": p("M16 44Q18 14 46 14Q68 16 68 40Q88 42 98 30Q96 86 52 86Q16 84 16 44Z", BL) + p("M18 32L0 42L18 48Z", "#F2923A") + eyes(34, 34, 34, 5) + p("M46 48Q66 44 80 54Q68 74 50 66Z", "#4FB3DE") + l("M42 86V98M58 86V98", "#F2923A"),
    "dog-face": p("M22 18Q0 20 4 58Q14 68 26 52Z", WOOD) + p("M78 18Q100 20 96 58Q86 68 74 52Z", WOOD) + p("M50 10Q86 12 82 52Q80 90 50 92Q20 90 18 52Q14 12 50 10Z", "#E2C48A") + p("M50 50Q70 52 68 70Q62 84 50 84Q38 84 32 70Q30 52 50 50Z", W, 0) + eyes(36, 64, 42, 5) + c(50, 58, 7, INK, False) + l("M50 64V70M40 72Q50 80 60 72"),
    "person": person(p("M20 38Q18 8 50 8Q82 8 80 38Q66 28 60 20Q40 30 20 38Z", "#3A2E28"), "#5B8FD6"),
}


E["scroll"] = p("M24 12H86V84H24Z", CREAM) + p("M14 12Q14 4 24 4H78Q88 4 86 14H24V26H14Z", "#E2C48A") + p("M10 84H78V94H16Q8 94 10 84Z", "#E2C48A") + l("M38 34H74M38 48H74M38 62H62")
E["classical-building"] = BLDG
E["man"] = E["person"]


def ic(name, x, y, k, turn=False, op=1):
    """32×32 の k 倍で (x, y) に置く。線の太さはどの大きさでも 2.5"""
    q = .32 * k
    s = E[name]
    for i, w in enumerate((1.6, 2.5, 5.5, 9, 13)):
        s = s.replace("{w%d}" % i, f"{w/q:.1f}")
    t = f"translate({x+32*k:.1f} {y:.1f}) scale({-q:.3f} {q:.3f})" if turn else f"translate({x:.1f} {y:.1f}) scale({q:.3f})"
    return f'<g transform="{t}" opacity="{op}">{s}</g>'
