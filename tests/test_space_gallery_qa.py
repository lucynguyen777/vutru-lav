import unittest

import numpy as np
from assets.space_gallery_qa import comet, INFO
from engine.studio import render


class SpaceGalleryQA(unittest.TestCase):
    def test_each_plate_is_repeatable_and_has_safe_footer(self):
        keys=list(INFO)
        imgs=[]
        for key in keys:
            a=np.asarray(render(key,(384,216)))
            self.assertEqual(a.shape,(216,384,3))
            np.testing.assert_array_equal(a,np.asarray(render(key,(384,216),time=.8)))
            self.assertTrue(np.all(a[178:,:10]==[10,17,27]))
            self.assertTrue(np.all(a[178:,-10:]==[10,17,27]))
            self.assertGreater(a[:172].std(),10,key)
            imgs.append(a[:172].astype(float))
        for i,first in enumerate(imgs):
            for second in imgs[i+1:]:
                self.assertGreater(np.abs(first-second).mean(),1.5)

    def test_comet_lobes_join_at_neck(self):
        u=np.array([[-.156,.050,.193,.48]])
        v=np.array([[.024,-.019,-.083,-.083]])
        d,z=comet(u,v,np.zeros_like(u))
        self.assertTrue(np.all(d[0,:3]<0))
        self.assertGreater(d[0,3],0)
        self.assertEqual(z[0,3],0)
