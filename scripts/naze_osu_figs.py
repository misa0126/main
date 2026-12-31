"""オスの回の自作の絵(平らなイラスト)と地図。区切り表の「自作=名前」の番号に入れる。
PYTHONPATH=. python scripts/naze_osu_figs.py scripts/naze_osu_scenes.txt <作業フォルダ> [Natural Earth を置くフォルダ]
色: 水色=オス、オレンジ=コピーで増えるメス、薄赤=敵・負け、黄=カギ・答え"""
import importlib.util, json, math, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
from material_collector.auto_images import numbered_keywords, safe_name

B, O, RD, Y, GN, PU, GY, INK = "#5CC8F2", "#FFB347", "#FF6B6B", "#FFE45C", "#7BD67B", "#C79BF2", "#B9BEC7", "#2B2B33"
W = 'stroke="#fff" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"'
g = lambda x, y, s, k=1, r=0: f'<g transform="translate({x} {y}) scale({k}) rotate({r})">{s}</g>'


def animal(c, sad=False):
    """丸い生き物(40×40)。水色(オス)だけ頭に毛が3本"""
    s = f'<path d="M4 36 Q0 8 20 8 Q40 8 36 36 Q34 39 20 39 Q6 39 4 36Z" fill="{c}" {W}/>'
    if c == B:
        s = f'<path d="M20 9V0M15 10L11 3M25 10L29 3" stroke="{B}" stroke-width="3.5" stroke-linecap="round"/>' + s
    s += f'<circle cx="14" cy="21" r="2.4" fill="{INK}"/><circle cx="26" cy="21" r="2.4" fill="{INK}"/>'
    s += f'<path d="M15 {30 if sad else 27} Q20 {26 if sad else 31} 25 {30 if sad else 27}" stroke="{INK}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    return s


