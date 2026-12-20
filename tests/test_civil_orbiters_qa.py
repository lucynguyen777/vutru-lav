from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from PIL import Image

from assets.civil_orbiters_qa import BUILDS, LABELS, orbiters_stage
from engine.studio import render
from pipeline.inventory import ROOT
from pipeline.studio import run_item


class CivilOrbiterEvidenceTests(unittest.TestCase):
    def test_hd_public_routes_determinism_and_jpg(self):
        self.assertEqual(set(BUILDS),{7,8,20,21,22})
        with Image.open(ROOT/'qa/EQ-civil-orbiters-05.jpg') as file:
            self.assertEqual(file.size,(1280,1080))
            proof=file.copy()
        with TemporaryDirectory() as work:
            hashes=set()
            for i,key in enumerate(LABELS):
                size=(1280,720)
                first=run_item(key,Path(work),size)
                self.assertEqual(first['size'],list(size))
                self.assertEqual(first,run_item(key,Path(work),size))
                hashes.add(first['sha256'])
                x,y=640*(i%2),360*(i//2)
                a=np.asarray(render(key,size).resize((640,360),Image.Resampling.LANCZOS),dtype=np.int16)
                b=np.asarray(proof.crop((x,y,x+640,y+360)),dtype=np.int16)
                self.assertLess(float(np.mean(abs(a-b))),3.4)
            self.assertEqual(len(hashes),5)

    def test_actual_view_change_and_reusable_scene_geometry(self):
        for n in BUILDS:
            a,b=(orbiters_stage(n,(640,360),t) for t in (0,.83))
            self.assertFalse(a.queue)
            self.assertFalse(b.queue)
            np.testing.assert_allclose(np.linalg.norm(a.eye),np.linalg.norm(b.eye),atol=1e-8)
            pix_a,pix_b=(np.asarray(stg.image,dtype=np.int16)[52:282,75:566] for stg in (a,b))
            self.assertGreater(np.mean(abs(pix_a-pix_b)),2.1,n)


if __name__=='__main__':
    unittest.main()
