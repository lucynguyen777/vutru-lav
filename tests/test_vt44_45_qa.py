import unittest
import numpy as np
from engine.studio import render
from assets.vt44_45_qa import LABELS, ease, outer_image, world

class OuterSpaceVisualTests(unittest.TestCase):
    def test_integrated_five_frames(self):
        for key in LABELS:
            im=render(key,(1280,720),.5)
            self.assertEqual((im.size,im.mode),((1280,720),'RGB'))
            self.assertGreater(np.asarray(im).std(),9)
            self.assertEqual(im.tobytes(),outer_image(key,(1280,720),.5).tobytes())

    def test_camera_ease_and_shape_clipping(self):
        eased=np.array([ease(t) for t in np.linspace(-.1,1.1,48)])
        self.assertEqual((eased[0],eased[-1]),(0,1))
        self.assertTrue(np.all(np.diff(eased)>=0))
        disc=world(184,True).getchannel('A')
        self.assertEqual(disc.getpixel((0,0)),0)
        self.assertEqual(disc.getpixel((186,186)),255)
        self.assertEqual(disc.getbbox(),(2,2,370,370))

    def test_reproducible_camera_and_aurora_at_endpoints(self):
        for k in ('CAM030','FX008'):
            a=render(k,(448,252),.1).tobytes()
            self.assertEqual(a,render(k,(448,252),.1).tobytes())
            self.assertNotEqual(a,render(k,(448,252),.9).tobytes())
