import unittest

import numpy as np

from assets.irregular_bodies_qa import BODIES, field
from engine.studio import render


class IrregularBodiesQA(unittest.TestCase):
    def test_portraits_are_deterministic_and_keep_safe_margins(self):
        images = []
        for key in BODIES:
            im = np.asarray(render(key, (384, 216)))
            self.assertEqual(im.shape, (216, 384, 3))
            np.testing.assert_array_equal(im, np.asarray(render(key, (384, 216), time=.9)))
            self.assertGreater(im[:160].std(), 12)
            self.assertTrue(np.all(im[172:, :10] == [10, 17, 27]))
            self.assertTrue(np.all(im[172:, -10:] == [10, 17, 27]))
            images.append(im[:160].astype(float))
        for i, first in enumerate(images):
            for second in images[i+1:]:
                self.assertGreater(np.abs(first-second).mean(), 1.25)

    def test_right_hemisphere_and_occator_spot_read(self):
        x=np.array([[-.51,.51]])
        y=np.zeros_like(x)
        _,surf=field('PL035',x,y,np.hypot(x,y))
        self.assertGreater(surf[0,1].mean(),2*surf[0,0].mean())
        x=np.array([[-.22,-.22]])
        y=np.array([[.07,.14]])
        _,surf=field('PL036',x,y,np.hypot(x,y))
        self.assertGreater(surf[0,0].mean(),surf[0,1].mean()+55)
