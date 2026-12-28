"""『人間失格』の図解3枚。その回で選んだ本物の写真・絵を並べて、読みやすい明朝体(しっぽり明朝の極太)で短い言葉を付ける。

使い方: PYTHONPATH=scripts python scripts/ningen_shikkaku_figs.py <絵のフォルダ> <しっぽり明朝の太字フォント> <出力フォルダ>
絵のフォルダには douke.jpg(ルオーの道化師) egao.jpg(笑う子どもたち) hitogomi.jpg(銀座の人混み) hon.jpg(『人間失格』初版)
dazai.jpg(太宰治) jigazo.jpg(松本竣介の自画像) note.jpg(古いノート3冊) を置く
"""
import sys
from pathlib import Path

from urashima_taro_3_figs import GRAY, INK, RED, W, Page


def ticket(p: Page):
    p.text((W / 2, 150), "葉蔵が信じていたこと", 126)
    w, h, y = 620, 740, 300
    for x, name, label, c in zip((90, 880, 1670), ("douke", "egao", "hitogomi"), ("笑わせる", "笑顔をもらう", "人間の仲間"), ((.5, .1), (.35, .5), (.3, .5))):
        p.pic(name, x, y, w, h, c)
        p.text((x + w / 2, y + h + 100), label, 96)
    for x in (740, 1530):
        p.arrow(x, x + 110, y + h / 2)
    p.text((W / 2, 1345), "人の笑顔が、たった1枚の入場券", 112, RED)


def two_columns(p: Page, title, cols, rows, size=84):
    p.text((W / 2, 130), title, 122)
    w, h, y = 620, 700, 330
    for cx, (name, head, c) in zip((600, 1780), cols):
        p.text((cx, 265), head, 92)
        p.pic(name, int(cx - w / 2), y, w, h, c)
    for i, (a, b, col) in enumerate(rows):
        yy = 1125 + i * 125
        p.text((600, yy), a, size)
        p.text((1780, yy), b, size, col)
    p.d.line([W / 2, 240, W / 2, 1430], fill=GRAY, width=4)


def yozo_and_dazai(p: Page):
    two_columns(p, "そっくりで、ちがう2人", (("hon", "葉蔵(小説)", (.5, .5)), ("dazai", "太宰治", (.5, .1))), (
        ("父は最後まで生きている", "父は13歳のときに死去", INK),
        ("病院に3か月", "病院にひと月", INK),
        ("古い家でひっそり", "また書き始めた", RED)))


def two_portraits(p: Page):
    two_columns(p, "本当の顔を見せた、2回", (("jigazo", "1枚目の自画像", (.5, .2)), ("note", "2枚目の自画像", (.6, .5))), (
        ("竹一にだけ見せた", "マダムに送った", INK),
        ("押し入れの奥へ", "嘘を全部、種明かし", RED)), 92)


def main():
    src, font, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    for no, name, draw in ((60, "図_人の笑顔_入場券", ticket), (70, "図_葉蔵と太宰のちがい", yozo_and_dazai), (79, "図_1枚目と2枚目の自画像", two_portraits)):
        page = Page(src, font)
        draw(page)
        page.img.save(out / f"{no:03d}_{name}.png")


if __name__ == "__main__":
    main()
