import unittest

from material_collector.edge_text import plan, should_skip


class PlanTest(unittest.TestCase):
    def test_bottom_right_credit_is_cut_from_bottom(self):
        # 「『首都東京大観 1959年』」のような、右下の小さなキャプション
        p = plan([(676, 511, 839, 529)], 844, 533)
        l, t, r, b = p["crop"]
        self.assertEqual((l, t, r), (0, 0, 844))
        self.assertLess(b, 511)
        self.assertEqual(p["big"], [])

    def test_text_in_middle_is_kept(self):
        # 看板など、写真の真ん中の文字は消さない
        p = plan([(300, 200, 500, 260)], 800, 600)
        self.assertEqual(p["crop"], (0, 0, 800, 600))
        self.assertEqual(p["inpaint"], [])

    def test_big_title_is_reported_not_cut(self):
        p = plan([(63, 10, 459, 110)], 704, 447)
        self.assertEqual(p["crop"], (0, 0, 704, 447))
        self.assertEqual(len(p["big"]), 1)


class SkipTest(unittest.TestCase):
    def test_posters_and_irasutoya_are_skipped(self):
        self.assertTrue(should_skip("053_駅_STATION_1981_映画_ポスター.jpg", set()))
        self.assertTrue(should_skip("001_いらすとや_停電.png", set()))
        self.assertTrue(should_skip("038_前略おふくろ様_DVD.jpg", set()))
        self.assertTrue(should_skip("020_何か.jpg", {20}))
        self.assertFalse(should_skip("009_麻布中学_旧校舎_古写真.jpg", set()))


if __name__ == "__main__":
    unittest.main()
