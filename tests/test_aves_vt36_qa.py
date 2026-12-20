from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import numpy as np
from PIL import Image

from assets.aves_vt36_qa import LABELS, PROFILES
from engine.studio import render
from pipeline.inventory import ROOT
from pipeline.studio import run_item
from scenes.sets import stage_for, draw_set

class Aves36Tests(unittest.TestCase):
    def test_distinct_profiles_and_labels(self):
        self.assertEqual(set(LABELS),{'BIO021','BIO023','BIO024','BIO051','SC075'})
        for profile in PROFILES.values():
            a=np.asarray(profile)
            self.assertTrue(np.all(np.isfinite(a)))
            self.assertTrue(np.all(np.diff(a[:,0])>0))
            self.assertTrue(np.all(a[:,2:]>0))
        self.assertGreater(PROFILES[51][-1][0],PROFILES[23][-1][0]*1.9)
        self.assertGreater(PROFILES[21][-1][0],PROFILES[24][-1][0]*2)
        self.assertIn('Không đại diện', LABELS['BIO021'])
        self.assertIn('Không tái hiện', LABELS['SC075'])
        self.assertIn('không suy ra', LABELS['BIO051'])

    def test_hd_evidence_routes(self):
        with TemporaryDirectory() as folder:
            hashes=set()
            for key in LABELS:
                data=run_item(key,Path(folder),(1280,720))
                hashes.add(data['sha256'])
                self.assertEqual(data,run_item(key,Path(folder),(1280,720)))
                with Image.open(Path(folder)/(key+'.png')) as actual, Image.open(ROOT/'qa/vt36-aves'/(key+'.jpg')) as evidence:
                    self.assertEqual(actual.size,(1280,720))
                    self.assertEqual(evidence.size,actual.size)
                    self.assertLess(np.mean(abs(np.asarray(actual,dtype=np.int16)-np.asarray(evidence,dtype=np.int16))),3.5,key)
            self.assertEqual(len(hashes),5)

    def test_scene_world_camera(self):
        size=(448,252)
        a=draw_set(stage_for(75,size,0),75)
        b=draw_set(stage_for(75,size,1),75)
        self.assertFalse(np.allclose(a.eye,b.eye))
        self.assertEqual(a.scale,b.scale)
        self.assertGreater(np.mean(abs(np.asarray(a.image,dtype=np.int16)-np.asarray(b.image,dtype=np.int16))),.2)

if __name__=='__main__':
    unittest.main()
