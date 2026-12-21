import unittest
import numpy as np

from assets.compact_objects_qa import LABELS
from engine.studio import render


class CompactObjectsQA(unittest.TestCase):
    def test_unique_deterministic_assets_with_safe_caption(self):
        keys=list(LABELS)
        frames=[]
        for key in keys:
            img=np.asarray(render(key,(384,216)))
            np.testing.assert_array_equal(img,np.asarray(render(key,(384,216),time=.95)))
            self.assertEqual(img.shape,(216,384,3))
            self.assertTrue(np.all(img[180:,:11]==[10,17,27]))
            self.assertTrue(np.all(img[180:,-11:]==[10,17,27]))
            self.assertGreater(img[:172].std(),9,key)
            frames.append(img[:172].astype(np.float32))
        for i,a in enumerate(frames):
            for j,b in enumerate(frames[i+1:],i+1):
                self.assertGreater(np.abs(a-b).mean(),1.1,(keys[i],keys[j]))

    def test_shadow_separate_from_disk(self):
        img=np.asarray(render('AST029',(384,216)))
        self.assertLess(img[73,199].mean(),26)
        self.assertGreater(np.quantile(img[55:115,140:253].mean(axis=2),.92),44)
