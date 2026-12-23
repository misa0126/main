"""パンダの回の自作の絵(平らなイラスト)と地図。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_panda_sasa_figs.py scripts/naze_panda_sasa_scenes.txt <作業フォルダ> [Natural Earth を置くフォルダ]"""
import importlib.util, json, math, re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
from material_collector.auto_images import numbered_keywords, safe_name

G, G2, G3 = "#6CC24A", "#3F9A35", "#A6E07A"
BK, WH, SKIN, PAD = "#2B2B33", "#FFFFFF", "#F1EDE6", "#4A4753"


def leaf(x, y, a, L=30, w=7, c=G):
    return f'<path transform="translate({x} {y}) rotate({a})" d="M0 0 Q{L*.4} {-w} {L} 0 Q{L*.4} {w} 0 0Z" fill="{c}"/><path transform="translate({x} {y}) rotate({a})" d="M0 0H{L*.85}" stroke="{G2}" stroke-width="1"/>'


def stalk(x, top=4, bottom=96, w=9, seg=4):
    h = (bottom - top) / seg
    s = "".join(f'<rect x="{x-w/2}" y="{top+i*h+.6}" width="{w}" height="{h-1.2}" rx="2.4" fill="{G}"/><rect x="{x-w/2+1.3}" y="{top+i*h+2}" width="2" height="{h-4}" rx="1" fill="{G3}"/>'
                f'<rect x="{x-w/2-1}" y="{top+i*h-1}" width="{w+2}" height="2.4" rx="1.2" fill="{G2}"/>' for i in range(seg))
    return s


bamboo = ("0 0 80 100", stalk(30) + stalk(48, 14, 96, 8) + leaf(34, 26, -25) + leaf(34, 27, 12, 26) + leaf(52, 48, -18, 26) + leaf(52, 49, 20, 24) + leaf(26, 50, 200, 24) + leaf(26, 51, 160, 22))
bamboo3 = ("0 0 130 100", "".join(f'<g transform="translate({dx} {dy})">{bamboo[1]}</g>' for dx, dy in ((-8, 0), (46, 2))) + stalk(66, 2, 97, 10) + leaf(70, 20, -30, 30) + leaf(62, 34, 205, 26))
sasa = ("0 -16 100 106", f'<path d="M14 84 Q46 60 56 10" stroke="{G2}" stroke-width="4" fill="none" stroke-linecap="round"/>' + leaf(55, 14, -60, 30, 9, G3) + leaf(52, 28, -12, 44, 11) + leaf(50, 32, 205, 42, 11) + leaf(44, 48, 14, 46, 12, G3) + leaf(42, 50, 190, 38, 11) + leaf(32, 64, 30, 42, 11))

panda_sit = ("0 0 110 120", f'''
<ellipse cx="55" cy="84" rx="37" ry="33" fill="{WH}"/><path d="M19 74 Q24 54 55 55 Q86 54 91 74 Q74 66 55 67 Q36 66 19 74Z" fill="{BK}"/>
<ellipse cx="29" cy="107" rx="15" ry="11" fill="{BK}"/><ellipse cx="81" cy="107" rx="15" ry="11" fill="{BK}"/>
<ellipse cx="27" cy="108" rx="7" ry="5" fill="#77727F"/><ellipse cx="83" cy="108" rx="7" ry="5" fill="#77727F"/>
<circle cx="29" cy="13" r="11" fill="{BK}"/><circle cx="81" cy="13" r="11" fill="{BK}"/><ellipse cx="55" cy="35" rx="35" ry="30" fill="{WH}"/>
<ellipse cx="40" cy="34" rx="8" ry="10" transform="rotate(25 40 34)" fill="{BK}"/><ellipse cx="70" cy="34" rx="8" ry="10" transform="rotate(-25 70 34)" fill="{BK}"/>
<circle cx="42" cy="33" r="2.6" fill="{WH}"/><circle cx="68" cy="33" r="2.6" fill="{WH}"/><ellipse cx="55" cy="44" rx="4.5" ry="3" fill="{BK}"/>
<path d="M48 51 Q55 57 62 51" stroke="{BK}" stroke-width="2" fill="none" stroke-linecap="round"/><circle cx="33" cy="46" r="4" fill="#FFC7C7"/><circle cx="77" cy="46" r="4" fill="#FFC7C7"/>
<g transform="translate(12 60) rotate(-24)"><rect x="0" y="16" width="86" height="7" rx="3" fill="{G}"/><rect x="26" y="15" width="3" height="9" rx="1.5" fill="{G2}"/><rect x="56" y="15" width="3" height="9" rx="1.5" fill="{G2}"/>{leaf(82,18,-30,24,6,G3)}{leaf(82,20,15,22,6)}</g>
<ellipse cx="33" cy="80" rx="11" ry="9" fill="{BK}"/><ellipse cx="73" cy="70" rx="11" ry="9" fill="{BK}"/>''')


