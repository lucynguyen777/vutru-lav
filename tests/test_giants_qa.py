"""Real CPU previews: test dimensions, packaging, reproducibility and motion."""
import unittest

import numpy as np

from assets.giants_qa import LABELS, giant_image
from engine.studio import render


class GiantPreviewTest(unittest.TestCase):
    def test_scene_routing_and_motion(self):
        for key in LABELS:
            with self.subTest(key=key):
                a = np.asarray(render(key, (448, 252), time=.4))
                b = np.asarray(render(key, (448, 252), time=.4))
                c = np.asarray(render(key, (448, 252), time=1.3))
                self.assertEqual(a.shape, (252, 448, 3))
                self.assertTrue(np.array_equal(a,b))
                self.assertGreater(np.abs(a.astype(float)-c).sum(),100)

    def test_subject_renders_at_full_qa_resolution(self):
        for key in LABELS:
            with self.subTest(key=key):
                arr = np.asarray(giant_image(key, (1280, 720)))
                self.assertEqual(arr.shape,(720,1280,3))
                self.assertGreater(arr[180:365, 490:680, 0].std(), 10)
                self.assertGreater(arr[0:550,:,:].max(),150)
