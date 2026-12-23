"""タコの心臓の回の自作の絵(区切り表の英語が「fig 〜」の番号)。つるっとした簡単な絵で、色の意味は全部の絵でそろえる:
青い血=水色、赤い血=赤、酸素のない青い血=白っぽい透明、エラ用の心臓=オレンジ、全身用の心臓=赤、エラ=ピンク。
PYTHONPATH=. python scripts/naze_tako_shinzou_figs.py <区切り表> <作業フォルダ>
PYTHONPATH=. python scripts/naze_tako_shinzou_figs.py 見本 <出力.png>   … 全部の絵を1枚に並べる"""
import json
import math
import random
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

from material_collector.auto_images import numbered_keywords, safe_name
from scripts.naze_mouchou_figs import arrow, icon, svg, tube

LINE = "#4A2038"
SKIN, SKIN_IN, GILL = "#E8685C", "#FFD9CF", "#F7A6C4"
RED, ORANGE, BLUE, CLEAR, YEL = "#E8394A", "#FFA63D", "#2FB4F0", "#DCEBF2", "#FFDD3C"
WHITE = "#FFFFFF"


def heart(x, y, s, c, face=True):
    """x,y は真ん中、s は横幅"""
    b = '<path d="M0 34C-46 6 -44 -34 -20 -34C-8 -34 0 -24 0 -18C0 -24 8 -34 20 -34C44 -34 46 6 0 34Z" fill="%s" stroke="%s" stroke-width="6" stroke-linejoin="round"/>' % (c, LINE)
    b += '<ellipse cx="-19" cy="-18" rx="6" ry="9" fill="#fff" fill-opacity="0.6" transform="rotate(25 -19 -18)"/>'
    if face:
        b += f'<circle cx="-9" cy="-2" r="3.4" fill="{LINE}"/><circle cx="9" cy="-2" r="3.4" fill="{LINE}"/><path d="M-6 6Q0 12 6 6" stroke="{LINE}" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s / 76:.3f})">{b}</g>'


def cross(x, y, r, c="#FF5A5F", w=14):
    d = f"M{x-r} {y-r}L{x+r} {y+r}M{x+r} {y-r}L{x-r} {y+r}"
    return tube(d, w + 7, "#fff") + tube(d, w, c)


def gill(x, y, flip=1):
    s = ""
    for i in range(7):
        yy = y - 46 + i * 15
        w = [20, 32, 40, 43, 40, 32, 20][i]
        s += tube(f"M{x} {yy}Q{x-w*.5*flip} {yy-9} {x-w*flip} {yy+1}", 14, LINE)
    for i in range(7):
        yy = y - 46 + i * 15
        w = [20, 32, 40, 43, 40, 32, 20][i]
        s += tube(f"M{x} {yy}Q{x-w*.5*flip} {yy-9} {x-w*flip} {yy+1}", 9, GILL)
    return s + tube(f"M{x} {y-52}V{y+52}", 8, GILL)


