"""画像リストを「YMM4に並べる」と同じ動きで書き出し、できたプロジェクトの中で図解が重なっていないか調べる。

    python -m material_collector.ymm4_kasanari <画像リスト.html>

見本(画面の zkAudit)では重ならないのに、YMM4に並べると前の画面の見出しが残って重なったことがある
(2026-12-22、筋肉痛の回。ユーザー「所々文字重なりまくってる」)。渡す前に、zkAudit といっしょに0件にする。
グラフ・棒・線・矢印どうし(軸や根元が重なるのがふつう)と、章の紙のカードは数えない。
"""

import io
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

JS = r"""
const {chromium} = require('playwright'), fs = require('fs');
(async () => {
  const [html, dir] = process.argv.slice(1), b = await chromium.launch(), p = await b.newPage({acceptDownloads: true});
  await p.goto('file://' + html); await p.waitForTimeout(2000);
  const us = await p.evaluate(() => DATA.utterances); let f = 0;
  const items = us.map(u => { const L = Math.max(60, u.length * 8), o = {$type: 'YukkuriMovieMaker.Project.Items.VoiceItem, YukkuriMovieMaker', CharacterName: '魔理沙', Serif: u, Hatsuon: '', X: {Values: [{Value: 0}], Span: 0, AnimationType: 'なし'}, Frame: f, Layer: 2, Length: L}; f += L + 10; return o; });
  fs.writeFileSync(dir + '/t.ymmp', JSON.stringify({FilePath: 'C:\\v\\t.ymmp', Timelines: [{VideoInfo: {FPS: 60, Width: 1920, Height: 1080}, Items: items, Length: f, MaxLayer: 2}]}));
  await p.setInputFiles('#' + await p.evaluate(() => ymmpFile.id), dir + '/t.ymmp');
  const btn = p.locator('button').filter({hasText: /zip」をダウンロード/});
  await btn.waitFor({state: 'attached', timeout: 180000});
  const w = p.waitForEvent('download', {timeout: 60000}); await btn.last().evaluate(x => x.click()); await (await w).saveAs(dir + '/o.zip');
  fs.writeFileSync(dir + '/names.json', JSON.stringify(await p.evaluate(() => window.zkNames || {})));
  await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });
"""
LINES = {"グラフ", "棒", "線", "矢印", "枠", "丸"}


def value(prop, t):
    v = prop["Values"]
    return v[0]["Value"] + (v[-1]["Value"] - v[0]["Value"]) * t


def overlaps(zip_path, names):
    import numpy as np
    from PIL import Image

    archive = zipfile.ZipFile(zip_path)
    files = {n.split("/")[-1]: n for n in archive.namelist()}
    items = json.loads(archive.read("open_in_ymm4.ymmp").decode("utf-8-sig"))["Timelines"][0]["Items"]
    voices = sorted((i for i in items if "VoiceItem" in i["$type"]), key=lambda i: i["Frame"])
    drawn = [i for i in items if re.search(r"zukai_\d+[^\\]*$", i.get("FilePath", ""))]
    cache, found = {}, {}

    def ink(name):
        if name not in cache:
            cache[name] = np.asarray(Image.open(io.BytesIO(archive.read(files[name]))).convert("RGBA"))[..., 3] > 190
        return cache[name]

    for number, voice in enumerate(voices, 1):
        for frame in range(voice["Frame"] + 1, voice["Frame"] + voice["Length"], 12):
            shown = []
            for item in drawn:
                if item["Frame"] <= frame < item["Frame"] + item["Length"]:
                    name = item["FilePath"].split("\\")[-1]
                    kind, text = names.get(name[:9], ["", name])
                    if kind == "ページ":  # 1ページまるごとの手作りの図。重なりは書き出す道具のほうで調べる
                        continue
                    a, t = ink(name), (frame - item["Frame"]) / item["Length"]
                    shown.append((kind, text, a, round(960 + value(item["X"], t) - a.shape[1] / 2), round(540 + value(item["Y"], t) - a.shape[0] / 2)))
            if any(s[0] == "幕" for s in shown):
                continue
            for i, a in enumerate(shown):
                for b in shown[i + 1:]:
                    if (a[0] in LINES and b[0] in LINES) or (number, a[1], b[1]) in found:
                        continue
                    x0, y0 = max(a[3], b[3]), max(a[4], b[4])
                    x1 = min(a[3] + a[2].shape[1], b[3] + b[2].shape[1])
                    y1 = min(a[4] + a[2].shape[0], b[4] + b[2].shape[0])
                    if x1 <= x0 or y1 <= y0:
                        continue
                    n = int((a[2][y0 - a[4]:y1 - a[4], x0 - a[3]:x1 - a[3]] & b[2][y0 - b[4]:y1 - b[4], x0 - b[3]:x1 - b[3]]).sum())
                    if n > 60:
                        found[(number, a[1], b[1])] = f"{number}個目のセリフ「{voice['Serif'][:14]}」: {a[0]}「{a[1]}」と {b[0]}「{b[1]}」が重なる"
    return list(found.values())


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    with tempfile.TemporaryDirectory() as tmp:
        import os
        subprocess.run(["node", "-e", JS, str(Path(args[0]).resolve()), tmp], check=True, env={**os.environ, "NODE_PATH": root})
        out = overlaps(Path(tmp) / "o.zip", json.loads((Path(tmp) / "names.json").read_text(encoding="utf-8")))
    print("\n".join(out))
    print(f"YMM4に並べたときの重なり: {len(out)}件")


if __name__ == "__main__":
    main()
