import unittest
from hashlib import sha256

import numpy as np

from assets.trappist_outer_qa import CONCEPTS, LABELS, SOURCES
from engine.canvas import Stage, Prop
from engine.studio import draw_asset, render
from pipeline.studio import fingerprint


class OuterTRAPPISTConceptTests(unittest.TestCase):
    def test_nasa_orbital_periods_and_sizes(self):
        self.assertEqual(tuple(x.tag for x in CONCEPTS.values()),tuple('defgh'))
        self.assertEqual(tuple(x.ordinal for x in CONCEPTS.values()),tuple(range(3,8)))
        self.assertEqual(tuple(x.days for x in CONCEPTS.values()),(4.,6.1,9.2,12.4,18.8))
        self.assertEqual(tuple(x.radius for x in CONCEPTS.values()),(.788,.920,1.045,1.129,.755))
        self.assertEqual(set(LABELS),set(SOURCES))
        self.assertTrue(all(ref.startswith('https://science.nasa.gov/exoplanet-catalog/') for ref in SOURCES.values()))
        self.assertTrue(all('giả lập' in label and 'sự sống' in label for label in LABELS.values()))

    def test_hd_repeatability_and_rendered_radius_ratios(self):
        hashes=set()
        w,h=1280,720
        bg=np.asarray(Stage((w,h),seed=2242,backdrop='space',time=.4).image)
        for n in CONCEPTS:
            with self.subTest(id=n):
                key=f'PL{n:03d}'
                im=render(key,(w,h),.4)
                self.assertEqual((im.mode,im.size),('RGB',(w,h)))
                self.assertEqual(im.tobytes(),render(key,(w,h),.4).tobytes())
                hashes.add(sha256(im.tobytes()).hexdigest())
                cold=np.asarray(im)
                center=round(h*.412)
                distinct=np.any(cold[center,:round(.49*w)]!=bg[center,:round(.49*w)],axis=-1)
                self.assertAlmostEqual(np.count_nonzero(distinct)/2,h*.265*CONCEPTS[n].radius,delta=1.2)
                self.assertGreater(np.std(cold[:566:4,::4]),9.)
                self.assertEqual(len(fingerprint(key)),64)
        self.assertEqual(len(hashes),5)

    def test_world_props_queue_and_motion(self):
        for n in CONCEPTS:
            stage=Stage((448,252),seed=83,backdrop='space',time=.4)
            before=stage.image.tobytes()
            draw_asset(Prop(stage), 'PL',n)
            self.assertGreater(len(stage.queue),0)
            self.assertNotEqual(stage.finish().tobytes(),before)
            a=render(f'PL{n:03}',(448,252),.0)
            b=render(f'PL{n:03}',(448,252),1.)
            self.assertNotEqual(a.tobytes(),b.tobytes())
