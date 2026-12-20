import unittest

import numpy as np

from assets.interstellar_vt37_qa import LABELS
from engine.studio import render


class InterstellarVT37QA(unittest.TestCase):
    def test_five_render_routes_and_native_proofs(self):
        frames=[]
        for key in LABELS:
            with self.subTest(key=key):
                img=render(key,(1280,720),.61)
                self.assertEqual(img.size,(1280,720))
                frame=np.asarray(img)[:581]
                self.assertGreater(np.count_nonzero(frame[:,:,2]>110),1100)
                frames.append(frame.tobytes())
        self.assertEqual(len(set(frames)),5)

    def test_particle_motion_and_board_stability(self):
        for key in LABELS:
            with self.subTest(key=key):
                a=np.asarray(render(key,(640,360),.10))
                b=np.asarray(render(key,(640,360),.80))
                self.assertEqual(a.tobytes()==b.tobytes(),key in ('SC059','SC085'))
                self.assertTrue(np.array_equal(a[298:],b[298:]))
