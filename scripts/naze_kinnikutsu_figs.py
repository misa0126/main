"""筋肉痛の回の自作の絵(平らなイラスト)。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_kinnikutsu_figs.py scripts/naze_kinnikutsu_scenes.txt <作業フォルダ>"""
import json, math, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
from material_collector.auto_images import numbered_keywords, safe_name

R, R2, R3 = "#E0524F", "#B93A3C", "#F59A90"
Y, SK, SK2, W, DK = "#FFD93B", "#FFD2AE", "#EDB48A", "#FFFFFF", "#2B2B33"
F = 'font-family="Noto Sans CJK JP,Noto Sans JP,Arial,sans-serif" font-weight="900" text-anchor="middle"'


def ball(x, y, r, c, c2, label, size, tc="#3A2A00"):
    lines = label.split("\n")
    t = "".join(f'<text x="{x}" y="{y + size*.36 + (i-(len(lines)-1)/2)*size*1.12}" {F} font-size="{size}" fill="{tc}">{s}</text>' for i, s in enumerate(lines))
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#fff" stroke-width="2.5"/><path d="M{x-r*.68} {y-r*.28} A{r*.74} {r*.74} 0 0 1 {x-r*.2} {y-r*.7}" stroke="{c2}" stroke-width="{r*.14}" fill="none" stroke-linecap="round"/>{t}'


def leg(n):
    """すね。n が大きいほど、痛みに敏感な赤い所が広い(注射のあと・3時間後・次の日)。"""
    d = "M34 4 Q30 40 38 70 Q42 96 40 118 Q38 134 52 136 L86 137 Q94 128 84 122 L64 114 Q62 92 68 66 Q74 36 70 4Z"
    spot = "" if not n else f'<clipPath id="g{n}"><path d="{d}"/></clipPath><g clip-path="url(#g{n})"><ellipse cx="52" cy="58" rx="{11 if n == 1 else 30}" ry="{13 if n == 1 else 48}" fill="#F0504A"/></g>'
    return ("26 0 70 142", f'<path d="{d}" fill="{SK}"/>{spot}<path d="{d}" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>')


def people(n):
    """10人のうち n 人が黄色。"""
    s = "".join(f'<g transform="translate({i*30} 0)" fill="{Y if i < n else "#8A93A0"}"><circle cx="13" cy="10" r="8.5"/><path d="M1 44 V32 Q1 21 13 21 Q25 21 25 32 V44Z"/></g>' for i in range(10))
    return ("0 0 296 46", s)


def peak():
    """登って下りる階段。左が登り、右が下り。"""
    n, w, h = 5, 20, 14
    xs = [(i * w, (n - i) * h) for i in range(n)] + [((n + i) * w, (i + 1) * h) for i in range(n)]
    return ("-2 8 206 76", "".join(f'<rect x="{x}" y="{y}" width="{w+.6}" height="{84-y}" fill="#C9CED6"/><rect x="{x}" y="{y}" width="{w+.6}" height="4.5" fill="#fff"/>' for x, y in xs))


def muscle(cracks=0):
    s = f'<rect x="2" y="30" width="26" height="14" rx="6" fill="#FFF3E0"/><rect x="132" y="30" width="26" height="14" rx="6" fill="#FFF3E0"/><path d="M16 37 Q42 2 80 2 Q118 2 144 37 Q118 72 80 72 Q42 72 16 37Z" fill="{R}" stroke="#fff" stroke-width="2.5"/>'
    for k in (-24, -12, 0, 12, 24):
        s += f'<path d="M28 {37+k*.12} Q80 {37+k*2.1} 132 {37+k*.12}" stroke="{R3 if k % 24 else R2}" stroke-width="2.6" fill="none"/>'
    if cracks:
        for x, y, a in ((58, 26, 12), (92, 46, -18), (102, 21, 25), (70, 55, 5))[-cracks:]:
            s += f'<path transform="translate({x} {y}) rotate({a})" d="M-2 -8 L3 -3 L-3 2 L2 8" stroke="#fff" stroke-width="5.4" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path transform="translate({x} {y}) rotate({a})" d="M-2 -8 L3 -3 L-3 2 L2 8" stroke="{DK}" stroke-width="2.8" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
    return ("0 0 160 74", s)