def tako(kind="plain"):
    """正面から見たタコ。胴体の中が見える"""
    arms = ["M150 318C120 350 70 340 40 372", "M164 330C140 380 92 380 72 420", "M182 336C172 392 138 404 130 446", "M194 338C194 396 178 420 184 458"]
    mir = lambda s: f'<g transform="translate(400 0) scale(-1 1)">{s}</g>'
    a0 = "".join(tube(d, 35, LINE) for d in arms)
    a1 = "".join(tube(d, 26, SKIN) for d in arms)
    s = a0 + mir(a0) + a1 + mir(a1)
    s += f'<path d="M200 12C300 12 336 96 322 168C314 214 282 236 272 262C290 300 262 344 200 344C138 344 110 300 128 262C118 236 86 214 78 168C64 96 100 12 200 12Z" fill="{SKIN}" stroke="{LINE}" stroke-width="8"/>'
    s += f'<path d="M200 34C282 34 312 98 301 160C292 208 254 226 200 226C146 226 108 208 99 160C88 98 118 34 200 34Z" fill="{SKIN_IN}"/>'
    for x in (166, 234):
        s += f'<circle cx="{x}" cy="282" r="16" fill="#fff" stroke="{LINE}" stroke-width="4"/><circle cx="{x}" cy="283" r="7.5" fill="{LINE}"/>'
    s += f'<path d="M190 308Q200 316 210 308" stroke="{LINE}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    # 血管: 体 → エラ用の心臓 → エラ → 全身用の心臓
    v = "M139 178V112M261 178V112"
    w = "M139 70C160 52 196 60 196 120V150M261 70C240 52 204 60 204 120V150"
    s += tube(v, 9, "#A9C6D4") + tube(w, 9, BLUE)
    s += gill(139, 112, 1) + gill(261, 112, -1)
    dim = "#C9B9BC"
    gc = dim if kind == "main" else ORANGE
    mc = dim if kind in ("gill", "stop") else RED
    s += heart(139, 184, 50 if kind != "gill" else 58, gc, kind != "main") + heart(261, 184, 50 if kind != "gill" else 58, gc, kind != "main")
    s += heart(200, 174, 72, mc, kind not in ("gill", "stop"))
    if kind == "main":
        s += arrow(200, 214, 200, 262, WHITE, 8)
    if kind == "stop":
        s += cross(200, 172, 24)
        for x0, x1, y in [(30, 92, 120), (370, 308, 120)]:
            s += arrow(x0, y, x1, y, YEL, 13)
        s += arrow(200, -52, 200, 10, YEL, 13)
    return svg((4, -60 if kind == "stop" else 0, 392, 480 if kind != "stop" else 540), s, 1100)


def drop(kind):
    c, h = {"red": (RED, "#FF9AA0"), "blue": (BLUE, "#B5E8FF"), "clear": (CLEAR, WHITE)}[kind]
    op = ' fill-opacity="0.45"' if kind == "clear" else ""
    s = f'<path d="M100 12C130 66 164 96 164 142A64 64 0 0 1 36 142C36 96 70 66 100 12Z" fill="{c}"{op} stroke="{WHITE if kind == "clear" else LINE}" stroke-width="7" stroke-linejoin="round"/>'
    s += f'<path d="M62 140A40 40 0 0 0 84 176" stroke="{h}" stroke-width="11" fill="none" stroke-linecap="round"/>'
    return svg((28, 2, 144, 212), s, 640)


def o2(x, y, r=13):
    return "".join(f'<circle cx="{x+d}" cy="{y}" r="{r}" fill="#fff" stroke="#5B87A0" stroke-width="3"/>' for d in (-r * .8, r * .8))


def grain(kind):
    """血の粒。hb=ヘモグロビン(鉄)、hc=ヘモシアニン(銅)。off は酸素なし"""
    off = kind.endswith("off")
    hb = kind.startswith("hb")
    c = ("#9C2B3A" if off else "#FF3B4B") if hb else ("#E3EDF2" if off else BLUE)
    s = f'<circle cx="110" cy="110" r="84" fill="{c}" stroke="{LINE}" stroke-width="7"/><ellipse cx="80" cy="66" rx="20" ry="12" fill="#fff" fill-opacity="0.6" transform="rotate(-30 80 66)"/>'
    s += f'<circle cx="110" cy="114" r="40" fill="{"#8A93A0" if hb else "#D9803F"}" stroke="{LINE}" stroke-width="5"/>'
    s += f'<text x="110" y="129" font-size="42" font-weight="900" font-family="Noto Sans JP,Noto Sans CJK JP,sans-serif" text-anchor="middle" fill="#fff">{"鉄" if hb else "銅"}</text>'
    if not off:
        for a in (-35, 35, 145, 215):
            s += o2(110 + 92 * math.cos(math.radians(a)), 110 + 92 * math.sin(math.radians(a)))
    return svg((-4, 8, 228, 204), s, 800)


def coin():
    s = f'<circle cx="60" cy="60" r="52" fill="#C9743A" stroke="{LINE}" stroke-width="6"/><circle cx="60" cy="60" r="42" fill="none" stroke="#F0AE7C" stroke-width="4"/><text x="60" y="79" font-size="52" font-weight="900" font-family="sans-serif" text-anchor="middle" fill="#FFE0C2">10</text>'
    return svg((4, 4, 112, 112), s, 500)


