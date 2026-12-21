import unittest
import numpy as np
from engine.studio import render


class PaleoLandscapeQA(unittest.TestCase):
    def test_each_asset_renders_statically_and_is_distinct(self):
        images = []
        for i in (71, 72, 73, 74, 77):
            a = np.asarray(render(f'SC{i:03}', (384,216), 0))
            b = np.asarray(render(f'SC{i:03}', (384,216), .92))
            self.assertEqual(a.shape, (216,384,3))
            self.assertTrue(np.array_equal(a,b))
            self.assertGreater(a[:177].std(), 12)
            images.append(a)
        for i,a in enumerate(images):
            for b in images[i+1:]:
                self.assertGreater(np.abs(a[:177].astype(float)-b[:177]).mean(), 3)

    def test_caption_band_contains_title_and_safe_whitespace(self):
        a = np.asarray(render('SC073', (1280,720)))
        self.assertGreater(np.count_nonzero(a[612:670,56:620,0]>175), 700)
        self.assertTrue(np.all(a[610:710,1240:1279] == (10,19,25)))
