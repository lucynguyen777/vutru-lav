import unittest
import numpy as np
from engine.studio import render
from assets.astro_backlog_qa import binary_positions,scene,NOTES,COLORS

class AstroBacklogTests(unittest.TestCase):
    def test_earth_layers_are_ordered_and_visible(self):
        im=scene(46,(1280,720))
        for offset,c in zip((225,161,110,0),COLORS):
            self.assertEqual(im.getpixel((461-offset,298)),c)

    def test_opposite_orbits_about_fixed_mass_center(self):
        for angle in (0,.24,1.2,5.1,6.1):
            a,b=(np.array(p) for p in binary_positions(angle))
            np.testing.assert_allclose(a+.58*b,0,atol=1e-10)
            self.assertLess(np.linalg.norm(a),np.linalg.norm(b))

    def test_all_distinct_deterministic_720p(self):
        frames=[]
        for n in NOTES:
            key=f'SC{n:03}'
            a=render(key,(1280,720),0)
            self.assertEqual((a.size,a.mode),((1280,720),'RGB'))
            self.assertEqual(a.tobytes(),render(key,(1280,720),1).tobytes())
            frames.append(a.tobytes())
        self.assertEqual(len(set(frames)),5)
