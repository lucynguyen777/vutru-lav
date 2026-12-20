import unittest
import numpy as np
from assets.vt45_46_qa import TITLES, chimney
from engine.studio import render
from pipeline.studio import fingerprint

class VentReviewTests(unittest.TestCase):
    def test_assets(self):
        for k in TITLES:
            im=render(k,(1280,720),.52)
            self.assertEqual((im.size,im.mode),((1280,720),'RGB'))
            self.assertGreater(float(np.asarray(im).std()),9.)
        self.assertEqual(len({fingerprint(k) for k in TITLES}),5)

    def test_vent_has_transparent_outside_and_solid_wall(self):
        im=chimney(120,234,12)
        self.assertEqual(im.getpixel((0,0))[3],0)
        self.assertEqual(im.getpixel((60,120))[3],255)

    def test_plume_changes_and_title_does_not(self):
        a=np.array(render('FX015',(1280,720),.08))
        b=np.array(render('FX015',(1280,720),.92))
        self.assertTrue(np.array_equal(a[:130],b[:130]))
        self.assertGreater(np.count_nonzero(a!=b),200)
        self.assertTrue(np.array_equal(a,np.array(render('FX015',(1280,720),.08))))
