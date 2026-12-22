"""図解の絵を、同じ絵柄の色付きの平らなイラスト(Fluent Emoji Flat。MITライセンス)で入れる。

検索で集めた絵は絵柄がばらばらになり、白い背景も残りやすい。よくある物(魚・卵・肺・工場など)はここから入れると早い。
区切り表の英語の所を「fluent 名前」と書いておく:   ~82: 絵 魚=fluent fish 位置=… 大 @魚

    python -m material_collector.flat_icon 絵 scripts/<名前>_scenes.txt <作業フォルダ>
        「fluent 名前」の番号の絵を 作業フォルダ/選んだ画像/ に作る(npm と、はじめから入っている Chromium を使う)。
        「fluent rice-ball*5」で5個横に並べた1枚、「fluent horse@90」で90度回した1枚になる
    python -m material_collector.flat_icon 探す fish
        使える名前を探す
    python -m material_collector.flat_icon 番号を移す <前の区切り表> <新しい区切り表> <前の画像フォルダ> <新しい画像フォルダ>
        絵を足して番号がずれたとき、検索ワード(日本語)が同じ画像を新しい番号で写す。残りの番号を出す
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PACK = "@iconify-json/fluent-emoji-flat"


def _rows(table: Path) -> list[dict]:
    from .auto_images import numbered_keywords

    return numbered_keywords(table.read_text(encoding="utf-8"))


def icons() -> dict:
    cache = Path(tempfile.gettempdir()) / "fluent-emoji-flat"
    data = cache / "package" / "icons.json"
    if not data.exists():
        cache.mkdir(parents=True, exist_ok=True)
        subprocess.run(["npm", "pack", PACK], cwd=cache, check=True, capture_output=True)
        subprocess.run(["tar", "xzf", next(cache.glob("*.tgz")).name], cwd=cache, check=True)
    return json.loads(data.read_text(encoding="utf-8"))["icons"]


def draw(rows: list[tuple[str, Path]]) -> None:
    """(「名前*数@角度」, 保存先) の絵を、透明な背景のPNGにする。"""
    data, jobs = icons(), []
    for spec, path in rows:
        m = re.fullmatch(r"([\w-]+)(?:\*(\d+))?(?:@(-?\d+))?", spec)
        if not m or m.group(1) not in data:
            raise SystemExit(f"「{spec}」という絵はありません(python -m material_collector.flat_icon 探す 〜 で探す)")
        n, rot = int(m.group(2) or 1), int(m.group(3) or 0)
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {32 * n} 32" width="{560 * n}" height="560">' + "".join(
            f'<g transform="translate({32 * i} 0) rotate({rot} 16 16)">{data[m.group(1)]["body"]}</g>' for i in range(n)) + "</svg>"
        jobs.append({"svg": svg, "w": 560 * n, "path": str(path)})
    js = """const {chromium}=require('playwright');(async()=>{const J=JSON.parse(require('fs').readFileSync(process.argv[2]));
const b=await chromium.launch();for(const j of J){const p=await b.newPage({viewport:{width:j.w,height:560}});
await p.setContent('<body style="margin:0;background:transparent">'+j.svg);await p.screenshot({path:j.path,omitBackground:true});await p.close()}await b.close()})()"""
    with tempfile.TemporaryDirectory() as t:
        (Path(t) / "j.json").write_text(json.dumps(jobs), encoding="utf-8")
        (Path(t) / "r.js").write_text(js, encoding="utf-8")
        subprocess.run(["node", f"{t}/r.js", f"{t}/j.json"], check=True)
    from PIL import Image

    for _, path in rows:  # まわりの余白を切る(書いた大きさどおりに出るように)
        im = Image.open(path).convert("RGBA")
        im.crop(im.getbbox()).save(path)


def main(argv: list[str]) -> int:
    if argv[:1] == ["探す"]:
        print("\n".join(k for k in icons() if all(w in k for w in argv[1:])))
    elif argv[:1] == ["絵"]:
        from .auto_images import safe_name

        out = Path(argv[2]) / "選んだ画像"
        out.mkdir(parents=True, exist_ok=True)
        todo = []
        for r in _rows(Path(argv[1])):
            if r["en"].startswith("fluent "):
                for old in out.glob(f"{r['no']:03d}_*"):
                    old.unlink()
                todo.append((r["en"][7:].strip(), out / f"{r['no']:03d}_{safe_name(r['ja'])}.png"))
        draw(todo)
        print(f"絵を {len(todo)} 枚入れました")
    elif argv[:1] == ["番号を移す"]:
        old, new = _rows(Path(argv[1])), _rows(Path(argv[2]))
        src, dst = Path(argv[3]), Path(argv[4])
        dst.mkdir(parents=True, exist_ok=True)
        files = {int(p.name[:3]): p for p in src.glob("[0-9][0-9][0-9]_*")}
        pool: dict[str, list[Path]] = {}
        for r in old:
            if r["no"] in files:
                pool.setdefault(r["ja"], []).append(files[r["no"]])
        rest = []
        for r in new:
            got = pool.get(r["ja"])
            if got:
                f = got.pop(0) if len(got) > 1 else got[0]
                shutil.copy(f, dst / f"{r['no']:03d}{f.name[3:]}")
            else:
                rest.append(r)
        print(f"{len(new) - len(rest)} 枚を写しました。残り:")
        for r in rest:
            print(f"  {r['no']}: {r['ja']} = {r['en']}")
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
