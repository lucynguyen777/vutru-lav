import unittest
import numpy as np
from engine.studio import render
from pipeline.studio import fingerprint
from assets.vt41_43_qa import NOTES, asset_image

class VT4143Tests(unittest.TestCase):
    def test_five_integrated_previews(self):
        for key in NOTES:
            with self.subTest(key=key):
                im=render(key,(1280,720),.43)
                self.assertEqual((im.mode,im.size),('RGB',(1280,720)))
                self.assertGreater(np.asarray(im).std(),10)
                self.assertEqual(im.tobytes(),asset_image(key,(1280,720),.43).tobytes())

    def test_moving_preview_and_determinism(self):
        for key in ('FX003','AST020'):
            a=render(key,(448,252),.1).tobytes()
            self.assertEqual(a,render(key,(448,252),.1).tobytes())
            self.assertNotEqual(a,render(key,(448,252),.9).tobytes())

    def test_fingerprints_and_unknown_asset(self):
        self.assertEqual(len({fingerprint(key) for key in NOTES}),len(NOTES))
        with self.assertRaises(ValueError):
            asset_image('bad',(448,252))
