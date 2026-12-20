import unittest

import numpy as np

from assets.sound import RATE, synthesize
from engine.camera import DURATION, pose
from engine.studio import render
from pipeline.inventory import inventory, workbook
from pipeline.report import usage


class FoundationTests(unittest.TestCase):
    def test_spec_and_priority(self):
        self.assertEqual(len(inventory()), 410)
        self.assertEqual(len(workbook()[1]), 50)
        self.assertIn('AST007',usage()[1]['VT01'])

    def test_primary_render_entry_points(self):
        for key in ('PL010','AST007','EQ003','BIO030','GEO004','GFX010','FX009','SC018','CAM024'):
            with self.subTest(key=key):
                im=render(key,(320,180),.3)
                self.assertEqual(im.size,(320,180))
                self.assertGreater(np.asarray(im).std(),7)

    def test_cameras(self):
        self.assertEqual(len(DURATION),30)
        for n in range(1,31):
            q=pose(n,.5)
            self.assertGreater(np.linalg.norm(np.array(q.eye)-q.target),q.near)
        self.assertEqual(pose(1,0),pose(1,1))
        self.assertNotEqual(pose(6,0),pose(6,1))
        self.assertNotEqual(render('CAM030',(320,180),0).tobytes(),render('CAM030',(320,180),1).tobytes())

    def test_sfx_not_silent_or_clipped(self):
        unique=set()
        for n in range(1,41):
            a=synthesize(n)
            self.assertEqual(a.shape[1],2)
            self.assertGreater(len(a),RATE//3)
            self.assertLess(np.max(abs(a)),32767)
            self.assertGreater(np.max(abs(a)),100)
            unique.add(a.tobytes())
        self.assertEqual(len(unique),40)
