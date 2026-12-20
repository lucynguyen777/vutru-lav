import unittest
from hashlib import sha256

import numpy as np
from PIL import Image

from assets.graphics import Board,diagram
from assets.transit_vt25_qa import LABELS, B, LIMB, OUTER_CONTACT, INNER_CONTACT, P, flux_model
from engine.canvas import Stage, Prop
from engine.studio import draw_asset, render
from pipeline.studio import fingerprint


class CivilTransitQA(unittest.TestCase):
    def test_curve_normalization_geometry_and_symmetry(self):
        t=np.linspace(0,4.2,210)
        y=flux_model(t)
        self.assertTrue(np.allclose(y,flux_model(-t),atol=1e-12))
        self.assertTrue(np.all(y<=1) and np.all(y>0))
        self.assertTrue(np.all(np.diff(y)>-.00001))
        self.assertAlmostEqual(float(flux_model(0,k=P,b=0,limb=0)),1-P*P,delta=.00025)
        self.assertAlmostEqual(float(flux_model(0)),.9821,delta=.0002)
        self.assertGreater(OUTER_CONTACT,INNER_CONTACT)
        self.assertAlmostEqual(float(flux_model(OUTER_CONTACT+.08)),1.,places=10)
        self.assertLess(float(flux_model(OUTER_CONTACT-.15)),.999)
        self.assertEqual(float(flux_model(0,k=0)),1.)

    def test_720_plots_and_model_deterministic_distinct(self):
        hashes=set()
        for k in LABELS:
            with self.subTest(key=k):
                x=render(k,(1280,720),.5)
                self.assertEqual(x.size,(1280,720))
                self.assertEqual(x.mode,'RGB')
                self.assertEqual(x.tobytes(),render(k,(1280,720),.5).tobytes())
                hashes.add(sha256(x.tobytes()).hexdigest())
                self.assertGreater(np.std(np.asarray(x)[48:555:4,::4]),10)
                self.assertEqual(len(fingerprint(k)),64)
        self.assertEqual(len(hashes),3)

    def test_transit_scene_moves_and_embed_is_clipped(self):
        imgs=[np.asarray(render('SC086',(640,360),t),np.int16) for t in (.0,.5,1.)]
        for photos in zip(imgs,imgs[1:]):
            a,z=photos
            delta=abs(a-z)
            self.assertGreater(np.count_nonzero(delta[86:245,40:295]>22),100)
            self.assertGreater(np.count_nonzero(delta[89:260,324:606]>22),100)
        p=Stage((448,252),seed=2509,backdrop='lab',time=.4)
        clean=p.image.tobytes()
        draw_asset(Prop(p),'EQ',14)
        self.assertGreater(len(p.queue),300)
        self.assertNotEqual(p.finish().tobytes(),clean)
        im=Image.new('RGB',(460,270),(10,17,27))
        before=np.asarray(im).copy()
        diagram(Board(im,(62,31,330,190)),9)
        after=np.asarray(im)
        self.assertTrue(np.array_equal(after[:30],before[:30]))
        self.assertTrue(np.array_equal(after[:,392:],before[:,392:]))
        self.assertGreater(np.count_nonzero(after!=before),4000)
