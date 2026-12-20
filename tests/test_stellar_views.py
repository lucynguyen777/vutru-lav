import unittest
import numpy as np
from engine.studio import render
from assets.stellar_views import LABELS

class StellarViewsTests(unittest.TestCase):
    def test_illustrations_differ_and_have_visible_structure(self):
        signatures=set()
        for key in LABELS:
            a=np.asarray(render(key,(640,360)))[:284]
            self.assertGreater(a.std(),14,key)
            signatures.add(a.tobytes())
        self.assertEqual(len(signatures),len(LABELS))

    def test_active_region_contrast(self):
        a=np.asarray(render('AST001',(1280,720))).mean(axis=2)
        self.assertLess(a[251,597],a[251,562]-28)

    def test_evolution_scene_switches_distinct_epochs(self):
        self.assertEqual(len({render('SC011',(448,252),t).tobytes() for t in (0,.4,.85)}),3)

    def test_fixed_zoom_and_target_grows(self):
        from engine.camera import pose
        self.assertEqual(pose(17,0).fov,pose(17,1).fov)
        a=np.asarray(render('CAM017',(640,360),0))[:285]
        b=np.asarray(render('CAM017',(640,360),1))[:285]
        self.assertGreater(np.count_nonzero(b[:,:,0]>168),4*np.count_nonzero(a[:,:,0]>168))
