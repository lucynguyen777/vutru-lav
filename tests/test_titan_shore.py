import unittest
import numpy as np
from engine.studio import render

class TitanShoreTests(unittest.TestCase):
    def test_rain_moves_without_flashing_background(self):
        size=(640,360)
        a=np.array(render('FX012',size,0)).astype(float)
        b=np.array(render('FX012',size,.4)).astype(float)
        self.assertTrue(np.array_equal(a[:75],b[:75]))
        delta=np.abs(a-b)
        self.assertGreater(np.count_nonzero(delta),900)
        self.assertLess(delta.mean(),2.)
        c=np.array(render('SC019',size,.4)).astype(float)
        self.assertGreater(np.abs(c-a).mean(),4.)
