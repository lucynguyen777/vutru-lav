import unittest
from math import atan2,cos,sin,tau
from engine.camera import pose
from engine.studio import render
from assets.trappist_qa import orbital_angle, LABELS, DISTANCES, PERIODS

class TrappistQATests(unittest.TestCase):
    def test_periods_and_scale_data(self):
        for i,p in enumerate(PERIODS):
            delta=orbital_angle(i,p)-orbital_angle(i,0)
            self.assertAlmostEqual(atan2(sin(delta),cos(delta)),0,places=11)
        self.assertEqual(list(DISTANCES),sorted(DISTANCES))
        self.assertAlmostEqual(orbital_angle(0,PERIODS[0]/8)-orbital_angle(0,0),tau/8)

    def test_top_view_and_distinct_assets(self):
        self.assertEqual(pose(21,0).up,(0,0,-1))
        self.assertLess(pose(21,1).eye[1],pose(21,0).eye[1])
        imgs={render(k,(448,252)).tobytes() for k in LABELS}
        self.assertEqual(len(imgs),len(LABELS))
        self.assertNotEqual(render('CAM021',(448,252),0).tobytes(),
                            render('CAM021',(448,252),1).tobytes())
