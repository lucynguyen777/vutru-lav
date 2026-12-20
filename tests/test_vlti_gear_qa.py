"""QA checks for renderer routing, HD evidence and deterministic camera revisits."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from PIL import Image

from assets.vlti_gear_qa import BUILDERS, LABELS
from engine.studio import render
from pipeline.inventory import ROOT
from pipeline.studio import run_item


class ExpeditionGearProofTests(unittest.TestCase):
    def test_observatory_and_four_expedition_assets(self):
        self.assertEqual(set(BUILDERS),{10,16,17,18,19})
        digests=set()
        with TemporaryDirectory() as path:
            for key in LABELS:
                with self.subTest(key=key):
                    meta=run_item(key,Path(path),(1280,720))
                    self.assertEqual(meta['size'],[1280,720])
                    self.assertEqual(meta,run_item(key,Path(path),(1280,720)))
                    digests.add(meta['sha256'])
                    mid=np.asarray(render(key,(1280,720),.4),dtype=np.int16)
                    with Image.open(ROOT/'qa'/f'{key}-expedition-qa.jpg') as jpg:
                        self.assertEqual((jpg.size,jpg.format),((1280,720),'JPEG'))
                        img=np.asarray(jpg,dtype=np.int16)
                    # Both framespace and label should match the real render.
                    self.assertLess(np.mean(abs(img-mid)),3.3)
                    a,b=(np.asarray(render(key,(640,360),t),dtype=np.int16)[56:276,98:542]
                         for t in (.08,.85))
                    self.assertGreater(float(np.mean(abs(a-b))),2)
                    self.assertTrue(np.array_equal(a,np.asarray(render(key,(640,360),.08))[56:276,98:542]))
        self.assertEqual(len(digests),5)


if __name__=='__main__':
    unittest.main()