def crowd(cols, per=10):
    rows = math.ceil(len(cols) / per)
    return (f"-2 -4 {per*44+2} {rows*46+2}", "".join(g(i % per * 44, i // per * 46, animal(c)) for i, c in enumerate(cols)))


def lock(c, opened=False):
    a = "M12 26V16 Q12 4 25 4 Q38 4 38 16" + ("" if opened else "V26")
    return f'<path d="{a}" stroke="#fff" stroke-width="10" fill="none"/><path d="{a}" stroke="{GY}" stroke-width="6" fill="none"/><rect x="4" y="25" width="42" height="33" rx="6" fill="{c}" {W}/><circle cx="25" cy="38" r="5" fill="{INK}"/><rect x="23" y="39" width="4" height="11" rx="2" fill="{INK}"/>'


def key(c):
    return f'<path d="M30 15H72V27H66V21H60V29H53V21H30Z" fill="{c}" {W}/><circle cx="17" cy="18" r="15" fill="{c}" {W}/><circle cx="13" cy="18" r="5" fill="{INK}"/>'


def germ(c=RD):
    s = "".join(f'<path d="M{25+17*math.cos(a):.1f} {25+17*math.sin(a):.1f}L{25+25*math.cos(a):.1f} {25+25*math.sin(a):.1f}" stroke="{c}" stroke-width="4" stroke-linecap="round"/>' for a in [i * math.pi / 4 for i in range(8)])
    return s + f'<circle cx="25" cy="25" r="18" fill="{c}" {W}/><path d="M15 18l7 4M35 18l-7 4" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/><circle cx="19" cy="25" r="2.5" fill="{INK}"/><circle cx="31" cy="25" r="2.5" fill="{INK}"/><path d="M19 34Q25 30 31 34" stroke="{INK}" stroke-width="2.3" fill="none" stroke-linecap="round"/>'


def house(c, opened=False):
    return f'<path d="M4 36L40 6L76 36V84H4Z" fill="#F6E7CC" {W}/><path d="M0 38L40 4L80 38" stroke="{"#8A6A55"}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + g(22, 36, lock(c, opened), .72)


def snail(c):
    return f'<path d="M4 58Q0 46 12 46H60Q82 46 82 58Z" fill="#E9D5B0" {W}/><path d="M12 48L6 34M18 48L17 33" stroke="#E9D5B0" stroke-width="4" stroke-linecap="round"/><path d="M28 50Q18 24 44 14Q62 10 88 34Q74 56 28 50Z" fill="{c}" {W}/><path d="M40 50Q34 30 47 14M58 52Q54 34 63 17M73 48Q70 38 76 24" stroke="#fff" stroke-width="2.5" fill="none" opacity=".75"/>'


def snails(cols, per):
    rows = math.ceil(len(cols) / per)
    return (f"-4 8 {per*96} {rows*62}", "".join(g(i % per * 96, i // per * 62, snail(c)) for i, c in enumerate(cols)))


def card(c, n):
    return f'<rect x="0" y="0" width="34" height="48" rx="5" fill="#fff" stroke="{INK}" stroke-width="1.5"/><rect x="4" y="4" width="26" height="40" rx="3" fill="{c}"/><circle cx="17" cy="24" r="9" fill="#fff"/><text x="17" y="29.5" font-family="Noto Sans CJK JP" font-weight="900" font-size="15" text-anchor="middle" fill="{INK}">{n}</text>'


def hand(cs):
    return ("-6 -4 140 62", "".join(g(i * 31, abs(i - 1.5) * 3, card(c, n), 1, (i - 1.5) * 5) for i, (c, n) in enumerate(cs)))


def rotifer(dry=False):
    if dry:
        return ("0 0 70 60", f'<path d="M14 34Q10 14 34 12Q60 12 58 34Q56 50 34 50Q18 50 14 34Z" fill="#C9A36B" {W}/><path d="M22 24Q34 30 48 22M20 36Q34 42 52 34M30 16Q26 30 32 46M44 16Q46 30 40 46" stroke="#8A6A3D" stroke-width="2" fill="none"/>')
    return ("0 0 70 120", f'<path d="M30 92L26 116M40 92L44 116" stroke="#9BE7E0" stroke-width="6" stroke-linecap="round"/><path d="M22 30Q10 60 24 84Q35 100 46 84Q60 60 48 30Z" fill="#9BE7E0" {W}/><ellipse cx="22" cy="22" rx="15" ry="11" fill="#CFF7F2" {W}/><ellipse cx="48" cy="22" rx="15" ry="11" fill="#CFF7F2" {W}/>'
            + "".join(f'<path d="M{x} 13V4" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/>' for x in (12, 18, 24, 30, 40, 46, 52, 58)) + f'<ellipse cx="35" cy="60" rx="8" ry="14" fill="#5FBFB5"/><circle cx="31" cy="38" r="2.4" fill="{INK}"/><circle cx="39" cy="38" r="2.4" fill="{INK}"/>')


def aphid(c):
    return f'<path d="M20 40L8 56M30 44L26 60M44 42L50 58" stroke="#E6E2D6" stroke-width="3" stroke-linecap="round"/><path d="M12 24Q2 14 0 6M14 22Q10 10 14 2" stroke="#E6E2D6" stroke-width="2.5" fill="none" stroke-linecap="round"/><path d="M52 20L60 10M58 26L68 20" stroke="#E6E2D6" stroke-width="3" stroke-linecap="round"/><ellipse cx="38" cy="30" rx="25" ry="18" fill="{c}" {W}/><circle cx="15" cy="29" r="10" fill="{c}" {W}/><circle cx="12" cy="27" r="2.4" fill="{INK}"/>'


def fish(c):
    return f'<path d="M68 26L92 8Q86 26 92 44Z" fill="{c}" {W}/><path d="M34 10Q44 -2 60 10Z" fill="{c}" {W}/><ellipse cx="42" cy="26" rx="36" ry="18" fill="{c}" {W}/><circle cx="18" cy="22" r="3.4" fill="{INK}"/><path d="M30 14Q36 26 30 38" stroke="#fff" stroke-width="2.5" fill="none"/>'


def nematode(c):
    p = "M6 40Q20 4 36 26T68 26T96 12"
    return f'<path d="{p}" stroke="#fff" stroke-width="17" fill="none" stroke-linecap="round"/><path d="{p}" stroke="{c}" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="94" cy="10" r="2.2" fill="{INK}"/>'


def palm(dead=False, shoot=False):
    c, c2, t = ("#8C7A4E", "#6E5F3C", "#7A6A48") if dead else ("#5FBF45", "#3F9A35", "#A9C46A")
    s = f'<path d="M44 44H56L60 112H40Z" fill="{t}" {W}/>'
    for a in ((40, 68, 100, 125, 150, 178) if dead else (-165, -130, -95, -60, -25, 5)):
        x, y = 50 + 46 * math.cos(math.radians(a)), 44 + (46 if not dead else 40) * math.sin(math.radians(a))
        mx, my = 50 + 30 * math.cos(math.radians(a - 25)), 40 + 30 * math.sin(math.radians(a - 25))
        s += f'<path d="M50 46Q{mx:.0f} {my:.0f} {x:.0f} {y:.0f}" stroke="#fff" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M50 46Q{mx:.0f} {my:.0f} {x:.0f} {y:.0f}" stroke="{c}" stroke-width="11" fill="none" stroke-linecap="round"/><path d="M50 46Q{mx:.0f} {my:.0f} {x:.0f} {y:.0f}" stroke="{c2}" stroke-width="2" fill="none"/>'
    if shoot:
        s += f'<path d="M70 112V92" stroke="{t}" stroke-width="7"/><path d="M70 94Q60 84 62 70Q72 78 70 94Q80 88 84 76Q86 92 70 98Z" fill="{Y}" {W}/>'
    return s


def cell():
    return ("0 0 130 110", f'<ellipse cx="65" cy="55" rx="60" ry="50" fill="#F7B8C4" {W}/><circle cx="48" cy="52" r="20" fill="#D9708A"/><circle cx="48" cy="52" r="8" fill="#A8455F"/>' + g(82, 26, lock(Y)))


def wbc():
    sp = [(Y, -30), (GN, 20), (B, 75), (PU, 130), (O, 185), (RD, 240)]
    s = "".join(g(60 + 40 * math.cos(math.radians(a)), 60 + 40 * math.sin(math.radians(a)), f'<path d="M-3 0H12M12 0L22 -8M12 0L22 8" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M-3 0H12M12 0L22 -8M12 0L22 8" stroke="{c}" stroke-width="5.5" fill="none" stroke-linecap="round"/>', 1, a) for c, a in sp)
    return ("-6 -6 132 132", s + f'<circle cx="60" cy="60" r="41" fill="#EEF2FF" {W}/><path d="M42 58Q42 42 56 46Q66 34 76 48Q88 58 76 70Q64 82 54 70Q42 72 42 58Z" fill="#9A8FD9"/>')


def helix(l, r):
    s = ""
    for i in range(9):
        y = 8 + i * 12
        a = math.sin(i * .8) * 24
        s += f'<path d="M50 {y}H{50+a:.1f}" stroke="{l}" stroke-width="5"/><path d="M50 {y}H{50-a:.1f}" stroke="{r}" stroke-width="5"/>'
    p1 = "M" + " L".join(f"{50+math.sin(i*.08)*24:.1f} {8+i*1.2:.1f}" for i in range(81))
    p2 = "M" + " L".join(f"{50-math.sin(i*.08)*24:.1f} {8+i*1.2:.1f}" for i in range(81))
    return ("20 0 60 112", s + "".join(f'<path d="{p}" stroke="#fff" stroke-width="10" fill="none"/><path d="{p}" stroke="{c}" stroke-width="6.5" fill="none"/>' for p, c in ((p1, l), (p2, r))))


row = lambda f, cols, dx, h, y0=0: (f"-4 {y0-4} {dx*len(cols)} {h}", "".join(g(i * dx, 0, f(c)) for i, c in enumerate(cols)))
one = lambda s, vb: (vb, s)
MIX = [B, O, GN, Y, PU]
hands = {"hand_b": [(B, 1), (B, 2), (B, 3), (B, 4)], "hand_o": [(O, 1), (O, 2), (O, 3), (O, 4)], "hand_m1": [(B, 1), (O, 2), (O, 3), (B, 4)],
         "hand_m2": [(O, 1), (O, 2), (B, 3), (B, 4)], "hand_m3": [(B, 1), (B, 2), (O, 3), (O, 4)]}
FIG = {
    "osu": one(animal(B), "0 -2 40 44"), "mesu": one(animal(O), "0 6 40 36"), "ko": one(animal(GN), "0 6 40 36"),
    "g5_5": crowd([B] * 5 + [O] * 5), "g10": crowd([O] * 10), "k20": crowd(([B] * 5 + [O] * 5) * 2), "k40": crowd([O] * 40),
    "g_five": crowd([O] * 5), "g1_9": crowd([B] + [O] * 9), "g3_7": crowd([B] * 3 + [O] * 7), "g_mut": crowd([B] * 5 + [PU] + [O] * 4), "g_all": crowd([PU] * 10),
    "g_color": crowd([B, GN, O, PU, Y, RD, GN, PU, B, O]),
    "snail_b": snails([B], 1), "snail_o": snails([O], 1), "snail_kids_s": snails([B, O], 2), "snail_kids_c": snails([O, O], 2), "snail_mix": snails([O, B, O, O, B, O, O, O], 4),
    "town_same": row(house, [O] * 5, 90, 94), "town_mix": row(house, MIX, 90, 94),
    "town_open": row(lambda c: house(c, True), [O] * 5, 90, 94), "town_mix1": ("-4 -4 450 94", "".join(g(i * 90, 0, house(c, c == O)) for i, c in enumerate(MIX))),
    "lock_o": one(lock(O), "0 0 50 62"), "lock_y": one(lock(Y), "0 0 50 62"), "locks_pop": row(lock, [O, O, O, B, O, O, GN], 56, 66), "locks_y": row(lock, [Y] * 7, 56, 66), "locks_mix": row(lock, MIX, 56, 66),
    "key_o": one(key(O), "0 0 76 36"), "germ": one(germ(), "-2 -2 54 54"),
    "germ_keys": ("-4 -4 340 60", "".join(g(i * 112, 0, germ()) + g(i * 112 + 50, 12, key(c), .7) for i, c in enumerate((B, O, GN)))),
    "germ_key_o": ("-4 -4 340 60", "".join(g(i * 112, 0, germ()) + g(i * 112 + 50, 12, key(O), .7) for i in range(3))),
    "wamushi": rotifer(), "wamushi_dry": rotifer(True), "wamushi3": ("0 0 230 120", "".join(g(i * 78, 0, rotifer()[1]) for i in range(3))),
    "aphid_o": one(aphid(O), "-2 -2 74 64"), "aphid_b": one(aphid(B), "-2 -2 74 64"), "aphids": row(aphid, [O] * 5, 78, 66),
    "fish_o": one(fish(O), "2 -2 94 52"), "fish_b": one(fish(B), "2 -2 94 52"), "fish_m": one(fish(GN), "2 -2 94 52"),
    "worm_o": one(nematode(O), "-4 -4 112 58"), "worm_b": one(nematode(B), "-4 -4 112 58"),
    "worm_two": ("-4 -4 112 110", nematode(O) + g(0, 48, nematode(B))), "worms_o": ("-4 -4 340 58", "".join(g(i * 112, 0, nematode(O)) for i in range(3))),
    "palm": one(palm(), "0 -6 104 122"), "palm_shoot": one(palm(shoot=True), "0 -6 104 122"),
    "palms": ("0 -6 520 122", "".join(g(i * 104, 0, palm()) for i in range(5))), "palms_dead": ("0 -6 520 122", "".join(g(i * 104, 0, palm(True)) for i in range(5))),
    "area_s": ("0 0 150 150", f'<rect x="41" y="41" width="69" height="69" fill="{GN}" {W}/>'), "area_l": ("0 0 150 150", f'<rect x="2" y="2" width="146" height="146" fill="{RD}" {W}/>'),
    "cell": cell(), "wbc": wbc(), "dna_both": helix(B, O), "dna_half": helix("#6B7080", O),
    "sensor_few": one(row(lock, [O, O], 56, 66)[1], "-4 -4 112 66"), "sensor_many": one(row(lock, [O, B], 56, 66)[1], "-4 -4 112 66"),
    **{k: hand(v) for k, v in hands.items()},
}


def region(path, ne, lon0, lat0, deg, hit, prov=(), marks=()):
    """地図。hit の国(または prov の県)だけ明るくする"""
    spec = importlib.util.spec_from_file_location("sk", Path(__file__).with_name("naze_shikai_figs.py"))
    sk = importlib.util.module_from_spec(spec)
    sk.lines_only = True
    spec.loader.exec_module(sk)
    q = sk.Q
    img, dr = sk.new((22, 48, 74), (22, 48, 74))
    s, k = sk.H * q / deg, math.cos(math.radians(lat0))
    pt = lambda p: ((p[0] - lon0) * k * s + sk.W * q / 2, (lat0 - p[1]) * s + sk.H * q / 2)
    layer = "ne_10m_admin_0_countries" if prov else "ne_50m_admin_0_countries"
    for f in sk.load(ne, layer):
        for po in sk.polys(f["geometry"]):
            if any(abs(p[0] - lon0) < deg * 2 and abs(p[1] - lat0) < deg for p in po[0]):
                dr.polygon([pt(p) for p in po[0]], fill=(214, 140, 62) if f["properties"]["ADMIN"] in hit else (84, 92, 88))
    if prov:
        for f in sk.load(ne, "ne_10m_admin_1_states_provinces"):
            if f["properties"].get("admin") == "Japan" and f["properties"].get("name") in prov:
                for po in sk.polys(f["geometry"]):
                    dr.polygon([pt(p) for p in po[0]], fill=(214, 140, 62))
    sk.save(img, path)
    for n, lo, la in marks:
        x, y = pt((lo, la))
        print(n, "位置=%.1f,%.1f" % (11 + 78 * x / (sk.W * q), 71.8 * y / (sk.H * q)))


SK = {"Tokushima", "Kagawa", "Ehime", "Kochi", "Kōchi", "Fukuoka", "Saga", "Nagasaki", "Kumamoto", "Ōita", "Oita", "Miyazaki", "Kagoshima"}
MAPS = {"map_sk": lambda p, n: region(p, n, 134.5, 34.2, 9, (), SK, (("四国", 133.4, 33.6), ("九州", 130.9, 32.5))),
        "map_eo": lambda p, n: region(p, n, 131.5, 30.2, 13, (), {"Ehime", "Okinawa"}, (("愛媛", 132.8, 33.6), ("沖縄", 127.9, 26.5))),
        "map_mg": lambda p, n: region(p, n, 38, -17, 40, ("Madagascar",), (), (("マダガスカル", 46.7, -19),))}


RITTAI = False


def main():
    rows = numbered_keywords(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2]) / "選んだ画像"
    out.mkdir(parents=True, exist_ok=True)
    ne = Path(sys.argv[3]) if len(sys.argv) > 3 else Path(sys.argv[2])
    jobs = []
    for r in rows:
        if "自作" not in r["ja"]:
            continue
        for old in out.glob(f"{r['no']:03d}_*"):
            old.unlink()
        name = r["en"].strip()
        if name in MAPS:
            MAPS[name](out / f"{r['no']:03d}_{safe_name(r['ja'])}.jpg", ne)
            continue
        vb, body = FIG[name]
        _, _, w, h = map(float, vb.split())
        k = 500 / h
        jobs.append({"svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w*k:.0f}" height="500">{body}</svg>', "w": round(w * k), "path": str(out / f"{r['no']:03d}_{safe_name(r['ja'])}.png")})
    js = """const {chromium}=require('playwright');(async()=>{const J=JSON.parse(require('fs').readFileSync(process.argv[2]));
const b=await chromium.launch();const p=await b.newPage();for(const j of J){await p.setViewportSize({width:j.w,height:500});
await p.setContent('<body style="margin:0;background:transparent">'+j.svg);await p.screenshot({path:j.path,omitBackground:true})}await b.close()})()"""
    with tempfile.TemporaryDirectory() as t:
        (Path(t) / "j.json").write_text(json.dumps(jobs), encoding="utf-8")
        (Path(t) / "r.js").write_text(js, encoding="utf-8")
        subprocess.run(["node", f"{t}/r.js", f"{t}/j.json"], check=True)
    if RITTAI:  # 面ごとに影を入れて立体感を出す(rittai.py)
        from material_collector.rittai import shiage
        shiage(j["path"] for j in jobs)
    for j in jobs:
        im = Image.open(j["path"]).convert("RGBA")
        im.crop(im.getbbox()).save(j["path"])
    print(f"自作の絵 {len(jobs)} 枚")


if __name__ == "__main__":
    main()
