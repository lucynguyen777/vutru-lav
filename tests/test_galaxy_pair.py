import unittest
import numpy as np
from engine.camera import pose
from engine.studio import render, NAMES
from assets.galaxy_pair import LABELS, orbit_cloud


class GalaxyPairTests(unittest.TestCase):
    def test_models_are_unique_and_nonblank(self):
        checks = []
        for key in LABELS:
            self.assertIn(key,NAMES)
            im=render(key,(640,360),.4)
            arr=np.asarray(im)[:292]
            self.assertGreater(arr.std(),10)
            checks.append(arr.tobytes())
        self.assertEqual(len(set(checks)),5)

    def test_geometry_and_fixed_fov(self):
        cloud=orbit_cloud()
        self.assertEqual(cloud.shape,(2920,3))
        self.assertTrue(np.isfinite(cloud).all())
        self.assertEqual(len({pose(11,t).fov for t in (0,.5,1)}),1)
        self.assertGreater(pose(11,1).eye[1]-pose(11,0).eye[1],1)
        self.assertNotEqual(render('CAM011',(640,360),0).tobytes(),
                            render('CAM011',(640,360),1).tobytes())