def paw(n, bear=False):
    c, pad = ("#8A5A3B", "#5B3823") if bear else (BK, "#8D8797")
    s = f'<ellipse cx="60" cy="68" rx="37" ry="36" fill="{c}" stroke="#fff" stroke-width="2.5"/>'
    toes = [(25, 38), (41, 24), (60, 19), (79, 24), (95, 38)]
    for x, y in toes:
        s += f'<path d="M{x-3} {y-9} L{x} {y-19} L{x+3} {y-9}Z" fill="#EDE7DA"/><ellipse cx="{x}" cy="{y}" rx="9.5" ry="11.5" fill="{c}" stroke="#fff" stroke-width="2"/><ellipse cx="{x}" cy="{y}" rx="5" ry="6.5" fill="{pad}"/>'
    s += f'<path d="M34 58 Q60 40 86 58 Q88 72 60 68 Q32 72 34 58Z" fill="{pad}"/>'
    if n >= 6:
        s += '<ellipse cx="33" cy="84" rx="9" ry="13" transform="rotate(28 33 84)" fill="#FFE45C" stroke="#fff" stroke-width="2.5"/>'
    if n >= 7:
        s += '<ellipse cx="88" cy="85" rx="8" ry="11" transform="rotate(-28 88 85)" fill="#6FE3FF" stroke="#fff" stroke-width="2.5"/>'
    return ("8 0 104 108", s)


gut_short = ("0 0 100 90", '<path d="M22 12 V32 Q22 50 50 50 Q78 50 78 66 V80" stroke="#fff" stroke-width="19" fill="none" stroke-linecap="round"/><path d="M22 12 V32 Q22 50 50 50 Q78 50 78 66 V80" stroke="#F58F8F" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M22 12 V32 Q22 50 50 50 Q78 50 78 66 V80" stroke="#FFC0BB" stroke-width="4" fill="none" stroke-linecap="round" stroke-dasharray="1 9"/>')
sto = lambda x, y, k=1: f'<g transform="translate({x} {y}) scale({k})"><path d="M10 0 Q8 14 14 20 Q2 48 26 50 Q52 50 50 26 Q48 8 30 12 Q20 14 19 0Z" fill="#F58F8F" stroke="#fff" stroke-width="2.5"/><path d="M20 26 Q18 40 30 42" stroke="#FFC0BB" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
stomach1 = ("0 -4 58 60", sto(2, 0))
stomach4 = ("0 -4 118 118", sto(2, 0) + sto(60, 0) + sto(2, 58) + sto(60, 58))
poop = ("0 0 100 70", f'<g transform="rotate(-10 50 35)"><ellipse cx="50" cy="36" rx="42" ry="22" fill="#8FA83C" stroke="#fff" stroke-width="2.5"/>' + "".join(f'<path d="M{x} {y} l{math.cos(a)*11:.1f} {math.sin(a)*11:.1f}" stroke="{c}" stroke-width="3" stroke-linecap="round"/>' for x, y, a, c in [(20,34,.3,"#C9D97A"),(32,24,-.4,"#5E7A22"),(34,44,.1,"#C9D97A"),(48,30,.8,"#5E7A22"),(50,48,-.5,"#C9D97A"),(62,24,.3,"#C9D97A"),(64,42,-.2,"#5E7A22"),(76,32,.9,"#C9D97A"),(44,20,.1,"#C9D97A")]) + "</g>")


