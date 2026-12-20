import unittest
import numpy as np
from engine.camera import pose
from engine.studio import render
from assets.reference_views import halo_field


class ReferenceViewTests(unittest.TestCase):
    def test_locked_data_board(self):
        self.assertEqual(pose(28,0),pose(28,1))
        first=render('CAM028',(448,252),0)
        last=render('CAM028',(448,252),1)
        self.assertEqual(first.tobytes(),last.tobytes())
        self.assertGreater(np.array(first)[:150].std(),20)

    def test_illustrative_field(self):
        x=np.linspace(-1,1,101)
        f=halo_field(x,0,((0,0,.5,.3,1),))
        self.assertEqual(int(np.argmax(f)),50)
        self.assertTrue(np.isfinite(f).all())
        self.assertGreater(f[50]-f[0],.8)
        self.assertNotEqual(render('AST035',(448,252)).tobytes(),
                            render('GFX019',(448,252)).tobytes())