def truck(boxes, red):
    c = "#E0A15C" if red else "#58B7E8"
    s = f'<rect x="8" y="118" width="196" height="16" rx="5" fill="#59646E" stroke="{LINE}" stroke-width="5"/>'
    for i in range(boxes):
        x, y = 12 + (i % 4) * 47, 74 - (i // 4) * 42
        s += f'<rect x="{x}" y="{y}" width="45" height="41" rx="4" fill="{c}" stroke="{LINE}" stroke-width="4"/><path d="M{x+22} {y+2}V{y+16}" stroke="#fff" stroke-opacity="0.7" stroke-width="6"/>'
    s += f'<path d="M210 134V60H252C262 60 268 66 272 76L286 104V134Z" fill="{RED if red else BLUE}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/><path d="M224 74H250L263 102H224Z" fill="#DDF3FF"/>'
    for x in (52, 160, 250):
        s += f'<circle cx="{x}" cy="140" r="20" fill="#2F3338" stroke="{LINE}" stroke-width="3"/><circle cx="{x}" cy="140" r="8" fill="#C9D0D6"/>'
    return s


def trucks(kind):
    if kind == "full":
        return svg((2, -16, 292, 180), truck(12, True), 1200)
    if kind == "part":
        return svg((2, -16, 292, 180), truck(3, False), 1200)
    s = "".join(f'<g transform="translate({(i%2)*306} {(i//2)*122})">{truck(3, False)}</g>' for i in range(4))
    return svg((2, 26, 600, 262), s, 1500)


def rbc(kind):
    """full=袋(赤血球)に粒がぎっしり、few=赤血球が少ない血管、free=血に溶けた大きな粒"""
    rnd = random.Random(4)
    if kind == "full":
        s = f'<ellipse cx="190" cy="110" rx="180" ry="100" fill="#FFC9CB" stroke="{LINE}" stroke-width="8"/>'
        for r in range(-4, 5):
            for q in range(-8, 9):
                x, y = 190 + q * 21 + (r % 2) * 10.5, 110 + r * 19
                if ((x - 190) / 166) ** 2 + ((y - 110) / 86) ** 2 < 1:
                    s += f'<circle cx="{x}" cy="{y}" r="9.6" fill="{RED}" stroke="#8E1F30" stroke-width="2"/>'
        return svg((4, 4, 372, 212), s, 1200)
    s = f'<rect x="-30" y="20" width="440" height="180" fill="{"#CDEBF7" if kind == "free" else "#FFE3DC"}"/>'
    if kind == "free":
        for x, y in [(50, 70), (128, 140), (196, 66), (268, 146), (338, 74)]:
            s += f'<circle cx="{x}" cy="{y}" r="35" fill="{BLUE}" stroke="{LINE}" stroke-width="5"/><ellipse cx="{x-12}" cy="{y-15}" rx="9" ry="5" fill="#fff" fill-opacity="0.65"/>'
    else:
        n = [(70, 80), (200, 140), (320, 78)] if kind == "few" else [(x + (j % 2) * 34, 58 + j * 52) for j in range(3) for x in range(30, 380, 76)]
        for x, y in n:
            s += f'<ellipse cx="{x}" cy="{y}" rx="33" ry="23" fill="{RED}" stroke="{LINE}" stroke-width="5"/><ellipse cx="{x}" cy="{y}" rx="14" ry="8" fill="#B52434"/>'
    s += f'<path d="M-30 14H410M-30 206H410" stroke="{SKIN}" stroke-width="22"/>'
    return svg((0, 2, 380, 216), s, 1200)


def size():
    s = f'<circle cx="46" cy="190" r="26" fill="{RED}" stroke="{LINE}" stroke-width="5"/><circle cx="230" cy="118" r="98" fill="{BLUE}" stroke="{LINE}" stroke-width="7"/><ellipse cx="190" cy="68" rx="24" ry="14" fill="#fff" fill-opacity="0.6" transform="rotate(-30 190 68)"/>'
    return svg((12, 12, 324, 212), s, 1100)


def gillnet(kind):
    """太い血管 → エラの細い血管 → 太い血管。weak=抜けると矢印が細くなる、boost=前後に心臓"""
    s = tube("M-10 110H110", 46, LINE) + tube("M330 110H450", 46, LINE)
    ys = [26, 54, 82, 110, 138, 166, 194]
    fine = [f"M96 110C130 110 128 {y} 162 {y}H278C312 {y} 310 110 344 110" for y in ys]
    s += "".join(tube(d, 17, LINE) for d in fine)
    s += "".join(tube(d, 10, BLUE) for d in fine)
    s += f'<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#DCEBF2"/><stop offset="1" stop-color="{BLUE}"/></linearGradient>'
    s += "".join(tube(f"M96 110C130 110 128 {y} 162 {y}", 10, "#DCEBF2") for y in ys)
    s += tube("M-10 110H112", 36, "#DCEBF2") + tube("M328 110H450", 36, BLUE)
    if kind == "boost":
        s += heart(38, 108, 104, ORANGE) + heart(400, 108, 124, RED)
        s += arrow(454, 110, 540, 110, YEL, 20)
        return svg((-20, 10, 566, 200), s, 1700)
    s += arrow(4, 110, 92, 110, RED, 17) + arrow(362, 110, 408, 110, RED, 6)
    return svg((-20, 10, 474, 200), s, 1500)


def fishloop():
    """魚: 心臓1つ → エラ → 全身"""
    s = f'<path d="M20 130C70 40 200 20 320 84L392 40C386 90 386 160 392 212L320 170C210 236 70 220 20 130Z" fill="#7FA8BC" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/>'
    s += f'<path d="M52 130C96 66 200 52 304 104V150C206 206 96 196 52 130Z" fill="#E3F0F5"/>'
    s += f'<circle cx="62" cy="106" r="11" fill="#fff" stroke="{LINE}" stroke-width="4"/><circle cx="61" cy="106" r="5" fill="{LINE}"/>'
    s += tube("M116 158C112 130 112 108 126 92C160 74 236 82 290 112C300 138 236 176 144 172", 9, RED)
    s += "".join(tube(f"M{104+i*11} 84V128", 10, LINE) + tube(f"M{104+i*11} 84V128", 6, GILL) for i in range(4))
    s += arrow(180, 80, 222, 84, RED, 8) + arrow(240, 160, 200, 170, "#9C2B3A", 8)
    s += heart(118, 166, 56, RED)
    return svg((12, 28, 388, 192), s, 1500)


def flow(kind):
    """open=心臓から体のすき間へ流し出す、closed=血管の中だけを回る"""
    s = f'<rect x="8" y="8" width="404" height="214" rx="60" fill="{"#F2C78E" if kind == "open" else SKIN_IN}" stroke="{LINE}" stroke-width="8"/>'
    organs = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" stroke="{LINE}" stroke-width="4"/>' for x, y, a, b, c in
                     [(250, 70, 34, 22, "#D98C5F"), (330, 120, 30, 34, "#C9789A"), (250, 168, 38, 20, "#8FA867")])
    if kind == "open":
        s += f'<path d="M140 116C190 30 330 20 384 90C408 150 350 214 250 206C180 204 160 160 140 116Z" fill="{BLUE}" fill-opacity="0.55"/>' + organs
        s += tube("M96 116H160", 26, LINE) + tube("M96 116H164", 18, BLUE)
        for a, b in [((172, 98), (206, 72)), ((178, 116), (220, 118)), ((172, 134), (206, 160))]:
            s += arrow(*a, *b, WHITE, 7)
    else:
        s += organs
        p = "M96 116C96 40 160 34 210 38C330 34 384 50 376 120C384 190 330 200 210 196C150 198 96 190 96 116"
        mid = "M200 38V196M290 36V198"
        s += tube(p, 24, LINE) + tube(mid, 15, LINE) + tube(p, 16, BLUE) + tube(mid, 8, BLUE)
        s += arrow(150, 42, 186, 38, WHITE, 6) + arrow(300, 197, 262, 198, WHITE, 6)
    return svg((0, 0, 420, 230), s + heart(84, 116, 92, RED), 1500)


