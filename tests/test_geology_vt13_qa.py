"""Check lamina order, genuine camera tracking and final render/evidence in the scene API."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from PIL import Image

from assets.geology_vt13_qa import LABELS, layer_edge
from engine.camera import camera_image, pose
from engine.studio import render
from pipeline.inventory import ROOT
from pipeline.studio import run_item


class GeologyEvidenceTests(unittest.TestCase):
    def test_laminae_ordered_and_stromatolite_grows_arches(self):
        for style in ('mat','iron'):
            heights=np.array([[layer_edge(x,n,style) for n in range(13)] for x in np.linspace(-5,5,111)])
            self.assertTrue(np.isfinite(heights).all())
            self.assertGreater(float(np.diff(heights,axis=1).min()),.018)
        a,b=-.02,-1.46
        self.assertGreater(layer_edge(a,12,'mat')-layer_edge(b,12,'mat'),
                           layer_edge(a,1,'mat')-layer_edge(b,1,'mat'))

    def test_hd_routes_and_montage(self):
        self.assertEqual(set(LABELS),{'GEO009','SC030','SC038','CAM020'})
        sizes=(1280,720)
        with Image.open(ROOT/'qa/VT13-strata-workflow.jpg') as proof:
            self.assertEqual(proof.size,(1280,952))
            jpg=proof.copy()
        with TemporaryDirectory() as path:
            digests=set()
            for i,k in enumerate(LABELS):
                meta=run_item(k,Path(path),sizes)
                self.assertEqual(meta['size'],list(sizes))
                self.assertEqual(meta,run_item(k,Path(path),sizes))
                digests.add(meta['sha256'])
                a=np.asarray(render(k,sizes).resize((640,360),Image.Resampling.LANCZOS),dtype=np.int16)
                box=(640*(i%2),360*(i//2),640*(i%2+1),360*(i//2+1))
                b=np.asarray(jpg.crop(box),dtype=np.int16)
                self.assertLess(np.mean(abs(a-b)),3.7)
            self.assertEqual(len(digests),4)

    def test_strata_track_fixed_lens_and_parallel_translation(self):
        a,b=pose(20,0),pose(20,1)
        self.assertEqual(a.fov,b.fov)
        np.testing.assert_allclose(np.subtract(a.eye,b.eye),np.subtract(a.target,b.target))
        self.assertGreater(b.eye[0]-a.eye[0],3)
        frames=[]
        for t in (0,.5,1):
            frame=np.asarray(camera_image(20,t,(640,360)),dtype=np.int16)[:290]
            self.assertTrue(np.array_equal(frame,np.asarray(render('CAM020',(640,360),t))[:290]))
            frames.append(frame)
        self.assertGreater(float(np.mean(abs(frames[0]-frames[-1]))),4)


if __name__=='__main__':
    unittest.main()