def shop(sign, col, legs=False, icon="meat"):
    s = "" if not legs else '<g stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"><path d="M42 98 L32 112 L20 110"/><path d="M80 98 L92 108 L88 122"/></g><g stroke="#fff" stroke-width="3" stroke-linecap="round"><path d="M-6 50H-22M-6 66H-28M-6 82H-20"/></g>'
    s += f'<rect x="8" y="30" width="104" height="70" rx="4" fill="#F6E7CC"/><rect x="4" y="6" width="112" height="26" rx="5" fill="{col}"/><text x="60" y="26" font-family="Noto Sans CJK JP,Noto Sans JP" font-weight="900" font-size="{20 if len(sign)<4 else 19}" text-anchor="middle" fill="#fff">{sign}</text>'
    for i in range(7):
        s += f'<path d="M{4+i*16} 32 h16 v8 a8 8 0 0 1 -16 0Z" fill="{col if i%2 else "#fff"}"/>'
    s += f'<rect x="66" y="56" width="34" height="44" fill="#7A5230"/><rect x="70" y="60" width="26" height="22" fill="#FFE9A8"/><circle cx="71" cy="88" r="2" fill="#FFE45C"/><rect x="18" y="56" width="38" height="26" rx="2" fill="#FFE9A8" stroke="#7A5230" stroke-width="3"/>'
    s += (f'<ellipse cx="37" cy="69" rx="12" ry="7" fill="#D9534F"/><path d="M28 68 q5 -5 9 0 t9 0" stroke="#FFD9D0" stroke-width="2.5" fill="none"/>' if icon == "meat" else f'<g transform="translate(24 57) scale(.27)">{sasa[1]}</g>')
    return ("-30 0 150 126" if legs else "2 4 116 98", s)


def receptor(broken=False):
    ball = '<circle cx="50" cy="{}" r="13" fill="#FFB02E" stroke="#fff" stroke-width="2.5"/><text x="50" y="{}" font-family="Noto Sans CJK JP,Noto Sans JP" font-weight="900" font-size="9" text-anchor="middle" fill="#5A2E00">うま味</text>'
    cup = '<path d="M22 34 Q24 62 44 64 V92 H56 V64 Q76 62 78 34 H66 Q64 52 50 52 Q36 52 34 34Z" fill="{}" stroke="#fff" stroke-width="2.5" stroke-linejoin="round"/>'
    if not broken:
        return ("0 0 100 104", ball.format(36, 39.3) + cup.format("#EE6C8A") + '<rect x="4" y="88" width="92" height="12" rx="6" fill="#F7A8B8"/>')
    crack = '<path d="M50 50 L43 60 L55 68 L45 78 L54 92" stroke="#2B2B33" stroke-width="4" fill="none" stroke-linejoin="round"/>'
    return ("0 0 130 104", cup.format("#9A8F98") + crack + '<g transform="translate(54 14) rotate(14 50 30)">' + ball.format(36, 39.3) + '</g><rect x="4" y="88" width="92" height="12" rx="6" fill="#F7A8B8"/>')


