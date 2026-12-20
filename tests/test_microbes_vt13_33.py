import unittest
import numpy as np
from engine.camera import pose
from engine.studio import render, SCIENCE_LABELS
from assets.microbes_vt13_33 import LABELS

class MicrobialAssets(unittest.TestCase):
    def test_six_routes_return_distinct_rendered_content(self):
        pictures=[]
        for key in LABELS:
            im=render(key,(448,252))
            self.assertEqual(im.size,(448,252))
            self.assertEqual(im.mode,'RGB')
            a=np.asarray(im)[:200]
            self.assertGreater(a.std(),12)
            self.assertTrue(SCIENCE_LABELS[key])
            pictures.append(a.tobytes())
        self.assertEqual(len(set(pictures)),len(LABELS))

    def test_macro_moves_in_world_at_fixed_field(self):
        poses=[pose(5,t) for t in np.linspace(0,1,11)]
        self.assertEqual(len({p.fov for p in poses}),1)
        self.assertGreater(np.linalg.norm(np.asarray(poses[-1].eye)-poses[0].eye),.8)
        self.assertTrue(all(poses[i].eye[2]>poses[i+1].eye[2] for i in range(10)))
        a,b,c=[np.asarray(render('CAM005',(448,252),t),dtype=np.int16) for t in (0,.5,1)]
        self.assertGreater(np.abs(a-b).mean(),4)
        self.assertGreater(np.abs(b-c).mean(),4)

if __name__=='__main__': unittest.main()
