import unittest

import numpy as np

from assets.lensing_qa import LABELS, comparison_panels, lens_coordinates
from engine.studio import render


class LensingQA(unittest.TestCase):
    def test_inverse_path_is_identity_without_lens_and_finite(self):
        x=np.linspace(-1.,1.,31)
        y=x[::-1]
        xx,yy=lens_coordinates(x,y,.0)
        np.testing.assert_array_equal(xx,x)
        np.testing.assert_array_equal(yy,y)
        distorted=np.array(lens_coordinates(x,y,.54))
        self.assertTrue(np.all(np.isfinite(distorted)))
        self.assertGreater(np.abs(distorted - [x,y]).sum(), 2.)

    def test_public_labels_and_distinct_graphics(self):
        frames=[]
        for key in LABELS:
            with self.subTest(key=key):
                img=render(key,(1280,720))
                self.assertEqual(img.size,(1280,720))
                a=np.asarray(img)
                self.assertGreater(np.count_nonzero(a[:570,:,:]>120),800)
                frames.append(a[:570,:,:].tobytes())
        self.assertEqual(len(set(frames)),len(LABELS))

    def test_camera_keeps_left_view_and_changes_right_view(self):
        a,b=comparison_panels((560,380),0.)
        c,d=comparison_panels((560,380),1.)
        self.assertEqual(a.tobytes(),c.tobytes())
        self.assertNotEqual(b.tobytes(),d.tobytes())
        self.assertNotEqual(a.tobytes(),b.tobytes())
