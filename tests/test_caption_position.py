import unittest

from material_collector.html_sheet import parse_scene_table, split_caption_position


class CaptionPositionTest(unittest.TestCase):
    def test_split(self):
        self.assertEqual(split_caption_position("升田幸三 位置=30,85"), ("升田幸三", [30.0, 85.0]))
        self.assertEqual(split_caption_position("升田幸三 位置=30:85"), ("升田幸三", [30.0, 85.0]))
        self.assertEqual(split_caption_position("リー・マーヴィン"), ("リー・マーヴィン", None))

    def test_comma_in_position_is_not_an_image_separator(self):
        table = "## t\n1: 大山康晴 升田幸三=Oyama Masuda|升田幸三 位置=25,70 @大山, 大山康晴 晩年=Oyama|- @-\n"
        seg = parse_scene_table(table)[0]
        self.assertEqual([k.ja for k in seg["keywords"]], ["大山康晴 升田幸三", "大山康晴 晩年"])
        self.assertEqual(split_caption_position(seg["captions"][0]), ("升田幸三", [25.0, 70.0]))


if __name__ == "__main__":
    unittest.main()
