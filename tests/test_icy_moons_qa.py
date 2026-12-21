import unittest

import numpy as np

from assets.icy_moons_qa import MOONS, field
from engine.studio import render


class IcyMoonPortraitQA(unittest.TestCase):
    def test_portrait_dispatch_and_capture_area(self):
        pics=[]
        for k in MOONS:
            im=np.asarray(render(k,(384,216)))
            self.assertEqual(im.shape,(216,384,3))
            np.testing.assert_array_equal(im,np.asarray(render(k,(384,216),time=.8)))
            self.assertGreater(im[:158].std(),14)
            self.assertTrue(np.all(im[176:,:9]==[10,17,27]))
            self.assertTrue(np.all(im[176:,-9:]==[10,17,27]))
            pics.append(im[:158].astype(float))
        for i,a in enumerate(pics):
            for b in pics[i+1:]:
                self.assertGreater(np.abs(a-b).mean(),1.4)

    def test_mimas_basin_has_local_center_peak(self):
        x=np.array([[-.34,-.25,-.16]])
        y=np.array([[.03,.03,.03]])
        h,_=field('PL030',x,y)
        self.assertGreater(h[0,0],h[0,1]+.025)
