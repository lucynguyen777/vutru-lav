import unittest
from unittest.mock import Mock
import numpy as np
from engine.studio import render
from assets.exhibit_vt16_22 import LABELS, skull

class ExhibitProof(unittest.TestCase):
    def test_hd_views_are_distinct_and_legible(self):
        arr=[np.asarray(render(k,(1280,720)))[:575] for k in LABELS]
        self.assertEqual(len({x.tobytes() for x in arr}),len(LABELS))
        self.assertTrue(all(x.std()>16 for x in arr))

    def test_paleo_skull_and_shell_have_finite_geometry(self):
        dummy=Mock()
        skull(dummy,True)
        self.assertGreater(dummy.poly.call_count,450)
        self.assertEqual(dummy.dot.call_count,2)
        for call in dummy.poly.call_args_list:
            self.assertEqual(np.asarray(call.args[0]).shape[1],3)
            self.assertTrue(np.isfinite(call.args[0]).all())

    def test_tilt_not_a_vertical_truck(self):
        from engine.camera import pose
        a,b=pose(26,0),pose(26,1)
        self.assertEqual(a.eye,b.eye)
        self.assertEqual(a.fov,b.fov)
        self.assertGreater(b.target[1]-a.target[1],.7)
        self.assertNotEqual(render('CAM026',(448,252),0).tobytes(),render('CAM026',(448,252),1).tobytes())
