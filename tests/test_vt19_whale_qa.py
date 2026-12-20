from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from PIL import Image

from assets.whale_vt19_qa import LABELS, PAK, AMB, BAS, MOD, flow
from engine.studio import render
from pipeline.inventory import ROOT
from pipeline.studio import run_item


class WhaleEvidenceTests(unittest.TestCase):
    def test_valid_distinct_axial_profiles(self):
        lengths=[]
        for profile in (PAK, AMB, BAS, MOD):
            x,y,v,w=np.asarray(profile).T
            self.assertGreater(np.diff(x).min(),0)
            self.assertGreater(v.min(),0)
            self.assertGreater(w.min(),0)
            lengths.append(np.ptp(x)/v.max())
        self.assertGreater(lengths[2],lengths[3]*1.20)
        self.assertEqual(flow(-1,.2,.3),0)
        self.assertNotEqual(flow(2,.2,.3),flow(2,.2,1))

    def test_annotated_hd_montage_and_seven_routes(self):
        self.assertEqual(set(LABELS),{'BIO017','BIO018','BIO019','BIO020','GEO013','GFX016','SC034'})
        with Image.open(ROOT/'qa/VT19-whale-evolution.jpg') as file:
            proof=file.copy()
            self.assertEqual(proof.size,(1280,1440))
        with TemporaryDirectory() as path:
            hashes=set()
            for i,key in enumerate(LABELS):
                size=(1280,720)
                q=run_item(key,Path(path),size)
                self.assertEqual(q['size'],list(size))
                self.assertEqual(q,run_item(key,Path(path),size))
                hashes.add(q['sha256'])
                x,y=640*(i%2),360*(i//2)
                a=np.asarray(render(key,size).resize((640,360),Image.Resampling.LANCZOS),dtype=np.int16)
                b=np.asarray(proof.crop((x,y,x+640,y+360)),dtype=np.int16)
                self.assertLess(np.mean(abs(a-b)),3.5)
            self.assertEqual(len(hashes),7)

    def test_required_motion_and_fixed_comparative_diagram(self):
        for key in ('BIO017','BIO018','BIO019','BIO020','SC034'):
            a,b=(np.asarray(render(key,(640,360),t),dtype=np.int16)[:285] for t in (.0,.82))
            self.assertGreater(float(np.mean(abs(a-b))),.20,key)
        a,b=(np.asarray(render('GFX016',(640,360),t)) for t in (.0,1))
        np.testing.assert_array_equal(a,b)


if __name__=='__main__':
    unittest.main()