def shell(kind):
    """ancestor=まっすぐな殻の先祖、mid=小さい殻"""
    k = 1.0 if kind == "ancestor" else 0.5
    t = [f"M250 {92+i*9}C290 {70+i*18} 306 {96+i*16} 334 {58+i*30}" for i in range(5)]
    s = "".join(tube(d, 17, LINE) for d in t) + "".join(tube(d, 10, SKIN) for d in t)
    s += f'<ellipse cx="232" cy="110" rx="38" ry="37" fill="{SKIN}" stroke="{LINE}" stroke-width="6"/><circle cx="244" cy="100" r="10" fill="#fff" stroke="{LINE}" stroke-width="3"/><circle cx="246" cy="101" r="4.5" fill="{LINE}"/>'
    x0 = 212 - 196 * k
    h = 50 * (1 if k == 1 else .72)
    s += f'<path d="M212 {110-h}L{x0} 106Q{x0-6} 110 {x0} 114L212 {110+h}Q226 110 212 {110-h}Z" fill="#E9CF9A" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
    for i in range(1, 5):
        x = x0 + (212 - x0) * i / 5
        hh = h * i / 5
        s += f'<path d="M{x} {110-hh}Q{x+7} 110 {x} {110+hh}" stroke="#A66B3A" stroke-width="6" fill="none"/>'
    return svg((4, 40, 344, 154), s, 1200)


