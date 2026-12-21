import unittest

import numpy as np

from assets.outer_worlds_qa import CAPTIONS
from engine.studio import render


class OuterWorldsQA(unittest.TestCase):
    def test_distinct_static_portraits(self):
        fields = []
        for key in CAPTIONS:
            img = np.asarray(render(key, (384, 216)))
            self.assertEqual(img.shape, (216, 384, 3))
            self.assertTrue(np.array_equal(img, np.asarray(render(key, (384, 216), time=.9))))
            self.assertGreater(img[:160].std(), 12)
            fields.append(img[:160].astype(float))
        for i, first in enumerate(fields):
            for second in fields[i+1:]:
                self.assertGreater(np.abs(first-second).mean(), 2)

    def test_lettering_stays_in_reserved_band(self):
        for key in CAPTIONS:
            img = np.asarray(render(key, (384, 216)))
            self.assertTrue(np.all(img[172:,:8] == [10,17,27]))
            self.assertTrue(np.all(img[172:,-8:] == [10,17,27]))
            self.assertGreater(img[172:].max(),230)
