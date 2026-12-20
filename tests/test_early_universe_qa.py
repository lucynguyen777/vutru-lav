import unittest

import numpy as np

from assets.early_universe_qa import _cmb, LABELS, early_universe_image
from engine.studio import render


class EarlyUniversePreviewTest(unittest.TestCase):
    def test_vt07_routing_static_and_unique(self):
        frames = []
        for key in LABELS:
            with self.subTest(key=key):
                image = render(key,(1280,720),time=.4)
                self.assertEqual(image.size,(1280,720))
                frame = np.asarray(image)
                self.assertGreater(np.count_nonzero(frame[:565, :, 2] > 115), 500)
                raw_a = np.asarray(early_universe_image(key,(448,252),time=.4))
                raw_b = np.asarray(early_universe_image(key,(448,252),time=2))
                np.testing.assert_array_equal(raw_a,raw_b)
                frames.append(frame[:565].tobytes())
        self.assertEqual(len(set(frames)),len(LABELS))

    def test_projected_sky_ellipse_and_color(self):
        frame = np.asarray(_cmb(161,81))
        self.assertEqual(frame.shape,(81,161,4))
        self.assertEqual(frame[0,0,3],0)
        self.assertEqual(frame[40,80,3],255)
        self.assertGreater(len(np.unique(frame[:,:,0])),90)
