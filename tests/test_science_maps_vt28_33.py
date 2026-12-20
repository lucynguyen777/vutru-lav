import hashlib
import unittest
import numpy as np
from engine.studio import render
from assets.science_maps_vt28_33 import BUILDERS, LABELS, TREE_EDGES, TREE_ROOT
from pipeline.studio import fingerprint

class ScienceMapQA(unittest.TestCase):
    def test_render_routes_deterministic_and_distinct(self):
        seen=set()
        for key in BUILDERS:
            with self.subTest(asset=key):
                a=render(key,(640,360))
                b=render(key,(640,360))
                self.assertEqual(a.size,(640,360))
                self.assertEqual(a.tobytes(),b.tobytes())
                self.assertGreater(np.asarray(a)[:294].std(),20)
                seen.add(hashlib.sha256(a.tobytes()).hexdigest())
                self.assertEqual(len(fingerprint(key)),64)
        self.assertEqual(len(seen),len(BUILDERS))
        self.assertEqual(set(BUILDERS),set(LABELS))

    def test_tree_is_rooted_and_extant_tips_are_aligned(self):
        self.assertEqual(TREE_EDGES[0][1][0],TREE_ROOT)
        tips=[points[-1] for _,points in TREE_EDGES]
        self.assertEqual(sum(x==839 for x,y in tips),5)
        # Eukaryotic line begins at the end of an archaeal line.
        self.assertEqual(TREE_EDGES[-1][1][0],TREE_EDGES[-2][1][-1])
        self.assertIn(TREE_EDGES[-2][1][0],TREE_EDGES[-3][1])

    def test_diagram_content_stays_above_label(self):
        for key,build in BUILDERS.items():
            im=build().im
            arr=np.asarray(im)
            # Entire lowest band is reserved for the standard renderer label.
            self.assertLess(arr[590:].std(),12)

if __name__=='__main__':
    unittest.main()
