import unittest
from unittest.mock import Mock
import numpy as np
from assets.observatory_vt27_30 import LABELS, probability, draw_ligo
from engine.camera import pose
from engine.studio import render

class ObserverProof(unittest.TestCase):
    def test_curves_normalized(self):
        x=np.linspace(-12,12,20001)
        for mu,sigma in ((-.72,.88),(.86,1.17)):
            y=probability(x,mu,sigma)
            self.assertAlmostEqual(float(np.sum(y)*(x[1]-x[0])),1,places=6)
            self.assertLess(abs(x[int(np.argmax(y))]-mu),.002)

    def test_fixed_position_yaw_and_arm_orthogonality(self):
        first,last=pose(25,0),pose(25,1)
        self.assertEqual(first.eye,last.eye)
        self.assertEqual(first.fov,last.fov)
        self.assertGreater(last.target[0]-first.target[0],1.6)
        d=Mock()
        draw_ligo(d)
        arm_a,arm_b=[np.diff(call.args[0][-2:],axis=0)[0] for call in d.line.call_args_list[:2]]
        self.assertAlmostEqual(float(np.dot(arm_a,arm_b)),0,places=8)

    def test_routes_differ_and_show_content(self):
        imgs=[]
        for k in LABELS:
            a=np.asarray(render(k,(640,360)))[:290]
            self.assertGreater(a.std(),13,k)
            imgs.append(a.tobytes())
        self.assertEqual(len(imgs),len(set(imgs)))
