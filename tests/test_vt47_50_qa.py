import unittest
import numpy as np
from engine.studio import render
from pipeline.studio import fingerprint
from assets.vt47_50_qa import TITLES, preview

class LateAstronomyTests(unittest.TestCase):
    def test_five_renderer_routes(self):
        for key in TITLES:
            with self.subTest(key=key):
                im=render(key,(1280,720),.5)
                self.assertEqual((im.size,im.mode),((1280,720),'RGB'))
                self.assertGreater(np.asarray(im).std(),10)
                self.assertEqual(im.tobytes(),preview(key,(1280,720)).tobytes())

    def test_layout_variants_are_distinct(self):
        for a,b in (('AST002','SC060'),('AST012','SC010')):
            x=np.asarray(render(a)); y=np.asarray(render(b))
            self.assertGreater(np.count_nonzero(x!=y),15000)

    def test_cache_versions_and_invalid_id(self):
        self.assertEqual(len({fingerprint(key) for key in TITLES}),5)
        with self.assertRaises(ValueError):
            preview('unknown',(448,252))
