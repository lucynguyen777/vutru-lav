import unittest
import numpy as np
from engine.studio import render
from pipeline.upgrade_queue import queue


class UpgradeEvidenceTests(unittest.TestCase):
    def test_inventory_retained(self):
        rows=queue()
        self.assertEqual(len(rows),410)
        reviewed=[r for r in rows if r['verified_target']]
        self.assertTrue(all(r['evidence'] and r['review_score']>=5 for r in reviewed))

    def test_projection_changes_real_framing(self):
        a=np.asarray(render('CAM010',(640,360),0),dtype=np.float32)
        b=np.asarray(render('CAM010',(640,360),1),dtype=np.float32)
        self.assertGreater(np.abs(a[:290]-b[:290]).mean(),1.0)

    def test_scene_labels_and_silhouettes_720(self):
        for n in ('SC057','EQ009','GFX003'):
            with self.subTest(asset=n):
                a=np.asarray(render(n,(640,360),.4))
                self.assertEqual(a.shape,(360,640,3))
                self.assertGreater(a[:283].std(),10)


if __name__=='__main__':
    unittest.main()
