import unittest

from material_collector.check_scenes import check
from material_collector.html_sheet import parse_scene_table

SCRIPT = "\n".join([
    "魔理沙「将棋を覚えた」",
    "霊夢「へえ」",
    "魔理沙「だが熱が出た」",
    "魔理沙「父は喜んだんだろうな」",
    "魔理沙「そして駒袋をもらった」",
    "霊夢「いいわね」",
    "魔理沙「大切にした」",
])


def warnings(table: str) -> list[list[str]]:
    return [img["warnings"] for img in check(SCRIPT, table)]


class CheckScenesTest(unittest.TestCase):
    def test_trigger_is_parsed_and_not_in_caption(self):
        seg = parse_scene_table("1: 升田=Masuda|升田幸三 @兄弟子/升田\n")[0]
        self.assertEqual(seg["captions"], ["升田幸三"])
        self.assertEqual(seg["triggers"], [["兄弟子", "升田"]])
        self.assertEqual(seg["keywords"][0].en, "Masuda")
        self.assertEqual(parse_scene_table("1: 升田\n")[0]["triggers"], [None])

    def test_good_table_has_no_warnings(self):
        self.assertEqual(warnings("1: 将棋 @将棋\n3: 熱 @熱\n5: 駒袋 @駒袋\n"), [[], [], []])

    def test_person_photo_before_name_is_said(self):
        script = "\n".join([
            "魔理沙「ジョー・フレージャーに勝った」", "魔理沙「シングルも出した」", "魔理沙「長年の主治医が手紙を書いた」",
            "魔理沙「そして1人の男と出会う」", "魔理沙「名トレーナーの、ジョー・マーティンだ」", "魔理沙「マーティンは喜んだ」",
        ])

        def named(row: str) -> str:
            return "".join(check(script, "1: 本人 @-\n" + row)[1]["warnings"])

        self.assertIn("台本で名前を言うか", named("3: 医者|ファーディ・パチェコ @主治医\n"))
        self.assertIn("台本で名前を言うか", named("3: 先生|チャラン・シン @主治医\n"))  # 「シングル」の「シン」では出たことにならない
        self.assertIn("5 行目から", named("3: 名トレーナー|ジョー・マーティン @主治医\n"))
        self.assertEqual(named("4: 名トレーナー|ジョー・マーティン 位置=50,90 @1人の男\n"), "")  # 次のセリフで名前が出る
        self.assertEqual(named("6: 名トレーナー|ジョー・マーティン @喜んだ\n"), "")
        self.assertEqual(named("3: 両親|本人の両親 @主治医\n"), "")

    def test_switch_too_early(self):
        result = warnings("1: 将棋 @将棋\n3: 駒袋 @駒袋\n")
        self.assertIn("5 行目で初めて", result[1][0])

    def test_switch_one_line_early(self):
        # 「だが熱が出た」の前置きの行から駒袋を出すと1セリフ早い。「そして駒袋をもらった」の行から出す
        result = warnings("1: 将棋 @将棋\n4: 駒袋 @駒袋\n")
        self.assertIn("開始行を 5 に", result[1][0])

    def test_switch_too_late(self):
        result = warnings("1: 将棋 @将棋\n3: 熱 @熱/喜ん\n6: 駒袋 @駒袋\n")
        self.assertTrue(any("切り替えが遅すぎる" in w for w in result[2]))
        self.assertTrue(any("霊夢のセリフから始まっている" in w for w in result[2]))

    def test_missing_trigger_and_dash(self):
        result = warnings("1: 将棋\n3: 本人 @-\n5: 駒袋 @手紙\n")
        self.assertIn("きっかけ(@)が書いていない", result[0])
        self.assertEqual(result[1], [])
        self.assertIn("台本のどこにも出てこない", result[2][0])


