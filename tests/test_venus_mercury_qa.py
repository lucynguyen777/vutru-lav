import unittest
from hashlib import sha256
import numpy as np
from PIL import Image
from assets.graphics import Board, diagram
from assets.venus_mercury_qa import LABELS, SOURCES, MERCURY_COLD, MERCURY_HOT, VENUS_SURFACE
from engine.studio import render
from pipeline.studio import fingerprint
from scenes.sets import stage_for, draw_set


class VenusMercuryQA(unittest.TestCase):
    def test_hd_bit_repeatable_all_frames(self):
        hashes=set()
        for k in LABELS:
            im=render(k,(1280,720),.4)
            self.assertEqual((im.mode,im.size),('RGB',(1280,720)))
            self.assertEqual(im.tobytes(),render(k,(1280,720),.4).tobytes())
            hashes.add(sha256(im.tobytes()).hexdigest())
            self.assertGreater(np.std(np.asarray(im)[:560:4,::4]),13.)
            self.assertEqual(len(fingerprint(k)),64)
        self.assertEqual(len(hashes),4)

    def test_camera_and_cloud_routes(self):
        for n in (22,66):
            default=draw_set(stage_for(n,(448,252),.4),n)
            alternate=draw_set(stage_for(n,(448,252),.4,eye=(2.2,2.05,8.2),
                            target=(-.49,-.1,-.81)),n)
            self.assertFalse(np.array_equal(default.image,alternate.image))
        a=np.asarray(render('SC022',(448,252),0.),np.int16)
        b=np.asarray(render('SC022',(448,252),1.),np.int16)
        self.assertGreater(np.count_nonzero(abs(a[:195]-b[:195])>2),150)

    def test_shared_greenhouse_board_no_outside_draw(self):
        width,height=480,270
        image=Image.new('RGB',(width,height),(10,17,27))
        before=np.asarray(image).copy()
        diagram(Board(image,(80,38,300,180)),25)
        after=np.asarray(image).copy()
        self.assertGreater(np.count_nonzero(after[40:218,80:380]!=before[40:218,80:380]),7000)
        self.assertTrue(np.array_equal(after[:38],before[:38]))
        self.assertTrue(np.array_equal(after[:,380:],before[:,380:]))

    def test_temperature_not_mischaracterized(self):
        self.assertEqual((MERCURY_COLD,MERCURY_HOT,VENUS_SURFACE),(-180,430,467))
        self.assertTrue(all(u.startswith('https://science.nasa.gov/') for u in SOURCES.values()))
        self.assertIn('Cực trị Sao Thủy',LABELS['SC084'])
