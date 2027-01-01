"""No.5 壁すりぬけの自作の絵(2027年1月1日に描き直した分)。naze_kabe_surinuke_2_figs.py に足す。
PYTHONPATH=. python scripts/kabe_b_figs.py scripts/naze_kabe_surinuke_2_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。名前は区切り表の文字と矢印で付ける"""
import importlib.util
import math
from pathlib import Path

sp = importlib.util.spec_from_file_location("kabe", Path(__file__).with_name("naze_kabe_surinuke_2_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, V, INK = n.os_, dict(n.F), "#23262E"
K = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round"'


def taiyou():
    """太陽から飛んでくる粒が、地球を通り抜けていく"""
    s = "".join(f'<path d="M{96+76*math.cos(a):.0f} {110+76*math.sin(a):.0f}L{96+96*math.cos(a):.0f} {110+96*math.sin(a):.0f}" stroke="#FFD54A" stroke-width="9" stroke-linecap="round"/>' for a in [i * math.pi / 5 for i in range(10)])
    s += f'<circle cx="96" cy="110" r="62" fill="#FFD54A" {K}/><circle cx="440" cy="110" r="84" fill="#3E8FD0" {K}/>'
    s += f'<path d="M398 52Q440 30 462 58Q470 84 434 96Q396 104 388 82Z M450 118Q498 110 506 142Q490 172 462 174Q444 150 450 118Z" fill="#6DBE6A"/>'
    for y in (62, 94, 126, 158):
        s += f'<path d="M212 {y}H628" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M212 {y}H628M612 {y-10}L630 {y}L612 {y+10}" fill="none" stroke="#FFF2A8" stroke-width="5" stroke-linecap="round" stroke-dasharray="{"none"}"/>'
    return ("-4 8 644 204", s)


V["taiyou"] = taiyou()
V["koppu"] = ("140 30 116 96", V["kigu"][1])  # コップを持つ手だけ
if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
