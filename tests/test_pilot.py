import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from PIL import Image

from pipeline.pilot import bed, draw_scene, srt_stamp, SR, W, H


class PilotTests(unittest.TestCase):
    def test_story_plan(self):
        spec=json.loads(Path('episodes/VT01/pilot.json').read_text())
        self.assertFalse(spec['release'])
        self.assertEqual(len({s['id'] for s in spec['shots']}),len(spec['shots']))
        self.assertEqual(len(spec['shots']),5)
        self.assertTrue(all(s['lines'] for s in spec['shots']))

    def test_visuals_and_srt(self):
        with TemporaryDirectory() as directory:
            p=Path(directory)/'still.png'
            draw_scene('shadow','Vùng tối','Minh họa',p)
            with Image.open(p) as im:
                self.assertEqual(im.size,(W,H))
                self.assertGreater(np.asarray(im).std(),8)
        self.assertEqual(srt_stamp(round(SR*60.125)),'00:01:00,125')

    def test_ambient_stereo_soft_fades(self):
        a=bed(12,0)
        self.assertEqual(a.shape,(SR*12,2))
        self.assertTrue(np.isfinite(a).all())
        self.assertLess(np.max(np.abs(a)),.04)
        self.assertGreater(np.max(np.abs(a)),.003)
        self.assertTrue((a[0]==0).all())
        self.assertLess(np.max(np.abs(a[-1])),.00005)
        self.assertFalse(np.allclose(a,bed(12,1)))


if __name__=='__main__':
    unittest.main()