def recipe(broken=False):
    s = '<rect x="8" y="4" width="84" height="108" rx="6" fill="#FFF8E6" stroke="#fff" stroke-width="2"/><rect x="8" y="4" width="84" height="20" rx="6" fill="#F0A33A"/><text x="50" y="19" font-family="Noto Sans CJK JP,Noto Sans JP" font-weight="900" font-size="13" text-anchor="middle" fill="#fff">作り方</text>'
    for i in range(6):
        y = 36 + i * 13
        bad = broken and i >= 2
        dx = [0, 0, 9, -5, 12, 3][i] if bad else 0
        rot = [0, 0, 5, -7, 8, -5][i] if bad else 0
        col = "#E5484D" if bad else "#8A7A5C"
        s += f'<g transform="translate({dx} 0) rotate({rot} 50 {y})"><circle cx="20" cy="{y}" r="4" fill="{col}"/><rect x="29" y="{y-2.5}" width="{[50,42,52,40,48,34][i]}" height="5" rx="2.5" fill="{col}"/></g>'
    if broken:
        s += '<g transform="rotate(-8 50 49)"><rect x="60" y="40" width="30" height="16" rx="4" fill="#E5484D"/><text x="75" y="53" font-family="Noto Sans CJK JP,Noto Sans JP" font-weight="900" font-size="13" text-anchor="middle" fill="#fff">ぬ？</text></g>'
    return ("6 2 88 112", s)


liver = ("0 0 110 80", '<path d="M8 40 Q6 12 40 8 Q80 2 102 20 Q100 36 76 40 Q58 44 48 64 Q38 78 22 72 Q8 64 8 40Z" fill="#B5483C" stroke="#fff" stroke-width="2.5"/><path d="M52 8 Q56 26 48 42" stroke="#8C3329" stroke-width="3" fill="none"/><path d="M20 26 Q28 18 40 17" stroke="#DD8578" stroke-width="4" fill="none" stroke-linecap="round"/>')
_k = '<path d="M34 8 Q8 8 8 42 Q8 76 32 76 Q48 74 42 58 Q34 46 42 32 Q50 10 34 8Z" fill="#C9574B" stroke="#fff" stroke-width="2.5"/><path d="M18 30 Q20 18 30 17" stroke="#EE9B8F" stroke-width="4" fill="none" stroke-linecap="round"/>'
kidney = ("0 0 110 84", _k + f'<g transform="translate(110 0) scale(-1 1)">{_k}</g>')

shoot = ("0 0 70 100", '<path d="M35 3 Q60 40 60 97 H10 Q10 40 35 3Z" fill="#B9854F" stroke="#fff" stroke-width="2.5"/><path d="M35 5 Q52 34 47 58 Q30 48 24 26Z" fill="#8F5E33"/><path d="M20 34 Q36 48 38 78 Q20 72 11 64Z" fill="#7A4E2A"/><path d="M59 66 Q48 70 38 96 H60Z" fill="#8F5E33"/><path d="M35 3 L31 14 L41 15Z" fill="#6CC24A"/>')




def dry(body):
    """竹の絵の緑を、枯れた茶色に変える"""
    def f(m):
        r, g, b = (int(m[1][i:i + 2], 16) for i in (0, 2, 4))
        y = .3 * r + .6 * g + .1 * b
        return "#%02X%02X%02X" % (min(255, int(y * 1.15)), int(y * .85), int(y * .5)) if g > r and g > b else m[0]
    return re.sub(r"#([0-9A-Fa-f]{6})", f, body)


bamboo_dry = (bamboo[0], dry(bamboo[1]))
fang = ("0 0 90 100", '<path d="M4 6 H86 V26 Q66 36 45 34 Q24 36 4 26Z" fill="#F28B95" stroke="#fff" stroke-width="2.5"/>'
        + "".join(f'<path d="M{x} 26 Q{x+w/2} 20 {x+w} 26 Q{x+w} {26+h*.55} {x+w/2} {26+h} Q{x} {26+h*.55} {x} 26Z" fill="#fff" stroke="#8a8a8a" stroke-width="1.5"/>' for x, w, h in ((10, 20, 68), (31, 9, 18), (40.5, 9, 18), (50, 9, 18), (60, 20, 68))))
FIG = {"bamboo_dry": bamboo_dry, "fang": fang, "shoot": shoot, "bamboo": bamboo, "bamboo3": bamboo3, "sasa": sasa, "panda_sit": panda_sit, "paw5": paw(5, True), "paw6": paw(6), "paw7": paw(7), "gut_short": gut_short,
       "stomach1": stomach1, "stomach4": stomach4, "poop": poop, "shop_meat": shop("焼肉", "#D9443F"), "shop_meat_run": shop("焼肉", "#D9443F", True),
       "shop_buffet": shop("食べ放題", G2, icon="sasa"), "receptor": receptor(), "receptor_broken": receptor(True), "recipe": recipe(), "recipe_broken": recipe(True),
       "liver": liver, "kidney": kidney}


