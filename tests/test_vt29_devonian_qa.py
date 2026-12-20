from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from PIL import Image

from assets.devonian_vt29_qa import ACAN_PROFILE, FISH_PROFILE, TIK_PROFILE, LABELS, LIMB_DIGITS
from engine.studio import render
from pipeline.inventory import ROOT
from pipeline.studio import run_item


class DevonianEvidenceTests(unittest.TestCase):
    def test_profiles_have_anatomical_and_age_labels(self):
        profiles=tuple(map(np.asarray,(TIK_PROFILE,FISH_PROFILE,ACAN_PROFILE)))
        self.assertEqual(LIMB_DIGITS,8)
        self.assertIn('không phải bàn tay',LABELS['BIO014'])
        self.assertIn('Không khẳng định',LABELS['SC033'])
        for p in profiles:
            self.assertTrue(np.all(np.isfinite(p)))
            self.assertGreater(float(np.min(np.diff(p[:,0]))),0)
            self.assertGreater(float(np.min(p[:,2:])),0)
        self.assertGreater(TIK_PROFILE[2][3]/TIK_PROFILE[2][2],2)
        self.assertGreater(float(profiles[1][:,2].max()),float(profiles[0][:,2].max())*1.4)

    def test_hd_routes_and_montage(self):
        self.assertEqual(set(LABELS),{'BIO014','BIO015','BIO016','SC033'})
        with Image.open(ROOT/'qa/VT29-devonian-forms.jpg') as f:
            self.assertEqual(f.size,(1280,720))
            jpg=f.copy()
        with TemporaryDirectory() as work:
            hashes=set()
            for i,key in enumerate(LABELS):
                size=(1280,720)
                result=run_item(key,Path(work),size)
                self.assertEqual(result['size'],list(size))
                self.assertEqual(result,run_item(key,Path(work),size))
                hashes.add(result['sha256'])
                x,y=640*(i%2),360*(i//2)
                a=np.asarray(render(key,size).resize((640,360),Image.Resampling.LANCZOS),dtype=np.int16)
                b=np.asarray(jpg.crop((x,y,x+640,y+360)),dtype=np.int16)
                self.assertLess(float(np.mean(abs(a-b))),3.5)
            self.assertEqual(len(hashes),4)

    def test_all_routes_show_motion_without_key_change(self):
        for key in LABELS:
            a,b=(np.asarray(render(key,(640,360),t),dtype=np.int16)[:290] for t in (0,.84))
            self.assertGreater(float(np.mean(abs(a-b))),.22,key)


if __name__=='__main__':
    unittest.main()
