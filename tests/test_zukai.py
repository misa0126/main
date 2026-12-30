import unittest

from material_collector.check_scenes import check
from material_collector.html_sheet import build_sheet, image_groups, parse_scene_table
from material_collector.zukai import parse_overlay

SCRIPT = "魔理沙「船が沖へ行く」\n霊夢「小さくなる？」\n魔理沙「ところが下から隠れる」\n魔理沙「地球は丸い」\n魔理沙「教科書がある」\n"
TABLE = """## 船
1: 図解の背景 古紙=自作 @-
~1: 絵 帆船 シルエット=sailing ship silhouette 左 大 @船
~2: 文字「小さくなる？」 右上 @小さく
~3: 矢印 ✕→ 中央 赤 @下から
~3: 文字「下から」 右 黄 箱=紺 @下から
~4: 消す
~4: 絵 地球 アイコン=earth icon 中央 @地球
## 本
5: 天球論=Sphere @教科書
~5: 枠 左 幅=40 高さ=80 @教科書
"""


class OverlayTest(unittest.TestCase):
    def test_photo_card(self):
        from material_collector.auto_images import is_photo_card, numbered_keywords
        rows = numbered_keywords("## 船\n1: 下地 海=sea @-\n~1: 絵 写真 港=port photo 位置=30,20 高さ=20 @船\n~2: 絵 帆船=ship icon 左 @小さく\n")
        self.assertEqual([is_photo_card(r) for r in rows], [False, True, False])

    def test_parse_kinds_and_options(self):
        o = parse_overlay(3, "矢印 ✕→ 中央 赤 大 @下から")
        self.assertEqual((o["kind"], o["mark"], o["dir"], o["color"], o["size"], o["pos"], o["trigger"]), ("矢印", "✕", "→", "赤", "大", [50, 42], "下から"))
        o = parse_overlay(2, "文字「誤報\\n多い」 位置=30,40 箱=赤")
        self.assertEqual((o["text"], o["pos"], o["box"]), ("誤報\n多い", [30.0, 40.0], "赤"))
        o = parse_overlay(1, "絵 うつ病 シルエット=depression icon 左下 小")
        self.assertEqual((o["words"], o["pos"], o["size"]), ("うつ病 シルエット=depression icon", [26, 64], "小"))
        with self.assertRaises(ValueError):
            parse_overlay(1, "矢印 中央")
        with self.assertRaises(ValueError):
            parse_overlay(1, "文字「あ」 どこか")

    def test_engagement_options(self):
        o = parse_overlay(5, "文字「牛は［生きた工場］」 開く=6 揺れ @工場")
        self.assertEqual((o["reveal"], o["shake"]), (6, True))
        with self.assertRaises(ValueError):
            parse_overlay(5, "文字「あ」 開く=5")
        with self.assertRaises(ValueError):
            parse_overlay(5, "絵 牛 シルエット=cow 開く=6")
        o = parse_overlay(3, "文字「【20億人】」 衝撃")
        # るーい風: 衝撃でも揺らさない(揺れ を書いたときだけ揺れる。2026年12月18日)
        self.assertTrue(o["shock"] and not o.get("shake"))
        self.assertEqual((o["pos"], o["size"]), ([50, 36], "特大"))
        o = parse_overlay(3, "印「ナゾ①/3」 @-")
        self.assertEqual((o["kind"], o["box"], o["align"]), ("印", "札", "right"))

    def test_rui_kinds(self):
        o = parse_overlay(10, "グラフ 値=0,40,10,60 位置=50,40 幅=40 高さ=25 軸 黄 @快感")
        self.assertEqual((o["kind"], o["values"], o["w"], o["h"], o["axis"]), ("グラフ", [0, 40, 10, 60], 40, 25, True))
        with self.assertRaises(ValueError):
            parse_overlay(10, "グラフ 値=5")
        self.assertEqual(parse_overlay(11, "暗く @-")["kind"], "暗く")
        self.assertEqual(parse_overlay(12, "戻す")["src"], "戻す")

    def test_new_kinds(self):
        o = parse_overlay(1, "見出し「『地球が丸い証拠』を載せた教科書」 @教科書")
        self.assertEqual((o["kind"], o["text"], o["pos"]), ("見出し", "『地球が丸い証拠』を載せた教科書", [50, 0]))
        o = parse_overlay(1, "吹き出し「普段接しない\\n物質なら」 位置=70,80 しっぽ=左")
        self.assertEqual((o["kind"], o["tail"], o["text"]), ("吹き出し", "左", "普段接しない\n物質なら"))
        o = parse_overlay(1, "注「※複数の論文」")
        self.assertEqual((o["align"], o["size"]), ("right", "小"))
        o = parse_overlay(1, "矢印 ↓ 位置=63,56 小 「日本では」")
        self.assertEqual((o["dir"], o["label"], o["size"]), ("↓", "日本では", "小"))
        o = parse_overlay(1, "絵 牛 シルエット=cow 左 光=黄 色=紫 キラキラ")
        self.assertEqual((o["glow"], o["tint"], o["sparkle"], o["words"]), ("黄", "紫", True, "牛 シルエット=cow"))
        self.assertEqual(parse_overlay(1, "消す 吹き出し 文字")["targets"], ["吹き出し", "文字"])
        o = parse_overlay(1, "時計 目盛り=10 時刻=3:33 位置=67,33 中 色=薄赤")
        self.assertEqual((o["kind"], o["ticks"], o["time"], o["tint"]), ("時計", 10, [3, 33], "薄赤"))
        o = parse_overlay(1, "円グラフ 割合=1*24 色分け=黄*12,紺*12")
        self.assertEqual((len(o["values"]), o["colors"][11], o["colors"][12]), (24, "黄", "紺"))
        self.assertEqual(parse_overlay(1, "玉 色=赤 小")["kind"], "玉")
        o = parse_overlay(1, "棒人間 走る 位置=62,32 動く=74,32 小 向き=左 顔=笑う マーク=？ 秒=0.8")
        self.assertEqual((o["kind"], o["pose"], o["move"], o["facing"], o["face"], o["mark"], o["moveSec"]),
                         ("棒人間", "走る", [74, 32], "左", "笑う", "？", 0.8))
        self.assertEqual(parse_overlay(1, "写真 右")["pos"], [70, 38])
        self.assertTrue(parse_overlay(1, "線 縦 長さ=60")["vertical"])
        o = parse_overlay(1, "棒 位置=6,71 幅=82 高さ=11 赤")
        self.assertEqual((o["kind"], o["pos"], o["w"], o["h"], o["color"]), ("棒", [6.0, 71.0], 82.0, 11.0, "赤"))
        with self.assertRaises(ValueError):
            parse_overlay(1, "絵 牛 色=金")

    def test_reference_style_kinds(self):
        # 2026-12-12 参考の動画に合わせて足した書き方
        o = parse_overlay(3, "薄く「炭水化物」「脂質」 @脂質")
        self.assertEqual((o["kind"], o["match"], o["targets"]), ("薄く", ["炭水化物", "脂質"], []))
        self.assertEqual(parse_overlay(3, "薄く 絵")["targets"], ["絵"])
        o = parse_overlay(1, "引き出し「大量の蛋白質」 位置=20,25 先=30,40")
        self.assertEqual((o["kind"], o["text"], o["to"]), ("引き出し", "大量の蛋白質", [30.0, 40.0]))
        with self.assertRaises(ValueError):
            parse_overlay(1, "引き出し「先がない」 位置=20,25")
        o = parse_overlay(1, "円グラフ 割合=80,20 色分け=オレンジ,黄緑 小")
        self.assertEqual((o["values"], o["colors"]), ([80.0, 20.0], ["オレンジ", "黄緑"]))
        o = parse_overlay(1, r"文字「《栄養バランス》\n重要性［低］」 箱=札 丸=オレンジ 強調=緑")
        self.assertEqual((o["box"], o["disc"], o["emph"]), ("札", "オレンジ", "緑"))
        self.assertTrue(parse_overlay(1, "矢印 → 太")["fat"])
        self.assertTrue(parse_overlay(1, "絵 ゾウ シルエット=elephant 特大 半透明")["faint"])

    def test_pictures_are_numbered_but_not_grouped(self):
        segs = parse_scene_table(TABLE)
        self.assertEqual([k.ja for k in segs[0]["keywords"]], ["図解の背景 古紙", "帆船 シルエット", "地球 アイコン"])
        self.assertEqual(image_groups(segs[0]), [[0]])
        self.assertEqual([o["kind"] for o in segs[0]["shapes"]], ["文字", "矢印", "文字", "消す"])
        self.assertEqual([o["kind"] for o in segs[1]["shapes"]], ["枠"])

    def test_note_stick_and_water(self):
        o = parse_overlay(1, "説明「1年に【約1m】低下」 強調=赤 @低下")
        self.assertEqual((o["kind"], o["text"]), ("説明", "1年に【約1m】低下"))
        self.assertEqual(parse_overlay(1, "棒人間 驚く だれ=霊夢 位置=49,30 @あ")["who"], "霊夢")
        o = parse_overlay(1, "棒人間 沈む 位置=32,38 大 手=-12,55/12,55 持つ=新聞 顔=焦る @真水")
        self.assertEqual((o["pose"], o["face"], o["size"]), ("沈む", "焦る", "大"))
        self.assertIn("新聞", o.values())
        o = parse_overlay(1, "水そう 位置=66,41 幅=26 高さ=32 水位=80 塩=1 @塩")
        self.assertEqual((o["kind"], o["pos"]), ("水そう", [66.0, 41.0]))

    def test_overlay_outside_segment_is_an_error(self):
        with self.assertRaises(ValueError):
            parse_scene_table("## a\n1: 甲\n~3: 文字「x」\n3: 乙\n")
        with self.assertRaises(ValueError):
            parse_scene_table("## a\n1: 甲\n~0: 文字「x」\n")

    def test_sheet_numbers_and_checks(self):
        html = build_sheet(SCRIPT, TABLE, "テスト")
        self.assertIn('"ov": {', html)
        self.assertIn('"shapes": [', html)
        self.assertIn('"zkFont": "data:font/ttf;base64,', html)
        images = check(SCRIPT, TABLE)
        self.assertEqual(sorted(i["no"] for i in images if isinstance(i["no"], int)), [1, 2, 3, 4])
        self.assertFalse([i for i in images if i["warnings"]])
        bad = TABLE.replace("~2: 文字「小さくなる？」 右上 @小さく", "~2: 文字「小さくなる？」 右上 @丸い")
        self.assertTrue([i for i in check(SCRIPT, bad) if i["warnings"]])


if __name__ == "__main__":
    unittest.main()


class FigStyleTest(__import__("unittest").TestCase):
    def test_draws_wide_figure(self):
        import tempfile, os
        from PIL import Image
        from material_collector.fig_style import Fig
        f = Fig("見出し")
        f.panel((1100, 200, 1900, 800), accent="黄")
        f.text((1150, 300), "1周 【230メートル】\n(小さく)", 44)
        f.arrow((100, 500), (400, 500))
        f.bar((100, 600, 600, 700), color="赤")
        f.car((800, 500), angle=45)
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "a.png")
            f.save(out)
            self.assertEqual(Image.open(out).size, (2040, 1000))
