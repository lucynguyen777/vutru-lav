import unittest

import numpy as np

from assets.stellar_hole_qa import OUTER
from engine.camera import pose, camera_image
from engine.canvas import Stage
from engine.studio import render


class StellarHoleQA(unittest.TestCase):
    def test_entire_disk_in_camera_frustum(self):
        angles=np.linspace(0,2*np.pi,48)
        original=pose(16,0)
        for t in np.linspace(0,1,33):
            p=pose(16,t)
            self.assertEqual(p.fov,original.fov)
            self.assertGreater(np.hypot(p.eye[0],p.eye[2]),OUTER+2)
            stage=Stage((320,180),eye=p.eye,target=p.target,fov=p.fov,
                        near=p.near,far=p.far,backdrop='lab')
            for a in angles:
                x,y,d=stage.project((OUTER*np.cos(a),0.,OUTER*np.sin(a)))
                self.assertTrue(10<x<310)
                self.assertTrue(7<y<144)
                self.assertTrue(p.near<d<p.far)

    def test_render_sizes_motion_and_determinism(self):
        a=render('AST028',(1280,720),.4)
        self.assertEqual(a.size,(1280,720))
        self.assertEqual(a.tobytes(),render('AST028',(1280,720),.4).tobytes())
        self.assertGreater(np.asarray(a)[160:450,375:910,0].max(),150)
        a,b=(np.asarray(camera_image(16,t,(448,252))).astype(float) for t in (0.,.5))
        self.assertGreater(np.abs(a-b).mean(),3.)