star = lambda cx, cy, r1, r2, n: "M" + "L".join(f"{cx+(r1 if i%2==0 else r2)*math.sin(math.pi*i/n):.1f} {cy-(r1 if i%2==0 else r2)*math.cos(math.pi*i/n):.1f}" for i in range(2*n)) + "Z"
pain = ("0 0 100 100", f'<path d="{star(50,50,48,30,9)}" fill="#E8303A" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/><path d="{star(50,50,33,20,9)}" fill="#FFB02E"/><path d="M55 27 L38 54 H49 L44 75 L63 46 H51Z" fill="#fff"/>')
lactate = lambda x, y, r=32: ball(x, y, r, "#8FD8A8", "#D9F7E3", "乳酸", r * .62, "#123D24")
ngf = lambda x, y, r=32: ball(x, y, r, Y, "#FFF6C2", "感度\nアップ", r * .46)


def hexsugar():
    pts = " ".join(f"{50+42*math.cos(math.pi/3*i):.1f},{50+42*math.sin(math.pi/3*i):.1f}" for i in range(6))
    return ("4 8 92 84", f'<polygon points="{pts}" fill="#fff" stroke="#CFE3F5" stroke-width="5" stroke-linejoin="round"/><text x="50" y="64" {F} font-size="38" fill="#3D6C99">糖</text>')


road_flat = ("0 0 200 34", '<rect x="0" y="4" width="200" height="26" rx="4" fill="#6B7078"/><path d="M8 17H194" stroke="#fff" stroke-width="3.4" stroke-dasharray="18 12"/>')
road_down = ("0 0 200 66", '<path d="M0 4 L200 40 V62 H0Z" fill="#6A8F4E"/><path d="M0 2 L200 38 V52 L0 16Z" fill="#6B7078"/><path d="M8 11 L194 44.5" stroke="#fff" stroke-width="3" stroke-dasharray="18 12"/>')


def arm(up):
    """ひじから曲がった腕。力こぶの筋肉が、縮む(丸い)か伸びる(細長い)かを見せる。"""
    sh, el = (26, 22), (30, 84)
    hd = (84, 52) if up else (84, 108)
    s = f'<path d="M{sh[0]} {sh[1]} L{el[0]} {el[1]} L{hd[0]} {hd[1]}" stroke="#fff" stroke-width="31" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M{sh[0]} {sh[1]} L{el[0]} {el[1]} L{hd[0]} {hd[1]}" stroke="{SK}" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    s += (f'<ellipse cx="33" cy="51" rx="14" ry="19" fill="{R}" stroke="#fff" stroke-width="2"/><path d="M28 38 Q24 51 29 65 M36 37 Q42 51 37 66" stroke="{R3}" stroke-width="2.4" fill="none"/>' if up else
          f'<ellipse cx="30" cy="53" rx="8" ry="32" fill="{R}" stroke="#fff" stroke-width="2"/><path d="M28 28 Q25 53 29 78 M33 28 Q36 53 33 78" stroke="{R3}" stroke-width="2" fill="none"/>')
    x, y = hd
    s += f'<path d="M{x-10} {y+22} Q{x-9} {y+3} {x+3} {y+3} Q{x+15} {y+3} {x+16} {y+22}" stroke="#C98A3C" stroke-width="4" fill="none"/><path d="M{x-17} {y+20} H{x+23} L{x+27} {y+58} H{x-21}Z" fill="#F2B45A" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/><circle cx="{x+3}" cy="{y}" r="11" fill="{SK2}"/>'
    a = f'M128 {y+44} V{y+4}' if up else f'M128 {y-30} V{y+10}'
    h = f'M118 {y+14} L128 {y+2} L138 {y+14}' if up else f'M118 {y} L128 {y+12} L138 {y}'
    s += f'<path d="{a} {h}" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return ("4 0 144 168", s)


