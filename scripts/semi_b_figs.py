"""No.7 17年ゼミの自作の絵(2027年1月1日に描き直した分)。naze_17nenzemi_figs.py に足す。
PYTHONPATH=. python scripts/semi_b_figs.py scripts/naze_17nenzemi_scenes.txt <作業フォルダ>
決まり: シーソーくらいの作り込み。棒人間・影・仕掛けは使わない。名前は区切り表の文字と矢印で付ける"""
import importlib.util
from pathlib import Path

sp = importlib.util.spec_from_file_location("semi", Path(__file__).with_name("naze_17nenzemi_figs.py"))
n = importlib.util.module_from_spec(sp)
sp.loader.exec_module(n)
os_, INK = n.os_, "#23262E"
V = dict(getattr(n, "F", None) or getattr(n, "V", None) or os_.FIG)
K = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
LL = lambda d, c, w=6, e="": (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+6}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
                              f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>')


def put(key, x, y, h, rot=0):
    """ほかの絵を、左上 x,y・高さ h で中に置く"""
    b = [float(v) for v in V[key][0].split()]
    w = h * b[2] / b[3]
    t = f' transform="rotate({rot} {x+w/2:.0f} {y+h/2:.0f})"' if rot else ""
    return f'<g{t}><svg x="{x}" y="{y}" width="{w:.1f}" height="{h}" viewBox="{V[key][0]}">{V[key][1]}</svg></g>'


def tsuchi(w, h, y):
    return (f'<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="12" fill="#BFE6F5"/><path d="M2 {y}H{w-2}V{h-14}q0 12 -12 12H14q-12 0 -12 -12Z" fill="#7A5334"/>'
            + "".join(f'<ellipse cx="{60+i*97%(w-90)}" cy="{y+40+i*53%(h-y-60)}" rx="{9+i%3*4}" ry="{6+i%2*3}" fill="#8F6744"/>' for i in range(9))
            + f'<path d="M2 {y+10}V{y-4}Q{w*.25:.0f} {y-14} {w*.5:.0f} {y-4}T{w-2} {y-4}V{y+10}Z" fill="#6DBE6A"/>')


waku = lambda w, h: f'<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="12" fill="none" stroke="#fff" stroke-width="4"/>'
ki = (f'<path d="M282 4H358L352 120Q360 146 396 160L330 150L320 164L310 150L244 160Q280 146 288 120Z" fill="#8A5A3B" {K}/>'
      + LL("M312 150Q300 190 250 206Q210 220 190 250", "#B98A5E", 9) + LL("M328 150Q346 200 400 214Q440 226 456 262", "#B98A5E", 9) + LL("M320 156Q318 220 332 270", "#B98A5E", 9))
# 木の根の汁を吸う子どもと、地面から幹をのぼる大人
V["mori"] = ("0 0 640 300", tsuchi(640, 300, 130) + ki + put("kid", 92, 222, 58) + put("cic", 306, 28, 62)
             + f'<path d="M520 124V230" stroke="#3E2A1A" stroke-width="34" stroke-linecap="round"/>' + put("kid", 486, 92, 44, -24) + waku(640, 300))
V["mori0"] = ("0 0 640 300", tsuchi(640, 300, 130) + ki + put("kid", 92, 222, 58) + waku(640, 300))


# おにぎりの山。食べた10個ぶんの皿と、残りの山
def nigiri(x, y, r, k=1.0):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale({k})"><path d="M0 -30Q8 -30 13 -20L31 14Q36 28 22 28H-22Q-36 28 -31 14L-13 -20Q-8 -30 0 -30Z" fill="#fff" {K}/>'
            f'<path d="M-13 6H13V28H-13Z" fill="#2F3B36"/></g>')


