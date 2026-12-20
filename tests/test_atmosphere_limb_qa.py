import unittest
import numpy as np
from engine.studio import render

class LimbQA(unittest.TestCase):
    def test_lighting_and_rim(self):
        a=np.asarray(render('FX007',(448,252))).astype(float)
        self.assertGreater(a[100,145,0],a[100,265,0]+20)
        self.assertGreater(a[100,116,2],a[100,80,2]+10)
