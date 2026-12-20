import unittest
from hashlib import sha256
from math import atan2, pi

import numpy as np
from PIL import Image

from assets.graphics import Board, diagram
from assets.snowball_vt26_qa import LABELS, SOURCES, chill_field, flake_segments
from engine.canvas import Stage, Prop
from engine.studio import render, draw_asset
from pipeline.studio import fingerprint
from scenes.sets import draw_set, stage_for


class SnowballVisualQA(unittest.TestCase):
    def test_all_are_distinct_deterministic_720(self):
        hashes=set()
        for key in LABELS:
            im=render(key,(1280,720),.4)
            self.assertEqual((im.mode,im.size),('RGB',(1280,720)))
            self.assertEqual(im.tobytes(),render(key,(1280,720),.4).tobytes())
            hashes.add(sha256(im.tobytes()).hexdigest())
            self.assertGreater(np.std(np.asarray(im)[40:585:5,::5]),12.)
            self.assertEqual(len(fingerprint(key)),64)
        self.assertEqual(len(hashes),4)
        self.assertEqual(set(LABELS),set(SOURCES))

    def test_sixfold_growth_geometry(self):
        extent=[]
        counts=[]
        for t in (0.,.21,.48,.71,1.):
            segments=flake_segments(t)
            primary=[b-a for a,b,kind in segments if kind=='trunk']
            self.assertEqual(len(primary),6)
            radii=np.linalg.norm(primary,axis=1)
            self.assertTrue(np.allclose(radii,radii[0]))
            angles=np.unwrap(np.asarray([atan2(q[2],q[0]) for q in primary]))
            self.assertTrue(np.allclose(np.diff(angles),pi/3))
            extent.append(radii[0]); counts.append(len(segments))
        self.assertTrue(np.all(np.diff(extent)>0))
        self.assertTrue(np.all(np.diff(counts)>=0))

    def test_dimensionless_heat_scene_camera_and_routes(self):
        samples=chill_field(np.array([90,45,0,-45,-90])[:,None],np.array([0,.53,1.]))
        self.assertTrue(np.all((0<=samples)&(samples<=1)))
        self.assertTrue(np.allclose(samples,samples[::-1,:]))
        self.assertTrue(np.all(samples[:,1]>samples[:,0]))
        self.assertTrue(np.all(samples[:,1]>samples[:,2]))
        self.assertGreater(samples[0,0],samples[2,0])
        default=draw_set(stage_for(31,(448,252),.4),31).image
        alt=draw_set(stage_for(31,(448,252),.4,eye=(.61,.52,8.2),target=(.16,.04,0)),31).image
        self.assertNotEqual(default.tobytes(),alt.tobytes())
        for category,i in (('FX',16),('GEO',31)):
            q=Stage((448,252),seed=2600,backdrop='lab',time=.5)
            before=q.image.tobytes()
            draw_asset(Prop(q),category,i)
            self.assertGreater(len(q.queue),5)
            self.assertNotEqual(q.finish().tobytes(),before)
        image=Image.new('RGB',(450,240),(10,16,24))
        stock=np.asarray(image).copy()
        diagram(Board(image,(60,27,320,180)),27)
        changed=np.asarray(image)
        self.assertTrue(np.array_equal(stock[:27],changed[:27]))
        self.assertTrue(np.array_equal(stock[:,380:],changed[:,380:]))
        self.assertGreater(np.count_nonzero(stock!=changed),5000)