yama = ""
for row, (y, xs) in enumerate(((246, range(70, 420, 54)), (204, range(98, 400, 54)), (162, range(126, 370, 54)), (120, range(154, 340, 54)), (80, (186, 240, 292)), (44, (214, 264)))):
    yama += "".join(nigiri(x, y + (i * 7 + row * 3) % 5, (i * 13 + row * 7) % 19 - 9) for i, x in enumerate(xs))
V["yama"] = ("10 4 480 292", f'<ellipse cx="240" cy="272" rx="222" ry="18" fill="#C98A4B" {K}/>' + yama)

# 大群と、食べきれない鳥のおなか(コップからあふれる水に見立てず、鳥のおなかが満ちる絵)
V["onaka"] = ("0 0 260 250", put("bird_full", 6, 20, 210))

# 同じ年に出るか、1年ずれるか(待ち合わせの2本の道)
V["zure"] = ("0 0 640 240", LL("M30 70H610", "#FFE45C", 6) + LL("M30 190H610", "#FF8082", 6)
             + "".join(put("cic", x, y, 62, r) for x, y, r in ((286, 6, -6), (330, 20, 8), (252, 24, 4), (364, 0, -4)))
             + put("cic", 470, 128, 62) + LL("M320 92V166", "#fff", 4, 'stroke-dasharray="10 12"') + LL("M492 92V122", "#fff", 4, 'stroke-dasharray="10 12"'))


# 12の群れと18の群れの歩幅(飛び石)。6ごとの目盛りで足がそろう
def tobi(a, b, ca, cb, m, lab):
    s = LL("M20 60H620", "#fff", 3) + LL("M20 170H620", "#fff", 3)
    k = 600 / m
    for st, y, c in ((a, 60, ca), (b, 170, cb)):
        i = 0
        while i * st <= m + .01:
            s += f'<circle cx="{20+i*st*k:.1f}" cy="{y}" r="{11 if m > 100 else 16}" fill="{c}" {K}/>'
            i += 1
    for x in lab:
        s += f'<rect x="{20+x*k-24:.1f}" y="26" width="48" height="178" rx="24" fill="none" stroke="#FF8082" stroke-width="7"/>'
    return ("-8 16 656 196", s)


V["tobi_a"] = tobi(12, 18, "#fff", "#7FD4F5", 72, (0, 36, 72))
V["tobi_b"] = tobi(13, 17, "#FFE45C", "#FFB347", 226, (0, 221))

# 合格の判子をもらって毎回出られる関所
V["goukaku"] = ("0 0 360 270", put("gate", 10, 10, 250) + f'<g transform="translate(180 176) rotate(-10)"><circle r="56" fill="#fff" stroke="#E5484D" stroke-width="9"/><text y="16" text-anchor="middle" font-family="Noto Sans JP,sans-serif" font-weight="900" font-size="44" fill="#E5484D">合格</text></g>')

# ふるい: ほかの年は網から落ち、13と17だけが残る
def fuda(x, y, s, c, r=0):
    return (f'<g transform="translate({x} {y}) rotate({r})"><rect x="-32" y="-25" width="64" height="50" rx="9" fill="{c}" {K}/>'
            f'<text y="12" text-anchor="middle" font-family="Noto Sans JP,sans-serif" font-weight="900" font-size="34" fill="{INK}">{s}</text></g>')


V["furui"] = ("0 0 620 300", LL("M90 120L130 168H490L530 120", "#C98A4B", 14) + "".join(LL(f"M{x} 168V176", "#FFF3D6", 5) for x in range(150, 480, 30))
              + fuda(250, 132, 13, "#FFE45C", -4) + fuda(370, 132, 17, "#FFE45C", 4) + "".join(fuda(x, y, s, "#B9BFCB", r) for x, y, s, r in
              ((110, 236, 12, -14), (196, 262, 14, 8), (290, 232, 15, -6), (386, 264, 16, 12), (486, 234, 18, -10))))

if __name__ == "__main__":
    os_.FIG = V
    os_.RITTAI = False
    os_.main()
