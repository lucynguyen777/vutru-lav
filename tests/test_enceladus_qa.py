import hashlib
import unittest

import numpy as np

from assets.enceladus_qa import LABELS, SOURCES, _anchors
from engine.canvas import Prop, Stage
from engine.studio import draw_asset, render
from pipeline.inventory import inventory
from pipeline.studio import fingerprint
from scenes.sets import draw_set, stage_for


class EnceladusTests(unittest.TestCase):
    def test_asset_ids_and_fingerprints(self):
        keys={'PL011','SC018','FX009','GEO005'}
        self.assertEqual(set(LABELS),keys)
        self.assertTrue(keys <= set(inventory()))
        self.assertEqual(len({fingerprint(k) for k in keys}),4)
        self.assertTrue(all(u.startswith('https://science.nasa.gov/') for u in SOURCES))

    def test_visual_720p_is_deterministic_and_distinct(self):
        hashes=set()
        for key in LABELS:
            with self.subTest(key=key):
                im=render(key,(1280,720),.4)
                self.assertEqual(im.size,(1280,720))
                self.assertEqual(im.mode,'RGB')
                self.assertEqual(im.tobytes(),render(key,(1280,720),.4).tobytes())
                hashes.add(hashlib.sha256(im.tobytes()).digest())
                imarr=np.asarray(im)[:590:3,::3]
                self.assertGreater(imarr.std(),8.)
                self.assertGreater(len(np.unique(imarr.reshape(-1,3),axis=0)),225)
        self.assertEqual(len(hashes),4)

    def test_visible_anchors_and_advancing_ice_particles(self):
        pts=list(_anchors(270,135,100,1.37,1.13,.4))
        self.assertGreaterEqual(len(pts),6)
        self.assertTrue(all(.01<dep<1 and np.linalg.norm(pos-(270,135))<=100.000001
                            for pos,_,dep in pts))
        for key in ('FX009','SC018','GEO005','PL011'):
            with self.subTest(key=key):
                early=np.asarray(render(key,(448,252),.05))
                late=np.asarray(render(key,(448,252),.85))
                main=early[:200].astype(np.int16)-late[:200].astype(np.int16)
                self.assertGreater(np.count_nonzero(abs(main)>2),75)

    def test_alternate_camera_and_reusable_models(self):
        default=draw_set(stage_for(18,(448,252),.4),18).image
        alt=draw_set(stage_for(18,(448,252),.4,eye=(.8,1.2,9.5),fov=34),18).image
        self.assertNotEqual(default.tobytes(),alt.tobytes())
        for group,number in (('PL',11),('FX',9),('GEO',5)):
            stage=Stage((448,252),seed=809,backdrop='space',time=.4)
            before=stage.image.tobytes()
            draw_asset(Prop(stage),group,number)
            self.assertGreater(len(stage.queue),0)
            self.assertNotEqual(before,stage.finish().tobytes())
