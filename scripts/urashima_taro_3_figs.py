"""浦島太郎(謎解き版)の図解3枚。本物の昔の絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

チャンネル「ゆっくり物語の裏側」の図解の見本。作りものの紙・筆の字体・記号の絵は使わない(ユーザーの希望。2026年12月25日)。
使い方: python scripts/urashima_taro_3_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント(ttf/otf)> <出力フォルダ>
絵のフォルダには kame.jpg bijo.jpg otohime.jpg nigasu.jpg oita.jpg tasukeru.jpg hako_morau.jpg akeru.jpg deai.jpg nakami.jpg tsurukame.jpg を置く
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 2380, 1490  # 写真と同じ枠(横62%・高さ69%)の形
PAPER, INK, GRAY, RED = "#f6f3ec", "#1c1a17", "#6f6a60", "#a3271f"


class Page:
    def __init__(self, src: Path, font: str):
        self.src, self.font = src, font
        self.img = Image.new("RGB", (W, H), PAPER)
        self.d = ImageDraw.Draw(self.img)

    def text(self, xy, s, size, fill=INK):
        self.d.text(xy, s, font=ImageFont.truetype(self.font, size), fill=fill, anchor="mm")

    def pic(self, name, x, y, w, h, center=(0.5, 0.5), faded=False):
        im = ImageOps.fit(Image.open(self.src / f"{name}.jpg").convert("RGB"), (w, h), Image.LANCZOS, centering=center)
        if faded:  # 切り取られて消えた所は、色を抜いて薄くする
            im = Image.blend(ImageOps.grayscale(im).convert("RGB"), Image.new("RGB", (w, h), PAPER), 0.35)
        self.img.paste(im, (x, y))
        self.d.rectangle([x, y, x + w - 1, y + h - 1], outline=GRAY if faded else INK, width=3)

    def arrow(self, x1, x2, y, fill=INK):
        self.d.line([x1, y, x2 - 14, y], fill=fill, width=7)
        self.d.polygon([(x2, y), (x2 - 34, y - 21), (x2 - 34, y + 21)], fill=fill)


def same_person(p: Page):
    p.text((W / 2, 150), "3つとも、同じ人", 130)
    w, h, y = 640, 760, 300
    xs = [80, 870, 1660]
    for x, name, label, c in zip(xs, ("kame", "bijo", "otohime"), ("釣った亀", "舟に現れた美女", "乙姫"), ((.5, .5), (.5, .5), (.35, .0))):
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 100), label, 92)
    for x in (795, 1585):
        for dy in (-20, 20):
            p.d.line([x - 42, y + h / 2 + dy, x + 42, y + h / 2 + dy], fill=RED, width=12)
    p.text((W / 2, 1360), "亀姫(かめひめ)", 100, RED)


def two_stories(p: Page):
    p.text((W / 2, 150), "もともと、別々の話", 130)
    w, h, y = 960, 740, 420
    for x, name, head, c in ((120, "nigasu", "亀を助ける話", (.5, .35)), (1300, "oita", "老人になる話", (.6, .5))):
        p.text((x + w / 2, 330), head, 100)
        p.pic(name, x, y, w, h, c)
    p.d.line([W / 2, 300, W / 2, 1160], fill=GRAY, width=4)
    p.text((W / 2, 1310), "あとの時代に、1つにくっついた", 112, RED)


def what_was_cut(p: Page):
    p.text((W / 2, 105), "教科書に残った所", 104)
    w, h, y = 620, 400, 190
    xs = [130, 880, 1630]
    for x, name, label, c in zip(xs, ("tasukeru", "hako_morau", "akeru"), ("亀を助けた", "箱をもらった", "開けたら老人になった"), ((.8, .25), (.5, .3), (.6, .1))):
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 62), label, 62)
    for x in (770, 1520):
        p.arrow(x, x + 90, y + h / 2)
    p.d.line([80, 745, W - 80, 745], fill=GRAY, width=4)
    p.text((W / 2, 850), "消えた所", 104, RED)
    w, h, y = 510, 400, 940
    for x, name, label, c in ((80, "deai", "2人の出会い", (.5, .4)), (650, None, "", None), (1220, "nakami", "箱の中身", (.5, .5)), (1790, "tsurukame", "鶴と亀の再会", (.5, .55))):
        if name:
            p.pic(name, x, y, w, h, c, faded=True)
            p.text((x + w / 2, y + h + 66), label, 62)
        else:
            p.d.rectangle([x, y, x + w - 1, y + h - 1], outline=GRAY, width=3)
            p.text((x + w / 2, y + 145), "『また会いたいと", 58)
            p.text((x + w / 2, y + 250), "思うなら』", 58)
            p.text((x + w / 2, y + h + 66), "別れぎわの言葉", 62)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((17, "図_亀と美女と乙姫", same_person), (27, "図_二つの話", two_stories), (50, "図_残った部分", what_was_cut)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