def china(path, ne):
    """中国の地図(国だけ)。四川・雲南の印は図解の「丸」で付ける。"""
    spec = importlib.util.spec_from_file_location("sk", Path(__file__).with_name("naze_shikai_figs.py"))
    sk = importlib.util.module_from_spec(spec)
    sk.lines_only = True
    spec.loader.exec_module(sk)
    q = sk.Q
    lon0, lat0, deg = 104, 33, 44
    img, dr = sk.new((22, 48, 74), (22, 48, 74))
    s = sk.H * q / deg
    k = math.cos(math.radians(lat0))
    pt = lambda p: ((p[0] - lon0) * k * s + sk.W * q / 2, (lat0 - p[1]) * s + sk.H * q / 2)
    for f in sk.load(ne, "ne_50m_admin_0_countries"):
        for po in sk.polys(f["geometry"]):
            if any(40 < p[0] < 170 and -10 < p[1] < 75 for p in po[0]):
                cn = f["properties"]["ADMIN"] == "China"
                dr.polygon([pt(p) for p in po[0]], fill=(142, 118, 70) if cn else (74, 78, 74))
    prov = {"Sichuan", "Yunnan"}
    for f in sk.load(ne, "ne_50m_admin_1_states_provinces"):
        if f["properties"].get("name") in prov:
            for po in sk.polys(f["geometry"]):
                dr.polygon([pt(p) for p in po[0]], fill=(196, 160, 84), outline=(235, 215, 160), width=5)
    sk.save(img, path)
    for n, lo, la in (("四川", 102.8, 30.6), ("雲南 昭通", 103.7, 27.3)):
        x, y = pt((lo, la))
        print(n, "位置=%.1f,%.1f" % (11 + 78 * x / (sk.W * q), 71.8 * y / (sk.H * q)))


def main():
    rows = numbered_keywords(Path(sys.argv[1]).read_text(encoding="utf-8"))
    work = Path(sys.argv[2])
    out = work / "選んだ画像"
    out.mkdir(parents=True, exist_ok=True)
    ne = Path(sys.argv[3]) if len(sys.argv) > 3 else work
    jobs = []
    for r in rows:
        if "自作" not in r["ja"]:
            continue
        for old in out.glob(f"{r['no']:03d}_*"):
            old.unlink()
        if r["en"].strip() == "map":
            china(out / f"{r['no']:03d}_{safe_name(r['ja'])}.jpg", ne)
            continue
        vb, body = FIG[r["en"].strip()]
        _, _, w, h = map(float, vb.split())
        k = 700 / h
        jobs.append({"svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w*k:.0f}" height="700">{body}</svg>', "w": round(w * k), "path": str(out / f"{r['no']:03d}_{safe_name(r['ja'])}.png")})
    js = """const {chromium}=require('playwright');(async()=>{const J=JSON.parse(require('fs').readFileSync(process.argv[2]));
const b=await chromium.launch();for(const j of J){const p=await b.newPage({viewport:{width:j.w,height:700}});
await p.setContent('<body style="margin:0;background:transparent">'+j.svg);await p.screenshot({path:j.path,omitBackground:true});await p.close()}await b.close()})()"""
    with tempfile.TemporaryDirectory() as t:
        (Path(t) / "j.json").write_text(json.dumps(jobs), encoding="utf-8")
        (Path(t) / "r.js").write_text(js, encoding="utf-8")
        subprocess.run(["node", f"{t}/r.js", f"{t}/j.json"], check=True)
    for j in jobs:
        im = Image.open(j["path"]).convert("RGBA")
        im.crop(im.getbbox()).save(j["path"])
    print(f"自作の絵 {len(jobs)} 枚")


if __name__ == "__main__":
    main()