def stairs(arrow=None):
    n, w, h = 5, 26, 17
    s = "".join(f'<rect x="{i*w}" y="{10+i*h+30}" width="{w+.6}" height="{(n-i)*h}" fill="#C9CED6"/><rect x="{i*w}" y="{10+i*h+30}" width="{w+2}" height="5" fill="#fff"/>' for i in range(n))
    if arrow:
        down = arrow == "down"
        p = ("M42 22 L116 70", "M100 72 L116 70 L111 54") if down else ("M116 70 L42 22", "M58 20 L42 22 L47 38")
        s += f'<path d="{p[0]} {p[1]}" stroke="{W}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return ("0 14 132 112" if arrow else "0 38 132 88", s)


def gears():
    s = ""
    for i, (t, c) in enumerate((("遅れる", "#FF9A9C"), ("動くと痛い", "#FFC98A"), ("下り", "#A9E5B5"), ("2回目", "#9FDCFF"))):
        x, y = ((45, 26), (195, 26), (45, 94), (195, 94))[i]
        s += f'<path d="M{x} {y} L120 60" stroke="#fff" stroke-width="4"/><rect x="{x-42}" y="{y-19}" width="84" height="38" rx="19" fill="{c}" stroke="#fff" stroke-width="2.5"/><text x="{x}" y="{y+5.6}" {F} font-size="15.5" fill="{DK}">{t}</text>'
    return ("0 4 240 112", s + f'<circle cx="120" cy="60" r="25" fill="{Y}" stroke="#fff" stroke-width="3"/><text x="120" y="71" {F} font-size="31" fill="{DK}">1</text>')


def sensor(ring=False):
    s = f'<rect x="50" y="62" width="60" height="34" rx="8" fill="#EEF2F6" stroke="#AEB9C6" stroke-width="2.5"/><path d="M56 62 V46 A24 24 0 0 1 104 46 V62Z" fill="{"#FF3B3F" if ring else "#C9545A"}" stroke="#fff" stroke-width="2.5"/><path d="M65 54 V45 A15 15 0 0 1 77 31" stroke="#FFD0D0" stroke-width="4.5" fill="none" stroke-linecap="round"/><circle cx="80" cy="79" r="9" fill="#33424F"/><circle cx="77" cy="76" r="3" fill="#9FDCFF"/>'
    if ring:
        s += "".join(f'<path d="M{80-d*dx} {34-dy} Q{80-d*(dx+9)} {48} {80-d*dx} {62+dy}" stroke="{Y}" stroke-width="6" fill="none" stroke-linecap="round"/>' for d in (1, -1) for dx, dy in ((36, 0), (52, 9)))
        s += f'<path d="M80 12 V2 M56 18 L49 9 M104 18 L111 9" stroke="{Y}" stroke-width="6" stroke-linecap="round"/>'
    return ("8 -2 144 102" if ring else "46 18 68 82", s)


def nerve(alert=False):
    c, c2 = ("#FF5A4F", "#FFD93B") if alert else ("#7FC4F2", "#D8F0FF")
    br = "M50 98 V56 M50 60 Q48 44 24 38 M24 38 L8 46 M24 38 L12 22 M50 56 Q50 34 50 20 M50 24 L38 6 M50 24 L63 6 M50 60 Q54 44 77 38 M77 38 L92 46 M77 38 L89 22"
    s = f'<path d="{br}" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="{br}" stroke="{c}" stroke-width="7.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    for x, y in ((8, 46), (12, 22), (38, 6), (63, 6), (92, 46), (89, 22)):
        s += f'<circle cx="{x}" cy="{y}" r="6.4" fill="{c2}" stroke="{c}" stroke-width="2.5"/>'
    if alert:
        for x, y, a in ((-6, 56, 225), (-3, 10, 315), (50, -9, 0), (106, 56, 135), (103, 10, 45)):
            s += f'<path transform="translate({x} {y}) rotate({a})" d="M0 5V-7 M-7 4L-10 -5 M7 4L10 -5" stroke="{Y}" stroke-width="3.6" stroke-linecap="round" fill="none"/>'
    return ("-20 -20 140 122" if alert else "-20 -20 140 122", s)


