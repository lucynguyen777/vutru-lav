import unittest

import numpy as np

from assets.neutron_vt24_qa import LABELS, field_line
from engine.camera import pose, camera_image
from engine.studio import render


class NeutronVT24QA(unittest.TestCase):
    def test_all_native_720p_assets_are_distinct(self):
        imgs=[]
        for key in LABELS:
            with self.subTest(key=key):
                image=render(key,(1280,720),.52)
                self.assertEqual(image.size,(1280,720))
                data=np.asarray(image)[:570,:,:]
                self.assertGreater(np.count_nonzero(data[:,:,2]>90),1100)
                imgs.append(data.tobytes())
        self.assertEqual(len(set(imgs)),len(LABELS))

    def test_polar_path_real_constant_radius_and_look(self):
        frames=[]
        for t in np.linspace(0,1,33):
            p=pose(12,float(t))
            self.assertAlmostEqual(np.linalg.norm(p.eye),8.45)
            self.assertEqual(p.fov,43.)
            self.assertEqual(p.up,(1.,0.,0.))
            self.assertEqual(p.target,(0.,0.,0.))
            frames.append(np.array(p.eye))
        self.assertAlmostEqual(frames[0][0],0.)
        self.assertLess(frames[-1][2],-7.)
        self.assertGreater(max(q[1] for q in frames),8.4)
        self.assertNotEqual(camera_image(12,0,(640,360)).tobytes(),camera_image(12,.5,(640,360)).tobytes())

    def test_field_endpoints_and_rotation(self):
        for shell in (1.03,1.32,1.66,2.03):
            line=field_line(shell,.2)
            self.assertTrue(np.all(np.isfinite(line)))
            radius=np.linalg.norm(line,axis=1)
            self.assertAlmostEqual(radius[0],.62)
            self.assertAlmostEqual(radius[-1],.62)
            self.assertAlmostEqual(radius.max(),shell)
        self.assertNotEqual(render('SC013',(640,360),.18).tobytes(),
                            render('SC013',(640,360),.61).tobytes())
