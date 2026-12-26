"""オスの回(新しい形の台本 naze_osu_2.txt)の自作の絵。前の回の部品(naze_osu_figs.py)に、湖の断面・寄生虫・シロアリ・卵と精子などを足す。
PYTHONPATH=. python scripts/naze_osu_2_figs.py scripts/naze_osu_2_scenes.txt <作業フォルダ>
色: 水色=オスあり、オレンジ=メスだけ(コピー)、薄赤=敵(寄生虫・カビ)、黄=カギ・答え"""
import importlib.util, subprocess, tempfile
from pathlib import Path

spec = importlib.util.spec_from_file_location("osu", Path(__file__).with_name("naze_osu_figs.py"))
o = importlib.util.module_from_spec(spec)
spec.loader.exec_module(o)
B, O, RD, Y, GN, PU, GY, INK, W, g, one = o.B, o.O, o.RD, o.Y, o.GN, o.PU, o.GY, o.INK, o.W, o.g, o.one


def chu(c=RD):
    """貝に入りこむ寄生虫"""
    s = f'<path d="M12 44Q-2 22 18 10Q34 2 46 14Q58 26 50 44Q44 60 30 58Q18 56 12 44Z" fill="{c}" {W}/><path d="M12 32Q30 40 52 30M14 46Q30 52 49 44" stroke="#B33A3A" stroke-width="2.5" fill="none"/>'
    return s + f'<circle cx="24" cy="21" r="3" fill="{INK}"/><circle cx="38" cy="21" r="3" fill="{INK}"/><path d="M18 14l8 3M44 14l-8 3" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/><circle cx="31" cy="29" r="3" fill="{INK}"/>'


def eggs(n=7):
    pts = ((8, 8), (30, 4), (52, 12), (18, 26), (42, 30), (64, 28), (6, 42), (30, 48), (56, 48))[:n]
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="7.5" fill="{RD}" {W}/>' for x, y in pts)


def sick():
    """中が虫だらけの貝"""
    return o.snail("#8C8F99") + "".join(g(x, y, chu(), .3) for x, y in ((34, 26), (50, 16), (64, 28), (49, 34)))


def termite(c, soldier=False, crown=False):
    s = "".join(f'<path d="M{x} 34L{x-6+i*3} 52" stroke="#E6E2D6" stroke-width="3.5" stroke-linecap="round"/>' for i, x in enumerate((40, 50, 60)))
    s += f'<ellipse cx="80" cy="28" rx="30" ry="15" fill="{c}" {W}/>' + "".join(f'<path d="M{x} 15Q{x+5} 28 {x} 41" stroke="#fff" stroke-width="2" fill="none" opacity=".8"/>' for x in (70, 82, 94))
    s += f'<ellipse cx="50" cy="28" rx="13" ry="11" fill="{c}" {W}/>'
    if soldier:
        s += f'<path d="M12 20Q-6 18 -10 28Q0 24 10 27ZM12 38Q-6 40 -10 30Q0 34 10 31Z" fill="#6B3E26" {W}/><rect x="6" y="14" width="34" height="28" rx="11" fill="#D9772B" {W}/>'
    else:
        s += f'<circle cx="26" cy="28" r="13" fill="{c}" {W}/><path d="M16 20Q6 14 4 6M14 24Q4 24 -4 18" stroke="#E6E2D6" stroke-width="2.5" fill="none"/>'
    s += f'<circle cx="22" cy="25" r="2.6" fill="{INK}"/>'
    return s + (f'<path d="M14 14L12 -4L20 4L26 -8L32 4L40 -4L38 14Z" fill="{Y}" {W}/>' if crown else "")