tea = ("0 0 124 104", '<path d="M36 6 Q30 14 36 22 M56 4 Q50 13 56 22 M76 6 Q70 14 76 22" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M92 40 Q118 38 114 58 Q110 74 84 72" stroke="#fff" stroke-width="8" fill="none"/><path d="M10 34 H98 Q98 84 72 88 H36 Q10 84 10 34Z" fill="#fff" stroke="#D5DAE3" stroke-width="2"/><ellipse cx="54" cy="35" rx="44" ry="9" fill="#fff" stroke="#D5DAE3" stroke-width="2"/><ellipse cx="54" cy="36" rx="38" ry="6.4" fill="#8A2F12"/><ellipse cx="54" cy="95" rx="52" ry="6" fill="#fff" stroke="#D5DAE3" stroke-width="2"/>')
FIG = {"tea": tea, "muscle": muscle(), "muscle_crack": muscle(4), "muscle_crack1": muscle(1), "muscle_pull": ("-34 0 228 74", muscle()[1] + '<path d="M-4 37 H-26 M-16 26 L-28 37 L-16 48 M164 37 H186 M176 26 L188 37 L176 48" stroke="#FF8082" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'), "leg0": leg(0), "leg1": leg(1), "leg2": leg(2), "people9": people(9), "peak": peak(), "pain": pain, "lactate": ("16 16 68 68", lactate(50, 50)), "ngf": ("16 16 68 68", ngf(50, 50)),
       "lactate3": ("0 0 124 112", lactate(34, 74) + lactate(90, 74) + lactate(62, 34)), "ngf3": ("0 0 124 112", ngf(34, 74) + ngf(90, 74) + ngf(62, 34)),
       "sugar": hexsugar(), "brady": ("16 16 68 68", ball(50, 50, 32, "#FF8A5C", "#FFD3BF", "合図", 20, "#4A1500")),
       "road_flat": road_flat, "road_down": road_down, "arm_up": arm(True), "arm_down": arm(False), "stairs": stairs(), "stairs_down": stairs("down"), "stairs_up": stairs("up"),
       "gears": gears(), "sensor": sensor(), "sensor_ring": sensor(True), "nerve": nerve(), "nerve_alert": nerve(True)}


def render(jobs):
    js = """const {chromium}=require('playwright');(async()=>{const J=JSON.parse(require('fs').readFileSync(process.argv[2]));
const b=await chromium.launch();const p=await b.newPage();for(const j of J){await p.setViewportSize({width:j.w,height:700});
await p.setContent('<body style="margin:0;background:transparent">'+j.svg);await p.screenshot({path:j.path,omitBackground:true})}await b.close()})()"""
    with tempfile.TemporaryDirectory() as t:
        (Path(t) / "j.json").write_text(json.dumps(jobs), encoding="utf-8")
        (Path(t) / "r.js").write_text(js, encoding="utf-8")
        subprocess.run(["node", f"{t}/r.js", f"{t}/j.json"], check=True)
    for j in jobs:
        im = Image.open(j["path"]).convert("RGBA")
        im.crop(im.getbbox()).save(j["path"])


def job(name, path):
    vb, body = FIG[name]
    _, _, w, h = map(float, vb.split())
    k = 700 / h
    return {"svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w*k:.0f}" height="700">{body}</svg>', "w": round(w * k), "path": str(path)}


def main():
    out = Path(sys.argv[2]) / "選んだ画像"
    out.mkdir(parents=True, exist_ok=True)
    jobs = []
    for r in numbered_keywords(Path(sys.argv[1]).read_text(encoding="utf-8")):
        if "自作" in r["ja"]:
            for old in out.glob(f"{r['no']:03d}_*"):
                old.unlink()
            jobs.append(job(r["en"].strip(), out / f"{r['no']:03d}_{safe_name(r['ja'])}.png"))
    render(jobs)
    print(f"自作の絵 {len(jobs)} 枚")


if __name__ == "__main__":
    main()