def hheart():
    """人の心臓: 向かって左=右側(肺へ)、向かって右=左側(全身へ)"""
    s = f'<path d="M200 330C40 236 34 96 118 84C164 78 200 112 200 134C200 112 236 78 282 84C366 96 360 236 200 330Z" fill="{RED}" stroke="{LINE}" stroke-width="9" stroke-linejoin="round"/>'
    s += f'<path d="M200 330C40 236 34 96 118 84C164 78 200 112 200 134Z" fill="{ORANGE}" stroke="{LINE}" stroke-width="9" stroke-linejoin="round"/>'
    s += arrow(130, 170, 62, 34, WHITE, 15) + arrow(270, 170, 338, 34, WHITE, 15)
    return svg((44, 20, 312, 320), s, 1000)


def hearts(n, stop=False):
    s = heart(50, 60, 84, ORANGE) + heart(150, 50, 108, RED) + heart(250, 60, 84, ORANGE) if n == 3 else heart(150, 50, 108, "#AAB1B8" if stop else RED, not stop)
    if stop:
        s += cross(150, 48, 26)
    return svg((2, -4, 296, 112) if n == 3 else (90, -4, 120, 112), s, 900 if n == 3 else 500)


def gillhearts():
    return svg((0, 0, 190, 90), heart(48, 45, 80, ORANGE) + heart(142, 45, 80, ORANGE), 900)


def jam():
    """粒を増やしすぎて詰まった血"""
    s = '<rect x="-30" y="20" width="440" height="180" fill="#CDEBF7"/>'
    s += "".join(f'<circle cx="{x + (j % 2) * 33}" cy="{58 + j * 52}" r="34" fill="{BLUE}" stroke="{LINE}" stroke-width="6"/><ellipse cx="{x + (j % 2) * 33 - 11}" cy="{45 + j * 52}" rx="9" ry="5" fill="#fff" fill-opacity="0.6"/>' for j in range(3) for x in range(-10, 420, 66))
    return svg((0, 0, 380, 220), s + f'<rect x="-30" y="0" width="440" height="22" fill="{SKIN}"/><rect x="-30" y="198" width="440" height="22" fill="{SKIN}"/>', 1100)