def nest(cs):
    """巣の中の6匹。1匹目は冠、2匹目が兵隊"""
    s = '<path d="M6 30Q0 0 60 4Q180 -12 300 4Q356 2 350 60Q360 130 320 146Q180 162 40 148Q-4 140 6 90Z" fill="#6B4A2E" stroke="#fff" stroke-width="3"/><path d="M20 40Q16 14 70 18Q180 4 290 18Q338 18 334 64Q340 120 306 132Q180 144 50 134Q14 128 20 86Z" fill="#3A2718"/>'
    for i, c in enumerate(cs):
        s += g(38 + i % 3 * 98, 32 + i // 3 * 58, termite(c, i in (2, 4), i == 0), .72)
    return ("0 -8 358 166", s)


def sperm(c=B):
    return f'<path d="M20 10Q34 0 46 10T72 10T94 8" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M20 10Q34 0 46 10T72 10T94 8" stroke="{c}" stroke-width="3.4" fill="none" stroke-linecap="round"/><ellipse cx="13" cy="10" rx="12" ry="8.5" fill="{c}" {W}/>'


def egg(c=O):
    return f'<circle cx="50" cy="50" r="47" fill="{c}" {W}/><circle cx="50" cy="50" r="38" fill="#FFE0AE"/><circle cx="58" cy="54" r="19" fill="#F28C38"/><path d="M22 40Q26 24 40 19" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'


def lakes2():
    """山脈をはさんだ2つの湖"""
    s = f'<path d="M0 118H440V150H0Z" fill="#5E7F4B"/><path d="M120 120L176 38L200 66L226 10L256 58L276 36L326 120Z" fill="#7D8694" {W}/><path d="M212 36L226 10L241 34L232 30L225 40ZM166 53L176 38L186 50L176 50ZM268 46L276 36L285 50Z" fill="#fff"/>'
    for x in (62, 378):
        s += f'<ellipse cx="{x}" cy="126" rx="58" ry="17" fill="#4FB4E6" {W}/><path d="M{x-30} 124h18M{x+6} 130h20" stroke="#fff" stroke-width="2.5" opacity=".8"/>'
    return ("0 4 440 146", s)


def bag():
    return f'<path d="M22 4H48Q46 16 54 24Q72 44 62 66Q54 82 35 82Q16 82 8 66Q-2 44 16 24Q24 16 22 4Z" fill="#F7D9B8" fill-opacity=".35" stroke="#FFB347" stroke-width="4.5" stroke-dasharray="9 6"/>'


sn = lambda cols, per: o.snails(cols, per)
o.FIG.update({
    "dads10": o.crowd([Y] + ["#8E97A8"] * 9), "s_shallow": sn([B, B, B, B, O, B, B, B, B, B], 5), "s_deep": sn([O, O, O, B, O, O, O, O, O, O], 5),
    "pop94": sn([O, O, PU, O, O, O, O, O, PU, O], 5), "pop04": sn([PU, PU, PU, O, PU, PU, O, PU, PU, PU], 5),
    "chu": one(chu(), "2 2 58 60"), "chu3": ("0 0 190 62", "".join(g(i * 62, 0, chu()) for i in range(3))), "eggs": one(eggs(), "-2 -6 76 58"), "sick": one(sick(), "-4 8 98 54"),
    "king": one(termite(B, crown=True), "-8 -12 122 68"), "queen": one(termite(O, crown=True), "-8 -12 122 68"), "soldier": one(termite(O, True), "-14 8 128 48"), "worker": one(termite(O), "-8 2 122 54"),
    "nest_mix": nest([O, B, B, O, O, B]), "nest_f": nest([O] * 6), "bag": one(bag(), "0 0 70 86"),
    "egg": one(egg(), "0 0 100 100"), "mid": one(egg(GY), "0 0 100 100"), "sperms": ("0 0 330 150", "".join(g(6 + i % 3 * 108 + (i // 3 % 2) * 10, 6 + i // 3 * 30, sperm()) for i in range(15))),
    "houses10": o.row(o.house, [O, O, O, O, O, O, B, O, O, O], 90, 94), "lakes2": lakes2(), "sib4": o.row(o.animal, [Y, "#8E97A8", "#8E97A8", "#8E97A8"], 48, 46), "k20f": o.crowd([O] * 20), "snail_two": sn([B, O], 2), "locks_o": o.row(o.lock, [O] * 5, 56, 66),
    "aphid_two": o.row(o.aphid, [O, B], 78, 66), "germ_new": one(o.germ(PU), "-2 -2 54 54"),
})


def lake(path, ne=None):
    """湖の断面(下地)。左が浅い所、右が深い所"""
    import random
    random.seed(3)
    s = '<defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F86B5"/><stop offset="1" stop-color="#0E2F52"/></linearGradient><linearGradient id="k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B2C46"/><stop offset="1" stop-color="#3D5B7A"/></linearGradient></defs>'
    s += '<rect width="1920" height="993" fill="url(#k)"/><path d="M0 250L180 130L300 190L470 70L640 200L800 120L980 220L1180 90L1370 210L1560 120L1740 210L1920 140V300H0Z" fill="#33475F"/>'
    s += '<rect y="290" width="1920" height="703" fill="url(#w)"/><path d="M0 290H1920" stroke="#BFE9FF" stroke-width="7"/>'
    s += '<path d="M0 560Q300 600 640 620Q860 640 980 760Q1100 900 1300 925Q1600 945 1920 935V993H0Z" fill="#5A4630"/><path d="M0 560Q300 600 640 620Q860 640 980 760Q1100 900 1300 925Q1600 945 1920 935" fill="none" stroke="#8A6F4C" stroke-width="10"/>'
    for i in range(46):
        x = random.randint(10, 1910)
        y = 575 + x * .07 if x < 640 else (625 + (x - 640) * .4 if x < 980 else 770 + (x - 980) * .48 if x < 1300 else 930)
        h = random.randint(24, 60)
        s += f'<path d="M{x} {y+8:.0f}q{random.randint(-14,14)} {-h*.5:.0f} {random.randint(-8,8)} {-h}" stroke="#3F7F5A" stroke-width="7" fill="none" stroke-linecap="round"/>'
    html = f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="1920" height="993">{s}</svg>'
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:993}});await p.setContent(require('fs').readFileSync(process.argv[2],'utf8'));await p.screenshot({path:process.argv[3],type:'jpeg',quality:93});await b.close()})()"
    with tempfile.TemporaryDirectory() as t:
        (Path(t) / "a.html").write_text(html, encoding="utf-8")
        (Path(t) / "r.js").write_text(js)
        subprocess.run(["node", f"{t}/r.js", f"{t}/a.html", str(path)], check=True)


o.MAPS["lake"] = lake
if __name__ == "__main__":
    o.main()
