"""図解の回の画像リストを作り、ずれ・重なりを調べ、全画面を並べた見本まで一度に作る(約1分)。

python -m material_collector.zukai_make scripts/<名前> <自作の絵.py> <作業フォルダ> [--title 題]
  scripts/<名前>.txt・_scenes.txt・_yomi.txt を使う。自作の絵は scripts/nodo_b_figs.py の形
  写真は <作業フォルダ>/写真/<検索ワードの空白を_にした名前>.jpg に置く(番号は付けない。番号がずれても使い回せる)。
    auto_images fetch で保存した画像を、頭の「001_」を取った名前で写す
  <作業フォルダ>/版1・版2… と毎回新しいフォルダに作る(前の版は消さない)。中に 画像リスト.html・見本1.png…・検査.txt
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageStat

from .auto_images import numbered_keywords

AUDIT = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:1000}});
await p.goto('file://'+process.argv[1]);await p.waitForTimeout(4000);const r=await p.evaluate(()=>window.zkAudit());
console.log(r.map(x=>typeof x=='string'?x:JSON.stringify(x)).join('\\n'));await b.close()})()"""
# 図解を「消す」直前と、区切りの最後の画面(=出そろった画面)だけを撮る
SHOTS = """const {chromium}=require('playwright');const fs=require('fs');(async()=>{const [,f,out,k,n,sc]=process.argv;
const er=new Set([...fs.readFileSync(sc,'utf8').matchAll(/^~(\\d+): 消す/gm)].map(m=>+m[1]));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:1000}});await p.goto('file://'+f);await p.waitForTimeout(6000);
const L=await p.evaluate(()=>[...document.querySelectorAll('.zkwrap')].map(w=>[...w.querySelectorAll('.zkhead button')].map(x=>+x.innerText.replace(/\\D/g,''))));
let T=[];L.forEach((r,w)=>r.forEach((t,i)=>{if(i==r.length-1||er.has(r[i+1]))T.push([w,i,t])}));
for(const [w,i,t] of T.filter((_,m)=>m%n==k)){await p.evaluate(([w,i])=>document.querySelectorAll('.zkwrap')[w].querySelectorAll('.zkhead button')[i].click(),[w,i]);await p.waitForTimeout(1600);
for(let q=0;q<4;q++){try{await p.locator('.zkwrap').nth(w).locator('.zk').first().screenshot({path:`${out}/${String(t).padStart(3,'0')}.png`,timeout:8000});break}catch(e){await p.waitForTimeout(500)}}}await b.close()})()"""


def photos(scenes, src, out):
    """区切り表の写真を、ワードの名前で拾って番号を付ける。暗すぎ・明るすぎの下地は直す"""
    files = {f.stem: f for f in src.iterdir()}
    for r in numbered_keywords(scenes.read_text(encoding="utf-8")):
        if "自作" in r["ja"]:
            continue
        k = r["ja"].split("|")[0].replace(" ", "_")
        f = files.get(k) or files.get(k.replace("写真_", "", 1))
        if not f:
            print("★写真がない:", r["no"], r["ja"])
            continue
        to = out / f"{r['no']:03d}_{k}{f.suffix}"
        shutil.copy(f, to)
        im = Image.open(to)
        if min(im.size) < 480:
            print(f"★写真が小さい: {r['no']} {r['ja']} {im.size}")
        if k.startswith("下地_"):
            im = im.convert("RGB")
            v = ImageStat.Stat(im.convert("L")).mean[0]
            if not 70 <= v <= 88:
                im = ImageEnhance.Brightness(im).enhance(min((74 if v < 70 else 84) / v, 2.2))
                ImageEnhance.Color(im).enhance(1.15).save(to, quality=92)


def sheets(shots, out, per=24, w=800):
    """見本を2列×12段ずつ並べる"""
    fs = sorted(shots.glob("*.png"))
    for s in range(0, len(fs), per):
        g = []
        for f in fs[s:s + per]:
            m = Image.open(f).convert("RGB")
            m = m.resize((w, int(m.height * w / m.width)))
            g.append(m.crop((0, 0, w, int(m.height * .73))))
        h = max(m.height for m in g) + 8
        c = Image.new("RGB", (w * 2 + 10, h * ((len(g) + 1) // 2)))
        for i, m in enumerate(g):
            c.paste(m, (i % 2 * (w + 10), i // 2 * h))
        c.save(out / f"見本{s // per + 1}.png")
    return len(fs)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("base")
    a.add_argument("figs")
    a.add_argument("work")
    a.add_argument("--title", default="")
    o = a.parse_args()
    base, work = Path(o.base).resolve(), Path(o.work).resolve()
    txt, scenes = base.with_name(base.name + ".txt"), base.with_name(base.name + "_scenes.txt")
    n = 1
    while (work / f"版{n}").exists():
        n += 1
    R = work / f"版{n}"
    (R / "選んだ画像").mkdir(parents=True)
    (R / "画面").mkdir()
    root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    env = {**os.environ, "NODE_PATH": root, "PYTHONPATH": str(Path(__file__).resolve().parent.parent)}
    py = [sys.executable, "-m"]
    subprocess.run([sys.executable, o.figs, str(scenes), str(R)], check=True, env=env)
    photos(scenes, work / "写真", R / "選んだ画像")
    html = R / "画像リスト.html"
    subprocess.run(py + ["material_collector.html_sheet", str(txt), str(scenes), str(html), "--title", o.title or base.name,
                         "--images", str(R / "選んだ画像")], check=True, env=env)
    log = open(R / "検査.txt", "w", encoding="utf-8")
    ps = [subprocess.Popen(["node", "-e", AUDIT, str(html)], stdout=log, stderr=log, env=env)]
    ps += [subprocess.Popen(["node", "-e", SHOTS, str(html), str(R / "画面"), str(k), "3", str(scenes)], env=env) for k in range(3)]
    bad = [p.wait(timeout=170) for p in ps]
    log.close()
    chk = subprocess.run(py + ["material_collector.check_scenes", str(txt), str(scenes)], capture_output=True, text=True, env=env).stdout
    print("\n".join(x for x in chk.splitlines() if "⚠" in x or "★" in x))
    print((R / "検査.txt").read_text(encoding="utf-8"))
    print("画面", sheets(R / "画面", R), "枚 →", R, "" if not any(bad) else "★途中で失敗した物がある")


if __name__ == "__main__":
    main()