def nautilus():
    """オウムガイ(うず巻きの殻から腕が出ている)"""
    arms = "".join(f'<path d="M232 {150 + i * 14} Q{290 + i * 4} {140 + i * 20} {318 - i * 6} {132 + i * 30}" fill="none" stroke="{LINE}" stroke-width="20" stroke-linecap="round"/><path d="M232 {150 + i * 14} Q{290 + i * 4} {140 + i * 20} {318 - i * 6} {132 + i * 30}" fill="none" stroke="{SKIN}" stroke-width="11" stroke-linecap="round"/>' for i in range(5))
    shell = f'<circle cx="135" cy="125" r="112" fill="#FFF3E0" stroke="{LINE}" stroke-width="8"/>'
    shell += "".join(f'<path d="M135 125 L{135 + 108 * math.cos(math.radians(a)):.0f} {125 + 108 * math.sin(math.radians(a)):.0f}" stroke="#D9823B" stroke-width="13" stroke-linecap="round"/>' for a in range(150, 331, 30))
    shell += f'<path d="M135 125 m-44 0 a44 44 0 1 1 44 44" fill="#FFF3E0" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/><circle cx="135" cy="125" r="10" fill="{LINE}"/>'
    return svg((0, 0, 340, 270), arms + f'<ellipse cx="226" cy="172" rx="38" ry="48" fill="{SKIN}" stroke="{LINE}" stroke-width="8"/>' + shell + f'<circle cx="236" cy="150" r="13" fill="#fff" stroke="{LINE}" stroke-width="5"/><circle cx="238" cy="151" r="5" fill="{LINE}"/>', 1000)


def build(spec):
    k, *a = spec.split()
    return {"tako": lambda: tako(*a), "drop": lambda: drop(*a), "grain": lambda: grain(*a), "coin": coin, "trucks": lambda: trucks(*a), "rbc": lambda: jam() if a == ["jam"] else rbc(*a),
            "size": size, "gillnet": lambda: gillnet(*a), "fishloop": fishloop, "flow": lambda: flow(*a), "shell": lambda: shell(*a), "hheart": hheart,
            "gillhearts": gillhearts, "nautilus": nautilus, "hearts": lambda: hearts(3), "heart": lambda: hearts(1), "heartstop": lambda: hearts(1, True)}[k]()


def render(specs):
    js = """const {chromium}=require('playwright');(async()=>{const J=JSON.parse(require('fs').readFileSync(process.argv[2]));const b=await chromium.launch();
for(const j of J){const p=await b.newPage({viewport:{width:j[1],height:j[2]}});await p.setContent('<body style="margin:0;background:transparent">'+j[0]);await p.screenshot({path:j[3],omitBackground:true});await p.close()}await b.close()})()"""
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / "j.json").write_text(json.dumps([[*build(s), str(t / f"{i}.png")] for i, s in enumerate(specs)]), encoding="utf-8")
        (t / "r.js").write_text(js, encoding="utf-8")
        subprocess.run(["node", t / "r.js", t / "j.json"], check=True)
        out = {}
        for i, s in enumerate(specs):
            im = Image.open(t / f"{i}.png").convert("RGBA")
            out[s] = im.crop(im.getbbox())
        return out


SAMPLE = ["tako", "tako gill", "tako main", "tako stop", "drop red", "drop blue", "drop clear", "grain hb", "grain hboff", "grain hc", "grain hcoff", "coin", "trucks full", "trucks part", "trucks four",
          "rbc full", "rbc few", "rbc many", "rbc free", "size", "gillnet weak", "gillnet boost", "fishloop", "flow open", "flow closed", "shell ancestor", "shell mid", "hheart", "hearts", "heart", "heartstop", "gillhearts", "rbc jam", "nautilus"]

if __name__ == "__main__":
    if sys.argv[1] == "見本":
        ims = render(SAMPLE)
        sheet = Image.new("RGB", (7 * 300, 5 * 300), (62, 70, 80))
        d = ImageDraw.Draw(sheet)
        for i, (s, im) in enumerate(ims.items()):
            im.thumbnail((285, 270))
            sheet.paste(im, (i % 7 * 300 + 8, i // 7 * 300 + 18), im)
            d.text((i % 7 * 300 + 8, i // 7 * 300 + 3), s, fill="white")
        sheet.save(sys.argv[2])
        raise SystemExit
    out = Path(sys.argv[2]) / "選んだ画像"
    out.mkdir(parents=True, exist_ok=True)
    rows = [r for r in numbered_keywords(Path(sys.argv[1]).read_text(encoding="utf-8")) if r["en"].startswith("fig ")]
    ims = render(sorted({r["en"][4:].strip() for r in rows}))
    for r in rows:
        for old in out.glob(f"{r['no']:03d}_*"):
            old.unlink()
        ims[r["en"][4:].strip()].save(out / f"{r['no']:03d}_{safe_name(r['ja'])}.png")
    print("自作の絵:", len(ims), "種類", len(rows), "枚")
