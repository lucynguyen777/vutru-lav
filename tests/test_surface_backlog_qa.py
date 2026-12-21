import unittest
import numpy as np
from engine.studio import render
from assets.surface_backlog_qa import relief


class SurfaceBacklogQA(unittest.TestCase):
    def test_deterministic_distinct_scenes(self):
        images = []
        for i in range(61,66):
            name=f'SC{i:03}'
            a=np.asarray(render(name,(288,162)))
            b=np.asarray(render(name,(288,162),.79))
            self.assertEqual(a.shape,(162,288,3))
            self.assertTrue(np.array_equal(a,b))
            self.assertGreater(a[:120].std(),9)
            images.append(a)
        for i,a in enumerate(images):
            for b in images[i+1:]:
                self.assertGreater(np.abs(a.astype(float)-b).mean(),8)

    def test_diagnostic_features(self):
        x,y=np.meshgrid(np.linspace(-1.3,1.3,210),np.linspace(-.7,.8,110))
        for i in (61,62,63,64,65):
            a,b,r=relief(i,x,y)
            self.assertTrue(np.isfinite(a).all())
            self.assertGreater(b.max(),.3)
            self.assertEqual(bool(r.max()>.5), i==62)
