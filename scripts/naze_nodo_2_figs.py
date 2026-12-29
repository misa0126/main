"""のどの交差点の回(第2版)の自作の絵。区切り表の「自作=名前」の番号に入れる。前の版の naze_nodo_figs.py の絵に、門・ふたのない人などを足す。
PYTHONPATH=. python scripts/naze_nodo_2_figs.py scripts/naze_nodo_2_scenes.txt <作業フォルダ>
色: 水色=空気、オレンジ=食べ物、薄赤=門(声帯)と危険、黄=交差点・答え"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("nodo", Path(__file__).with_name("naze_nodo_figs.py"))
n = importlib.util.module_from_spec(spec)
spec.loader.exec_module(n)
os_, B, O, RD, Y, GY, INK, W, HOLE, SKIN = n.os_, n.B, n.O, n.RD, n.Y, n.GY, n.INK, n.W, n.HOLE, n.SKIN
tube, flow, head, one, DEFS, HB, X, fish, FB = n.tube, n.flow, n.head, n.one, n.DEFS, n.HB, n.X, n.fish, n.FB

DOOR = f'<path d="M86 196H114" stroke="#fff" stroke-width="15" stroke-linecap="round"/><path d="M86 196H114" stroke="{RD}" stroke-width="10" stroke-linecap="round"/>'
nolid = head("food", extra=DOOR)
raised = head("food", extra=f'<g transform="translate(0 -22)">{DOOR}</g>' + flow("M66 226V186", Y, 9))


def gate(open_, voice=False):
    """食べ物の道の下にぶら下がった肺と、入り口の門。水の中では閉まり、空気のときだけ開く"""
    s = DEFS + tube("M6 34H234", O, 26)
    s += f'<path d="M104 46V84Q58 92 56 128Q56 162 120 162Q184 162 184 128Q182 92 136 84V46Z" fill="{B if open_ else "#3F7F9E"}" {W}/>'
    if open_:
        s += f'<path d="M104 62L112 84M136 62L128 84" stroke="{RD}" stroke-width="10" stroke-linecap="round"/>' + flow("M30 34H104Q120 36 120 58V112", "#ffffff", 9)
    else:
        s += f'<path d="M100 64H140" stroke="#fff" stroke-width="17" stroke-linecap="round"/><path d="M100 64H140" stroke="{RD}" stroke-width="11" stroke-linecap="round"/>'
        s += "".join(f'<path d="M{x} {y}q-8 11 0 15q8 -4 0 -15Z" fill="#BFEBFF" stroke="#2B2B33" stroke-width="1.5"/>' for x, y in ((40, 25), (72, 27), (106, 26), (132, 28), (168, 26)))
    return ("0 12 240 156", s)


def voice():
    s = f'<path d="M14 40V170M106 40V170" stroke="#fff" stroke-width="16" stroke-linecap="round"/><path d="M14 40V170M106 40V170" stroke="{HOLE}" stroke-width="10" stroke-linecap="round"/>'
    s += f'<path d="M20 98Q30 90 38 98T54 96M100 98Q90 90 82 98T66 96" stroke="{RD}" stroke-width="12" fill="none" stroke-linecap="round"/>' + flow("M60 168V128", B, 14)
    s += "".join(f'<path d="M{60-r} {66-r*.2:.0f}Q60 {66-r*1.1:.0f} {60+r} {66-r*.2:.0f}" stroke="{Y}" stroke-width="6" fill="none" stroke-linecap="round"/>' for r in (16, 32, 48))
    return ("-2 0 124 182", DEFS + s)


def tadpole():
    s = DEFS + f'<path d="M124 62Q190 30 290 66Q190 104 124 92Z" fill="#8C9A5B" {W}/><ellipse cx="82" cy="78" rx="72" ry="50" fill="#6F7D45" {W}/><circle cx="40" cy="56" r="9" fill="#fff"/><circle cx="38" cy="56" r="5" fill="{INK}"/>'
    s += "".join(f'<path d="M{x} 66Q{x+9} 82 {x} 100" stroke="{B}" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in (66, 78, 90))
    s += f'<ellipse cx="126" cy="92" rx="22" ry="13" fill="#3F7F9E" {W}/><path d="M104 80V100" stroke="#fff" stroke-width="13" stroke-linecap="round"/><path d="M104 80V100" stroke="{RD}" stroke-width="8" stroke-linecap="round"/>'
    return ("-34 22 330 112", s + flow("M-26 82H22", B, 8))






F = os_.FIG
F.update({
    "h_nolid": one(nolid, HB), "h_raise": one(raised, HB), "h_door": one(head("none", extra=DOOR), HB),
    "gate0": gate(False), "gate1": gate(True), "voice": voice(), "tadpole": tadpole(),
})
if __name__ == "__main__":
    os_.main()