class ZukaiNotesTest(unittest.TestCase):
    """図解の文字の、いらない改行と、絵のない画面を知らせる(ユーザーの希望。2026-12-22)"""

    SCRIPT = "魔理沙「死海の塩分は約30％だ」\n魔理沙「海は約3％だ」\n"

    def notes(self, table):
        found = []
        check(self.SCRIPT, table, found)
        return found

    def test_needless_line_break(self):
        found = self.notes("1: 下地 死海=Dead Sea @死海\n~1: 水そう 位置=50,40 幅=40 高さ=24\n~1: 文字「死海\\n【約30％】」 位置=50,60 @死海\n")
        self.assertEqual(len(found), 1)
        self.assertIn("1行で書く", found[0])

    def test_text_only_screen(self):
        found = self.notes("1: 下地 死海=Dead Sea @死海\n~1: 文字「死海 【約30％】」 位置=50,60 @死海\n")
        self.assertEqual(found, [])  # 1画面だけなら知らせない。文字だけの画面もよい(2026年12月31日)

    def test_good_screen(self):
        self.assertEqual(self.notes("1: 下地 死海=Dead Sea @死海\n~1: 湖 位置=48,40 幅=60 高さ=28 出口 水位=80 塩=60\n~1: 文字「死海 【約30％】」 位置=50,62 @死海\n"), [])


class TitleCallTest(unittest.TestCase):
    SCRIPT = "霊夢「なぜ？」\n魔理沙「それじゃあ、今回は『なぜ〇〇なのか？』\nについて解説していくぜ！」\n霊夢「お願い」\n"

    def test_missing_title_is_reported(self):
        from material_collector.check_scenes import title_call_note
        self.assertIn("2行目", title_call_note(self.SCRIPT, "1: 下地 空=sky @-\n~4: 印「第1章 はじめ」 @-\n"))
        self.assertIsNone(title_call_note(self.SCRIPT, "1: 下地 空=sky @-\n~2: 印「なぜ〇〇なのか？」 @-\n"))
        self.assertIsNone(title_call_note(self.SCRIPT, "1: 人物=person @-\n"))

    def test_title_until_greeting(self):
        from material_collector.check_scenes import title_call_note
        script = "霊夢「なぜ？」\n魔理沙「今回は『なぜ空は青いのか？』について解説していくぜ！」\n霊夢「よろしくお願いします！」\n魔理沙「まずは光だ」\n魔理沙「光は波だ」\n"
        table = "1: 下地 空=sky @-\n~2: 印「なぜ空は青いのか？」 @-\n"
        self.assertIsNone(title_call_note(script, table + "4: 下地 光=light @光\n"))
        self.assertIn("4行目", title_call_note(script, table + "5: 下地 光=light @光\n"))
        self.assertIn("4行目", title_call_note(script, table + "3: 下地 光=light @光\n4: 下地 波=wave @光\n"))

    def test_chapter_card(self):
        from material_collector.check_scenes import chapter_card_note
        self.assertIn("4・9行目", chapter_card_note("~4: 印「第1章 はじめ」 @-\n~9: 印「まとめ」 @-\n"))
        self.assertIsNone(chapter_card_note("~2: 印「なぜ〇〇なのか？」 @-\n"))


if __name__ == "__main__":
    unittest.main()


class SceneCountTest(unittest.TestCase):
    """図解の回の、後ろの画像の区切りの数(画面を全部消す回数は決めない)"""

    SCRIPT = "\n".join(f"魔理沙「セリフ{i}」" for i in range(1, 301))

    def note(self, scenes, drawn=150):
        from material_collector.check_scenes import scene_count_note

        rows = [f"{i + 1}: 下地 森{i}=forest @-" for i in range(scenes)] + [f"{i + 51}: 写真{i}=photo @-" for i in range(20)]  # 写真は数えない
        rows += [f"~{n}: 文字「あ」 @-" for n in range(101, 101 + drawn)] + [f"~{n}: 消す 全部 @-" for n in range(101, 191)]
        return scene_count_note(self.SCRIPT, "## a\n" + "\n".join(rows) + "\n")

    def test_scenes(self):
        self.assertIsNone(self.note(9))
        self.assertIn("下地が16種類", self.note(16))
        self.assertIsNone(self.note(16, drawn=50))


