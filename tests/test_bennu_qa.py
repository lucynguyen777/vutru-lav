from math import dist
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from PIL import Image

from assets.bennu_qa import LABELS, rubble_mesh
from engine.camera import camera_image, pose
from engine.studio import render
from pipeline.inventory import ROOT
from pipeline.studio import run_item


class BennuEvidenceTests(unittest.TestCase):
    def test_bennu_ridge_and_geometry(self):
        pts, faces=rubble_mesh(615,45,28,True)
        self.assertTrue(np.isfinite(pts).all())
        self.assertEqual(len(faces),2520)
        distances=np.hypot(pts[:,0],pts[:,2])
        self.assertGreater(distances[14*45:15*45].mean(),1.22*distances[21*45:22*45].mean())

    def test_six_distinct_reproducible_renders_and_jpg_evidence(self):
        self.assertEqual(set(LABELS),{'PL015','GEO002','EQ015','SC058','SC079','CAM004'})
        sizes=(1280,720)
        with Image.open(ROOT/'qa/VT09-Bennu-workflow.jpg') as proof:
            self.assertEqual(proof.size,(1280,1312))
            jpg=proof.copy()
        with TemporaryDirectory() as folder:
            digests=set()
            for i,k in enumerate(LABELS):
                with self.subTest(key=k):
                    result=run_item(k,Path(folder),sizes)
                    self.assertEqual(result['size'],list(sizes))
                    self.assertEqual(result,run_item(k,Path(folder),sizes))
                    digests.add(result['sha256'])
                    box=(640*(i%2),360*(i//2),640*(i%2+1),360*(i//2+1))
                    a=np.asarray(render(k,sizes).resize((640,360),Image.Resampling.LANCZOS),dtype=np.int16)
                    b=np.asarray(jpg.crop(box),dtype=np.int16)
                    self.assertLess(float(abs(a-b).mean()),3.7)
                    self.assertGreater(float(a[:286].std(axis=(0,1)).mean()),5)
            self.assertEqual(len(digests),6)

    def test_dolly_macro_geometry_and_stage_path(self):
        a,b=pose(4,0),pose(4,1)
        self.assertEqual(a.fov,b.fov)
        self.assertEqual(a.target,b.target)
        self.assertGreater(dist(a.eye,a.target),dist(b.eye,b.target))
        for t in (0,.38,1):
            frame=np.asarray(camera_image(4,t,(640,360)))[:290]
            self.assertTrue(np.array_equal(frame,np.asarray(render('CAM004',(640,360),t))[:290]))
        aa,bb=(np.asarray(camera_image(4,t,(640,360)),dtype=np.int16)[:290] for t in (0,1))
        self.assertGreater(float(abs(aa-bb).mean()),4)
