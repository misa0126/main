"""『【不潔だからではない】なぜ宗教では特定の食べ物を禁止するのか？』のサムネ。絵1枚+白い明朝1行(material_collector/thumb_ichigyou.py)。
  案1 鎖をかけた肉(AIの絵)「禁じられた食べ物」 / 案2 寝そべる2頭の豚の版画(Wellcome Collection V0021681、著作権切れ)「豚を禁じた理由」 / 案3 花の冠の牛(AIの絵)「神聖な牛の謎」
  預言者の顔・聖典の文字・礼拝の場所は描かない。
PYTHONPATH=. python scripts/shukyo_shoku_tabu_4_thumb.py <出力フォルダ> <豚の版画.jpg> <AIの絵のフォルダ>"""
from __future__ import annotations

import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from material_collector import thumb_ichigyou as t, thumb_kata as k


def buta(im):
    """豚だけ燃える赤、まわりは冷たい緑がかった黒"""
    w, h = im.size
    im = im.crop((int(w * .17), int(h * .36), int(w * .985), int(h * .36) + int(w * .815 * 9 / 16)))
    pos = dict(cx=.5, cy=.5, contrast=1.3, vig=.35)
    a = t.hanga(im, (4, 12, 14), (120, 150, 140), (30, 62, 62), **pos)
    b = t.hanga(im, (26, 2, 4), (255, 214, 170), (222, 44, 34), **pos)
    m = Image.new("L", (1280, 720), 0)
    MASK(ImageDraw.Draw(m))
    a.paste(b, (0, 0), m.filter(ImageFilter.GaussianBlur(7)))
    return a.resize((1600, 900), Image.LANCZOS).crop((30, 160, 1310, 880))          # 左の豚の顔が、真ん中の文字の上に出るようにずらす


def MASK(d):
    d.polygon([(48, 240), (75, 180), (150, 120), (260, 82), (400, 62), (520, 44), (600, 60), (665, 108), (700, 122), (765, 120), (742, 165), (708, 185), (712, 240), (696, 285),
               (700, 322), (660, 332), (600, 318), (560, 305), (622, 372), (585, 372), (500, 332), (470, 355), (380, 372), (268, 362), (262, 400), (275, 425), (215, 422), (205, 372),
               (140, 372), (150, 405), (105, 405), (88, 350), (50, 315)], fill=255)
    d.polygon([(700, 345), (735, 290), (800, 245), (900, 215), (1000, 212), (1120, 214), (1220, 240), (1275, 290), (1278, 365), (1180, 400), (1040, 415), (930, 440), (850, 490),
               (760, 535), (690, 550), (650, 568), (605, 550), (585, 520), (630, 508), (662, 430), (570, 448), (610, 400), (672, 372)], fill=255)


def yose(p, z, x, y, sat=1.0):
    im = Image.open(p).convert("RGB")
    im = im.resize((int(1280 * z), int(720 * z)), Image.LANCZOS).crop((x, y, x + 1280, y + 720))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(sat)).enhance(1.08).convert("RGBA")


def ushi(p):
    """下のすみの、葉っぱに見える模様を暗い青に沈める"""
    im = yose(p, 1.25, 160, 150)
    m = Image.new("L", (1280, 720), 0)
    d = ImageDraw.Draw(m)
    d.polygon([(-80, 400), (170, 400), (235, 560), (190, 800), (-80, 800)], fill=255)
    d.polygon([(1360, 400), (1085, 400), (1035, 560), (1090, 800), (1360, 800)], fill=255)
    im.paste((6, 40, 74, 255), (0, 0), m.filter(ImageFilter.GaussianBlur(26)))
    return im


if __name__ == "__main__":
    f = sys.argv[3]
    k.build([("案1_禁じられた食べ物", t.ichigyou(yose(f + "/meat.png", 1.0, 0, 0, 1.25), "禁じられた食べ物")),
             ("案2_豚を禁じた理由", t.ichigyou(buta(Image.open(sys.argv[2]).convert("RGB")), "豚を禁じた理由")),
             ("案3_神聖な牛の謎", t.ichigyou(ushi(f + "/cow.png"), "神聖な牛の謎"))], sys.argv[1], "tabuD")
