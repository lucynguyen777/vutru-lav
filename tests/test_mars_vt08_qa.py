import unittest
from hashlib import sha256

import numpy as np

from assets.mars_vt08_qa import LABELS, _crater_surface
from engine.camera import pose, camera_stage
from engine.studio import render
from pipeline.studio import fingerprint
from scenes.sets import stage_for, draw_set


class MarsVT08QA(unittest.TestCase):
    def test_720p_reproducible_and_distinct(self):
        hashes=set()
        for name in LABELS:
            im=render(name,(1280,720),.4)
            self.assertEqual(im.mode,'RGB')
            self.assertEqual(im.size,(1280,720))
            values=np.asarray(im)[:585:4,::4]
            self.assertGreater(len(np.unique(values.reshape(-1,3),axis=0)),200)
            self.assertEqual(im.tobytes(),render(name,(1280,720),.4).tobytes())
            hashes.add(sha256(im.tobytes()).hexdigest())
            self.assertEqual(len(fingerprint(name)),64)
        self.assertEqual(len(hashes),4)

    def test_camera_remains_outside_single_mars_mesh(self):
        poses=[pose(18,t) for t in np.linspace(0,1,61)]
        eyes=np.asarray([x.eye for x in poses])
        norm=np.linalg.norm(eyes,axis=1)
        self.assertTrue(np.all(np.diff(norm)>0))
        self.assertTrue(np.all(norm>3))
        self.assertTrue(np.all(np.linalg.norm(np.diff(eyes,axis=0),axis=1)<.64))
        self.assertTrue(all(p.fov==36 for p in poses))
        self.assertTrue(np.all(np.isfinite(eyes)))
        for p in poses:
            forward=np.asarray(p.target)-p.eye
            self.assertAlmostEqual(np.dot(forward,p.up),0,places=8)
        im=[np.asarray(camera_stage(18,t,(448,252)).image) for t in (0.,.5,1.)]
        self.assertTrue(all(np.mean(np.abs(x.astype(float)-y))>4 for x,y in zip(im,im[1:])))

    def test_level_bowl_and_rim_and_view_change(self):
        center,_=_crater_surface(0,0)
        rim,_=_crater_surface(1.,0)
        plain,_=_crater_surface(1.67,0)
        self.assertLess(center,plain)
        self.assertGreater(rim,plain)
        a=draw_set(stage_for(21,(448,252),.4),21).image
        b=draw_set(stage_for(21,(448,252),.4,eye=(3.,2.,6.),target=(0.,0.,-3.)),21).image
        self.assertNotEqual(a.tobytes(),b.tobytes())