class PageIdTest(unittest.TestCase):
    def test_captions_triggers_and_memos_do_not_change_page_id(self):
        import json
        import re

        from material_collector.html_sheet import build_sheet

        def page_id(table):
            html = build_sheet(SCRIPT, table, "テスト")
            return json.loads(re.search(r"const DATA = (\{.*?\});\n", html).group(1))["id"]

        base = page_id("## a\n1: 将棋\n3: 熱=fever\n")
        self.assertEqual(base, page_id("# メモ\n## a\n1: 将棋|名前 @将棋\n3: 熱=fever @熱\n"))
        self.assertNotEqual(base, page_id("## a\n1: 将棋\n4: 熱=fever\n"))


class LayoutNoteTest(unittest.TestCase):
    def table(self, screens, body):
        rows = ["1: 下地 壁=wall @-"]
        for n in range(screens):
            rows += [f"~{n * 9 + 2}: 消す 全部 @-"] + [f"~{n * 9 + 3}: {b} @-" for b in body]
        return "## a\n" + "\n".join(rows) + "\n"

    def test_repeated_layouts(self):
        from material_collector.check_scenes import layout_note

        two_rows = [f"絵 物{i} 位置={x},{y}" for i, (x, y) in enumerate(((30, 20), (66, 20), (30, 51), (66, 51)))]
        self.assertIn("30回続いている", layout_note(self.table(30, two_rows)))
        self.assertIn("30画面のうち30画面", layout_note(self.table(30, two_rows)))
        self.assertIsNone(layout_note(self.table(30, two_rows + ["グラフ 値=0,1 位置=50,30"])))  # グラフのある画面は数えない
        self.assertIsNone(layout_note(self.table(30, ["絵 大きな図 位置=48,28"] + ["文字「名前」 位置=70,20"] * 3)))
        self.assertIsNone(layout_note(self.table(3, two_rows)))  # 図解の少ない回は見ない

    def test_pictures(self):
        from material_collector.check_scenes import picture_note

        words = [f"文字「名前{i}」 位置=48,{10 + i}" for i in range(4)]
        two = ["絵 犬=fluent dog 位置=30,20 高さ=18", "絵 猫=fluent cat 位置=66,20 高さ=18"]
        self.assertIsNone(picture_note(self.table(30, words)))  # 文字だけの画面はよい
        self.assertIn("並べただけ", picture_note(self.table(30, two + words)))
        self.assertNotIn("並べただけ", picture_note(self.table(30, two + words + ["矢印 → 位置=48,20"])))
        self.assertIn("消してからもう一度", picture_note(self.table(30, two + words)))
        self.assertIn("大きすぎる", picture_note(self.table(30, ["絵 犬=fluent dog 位置=30,20 高さ=30"] + words)))
        self.assertIsNone(picture_note(self.table(3, two)))  # 図解の少ない回は見ない

    def test_short_screens(self):
        from material_collector.check_scenes import short_screens_note

        body = [f"文字「名前{i}」 位置=48,{10 + i}" for i in range(4)]
        self.assertIsNone(short_screens_note(self.table(30, body)))  # 9行ごとならよい
        rows = ["1: 下地 壁=wall @-"]
        for n in range(30):
            rows += [f"~{n * 4 + 2}: 消す 全部 @-"] + [f"~{n * 4 + 2}: {b} @-" for b in body]
        self.assertIn("短い画面が", short_screens_note("\n".join(rows)))
        self.assertIsNone(short_screens_note("\n".join(rows[:20])))  # 図解の少ない回は見ない


class PreviousVersionsTest(unittest.TestCase):
    def test_previous_versions_list_old_ids_and_keywords(self):
        from material_collector.html_sheet import page_ids, previous_versions

        old_table = "## a\n1: 将棋|名前\n3: 風邪\n"
        current_id = page_ids("テスト", SCRIPT, "## a\n1: 将棋\n3: 熱 @熱\n")[0]
        result = previous_versions("テスト", [(SCRIPT, old_table)], current_id)
        self.assertEqual({v["id"] for v in result}, set(page_ids("テスト", SCRIPT, old_table)))
        self.assertEqual(result[0]["images"], [{"no": 1, "ja": "将棋", "start": 1}, {"no": 2, "ja": "風邪", "start": 3}])
        # 今の版と同じIDは入れない
        self.assertEqual(previous_versions("テスト", [(SCRIPT, "## a\n1: 将棋\n3: 熱\n")], current_id), [])
