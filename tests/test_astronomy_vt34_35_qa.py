import unittest
from hashlib import sha256

import numpy as np

from assets.astronomy_vt34_35_qa import LABELS, SOURCES, PROXIMA_PERIOD, PROXIMA_DISTANCE, _spectrum
from engine.canvas import Stage, Prop
from engine.studio import draw_asset, render
from pipeline.studio import fingerprint
from scenes.sets import draw_set, stage_for


class AstronomyVisualQA(unittest.TestCase):
    def test_720p_frames_repeat_exactly_and_differ_by_id(self):
        hashes=set()
        for key in LABELS:
            im=render(key,(1280,720),.4)
            self.assertEqual((im.mode,im.size),('RGB',(1280,720)))
            self.assertEqual(im.tobytes(),render(key,(1280,720),.4).tobytes())
            hashes.add(sha256(im.tobytes()).hexdigest())
            self.assertGreater(np.std(np.asarray(im)[36:577:4,::4]),15.)
            self.assertEqual(len(fingerprint(key)),64)
        self.assertEqual(len(hashes),5)
        self.assertEqual(set(LABELS),set(SOURCES))

    def test_synthetic_comparison_is_deliberate_and_not_a_detection(self):
        a,b=_spectrum(0),_spectrum(1)
        self.assertEqual(a.shape,b.shape)
        self.assertTrue(np.all((a>=0)&(a<=1)))
        self.assertTrue(np.all((b>=0)&(b<=1)))
        self.assertGreater(np.mean(abs(a-b)),.02)
        traces=np.abs(np.argmax(a,axis=1)-np.argmax(b,axis=1))
        self.assertLess(np.median(traces),3.)
        self.assertEqual((PROXIMA_PERIOD,PROXIMA_DISTANCE),(11.2,.04856))
        self.assertIn('Chưa phát hiện',LABELS['PL024'])
        self.assertIn('đã phát hiện',LABELS['PL023'])

    def test_reusable_models_and_cloud_camera_routes(self):
        for group,n in (('PL',23),('PL',24),('EQ',12)):
            stage=Stage((448,252),seed=3512,backdrop='space',time=.4)
            before=stage.image.tobytes()
            draw_asset(Prop(stage),group,n)
            self.assertTrue(stage.queue)
            self.assertNotEqual(before,stage.finish().tobytes())
        a=render('SC067',(448,252),.1)
        b=render('SC067',(448,252),.9)
        self.assertNotEqual(a.tobytes(),b.tobytes())
        sc=draw_set(stage_for(67,(448,252),.1,eye=(-.33,.99,7.51),target=(.12,.10,0)),67)
        self.assertNotEqual(a.tobytes(),sc.image.tobytes())
