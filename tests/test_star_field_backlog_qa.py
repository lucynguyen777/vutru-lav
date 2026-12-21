import unittest

import numpy as np

from engine.studio import render


class StarFieldBacklogQA(unittest.TestCase):
    ids = ('AST003', 'AST013', 'AST016', 'AST021', 'AST022')

    def test_dispatch_is_deterministic_and_visually_distinct(self):
        images = []
        for key in self.ids:
            a = np.asarray(render(key, (384,216)))
            b = np.asarray(render(key, (384,216), time=.9))
            self.assertEqual(a.shape, (216,384,3))
            self.assertTrue(np.array_equal(a,b), key)
            self.assertGreater(a[:170].std(), 4, key)
            images.append(a)
        for idx,a in enumerate(images):
            for b in images[idx+1:]:
                self.assertGreater(np.abs(a[:170].astype(float)-b[:170]).mean(), 2)

    def test_title_and_footer_fit(self):
        for key in self.ids:
            a = np.asarray(render(key, (384,216)))
            self.assertGreater(a[181:211].max(), 230, key)
            self.assertTrue(np.all(a[211:,:9] == np.uint8([9,15,24])), key)
            self.assertTrue(np.all(a[211:,-9:] == np.uint8([9,15,24])), key)
