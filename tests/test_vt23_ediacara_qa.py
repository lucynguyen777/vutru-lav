from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from PIL import Image

from assets.ediacara_vt23_qa import ACANTHOSTEGA_DIGITS, BUILDS, LABELS, scene_stage, populate
from engine.canvas import Stage, Prop
from engine.studio import render
from pipeline.inventory import ROOT
from pipeline.studio import run_item


class VT23EdiacaraTests(unittest.TestCase):
    def test_primitive_geometry_and_deep_time_labels(self):
        self.assertEqual(ACANTHOSTEGA_DIGITS,8)
        self.assertEqual(set(BUILDS),{10,11,12})
        self.assertIn('Devon',LABELS['GEO012'])
        self.assertIn('Không cùng thời',LABELS['GEO012'])
        for n,fn in BUILDS.items():
            stage=Stage((448,252),backdrop='water',seed=n)
            fn(Prop(stage))
            self.assertGreater(len(stage.queue),300)
            depths=np.asarray([x[0] for x in stage.queue])
            self.assertTrue(np.isfinite(depths).all())
            stage.finish()
            self.assertFalse(stage.queue)

    def test_hd_routes_and_montage(self):
        self.assertEqual(set(LABELS),{'BIO010','BIO011','BIO012','GEO012','SC032'})
        with Image.open(ROOT/'qa/VT23-ediacara-forms.jpg') as f:
            self.assertEqual(f.size,(1280,1080))
            proof=f.copy()
        with TemporaryDirectory() as path:
            hashes=set()
            for i,key in enumerate(LABELS):
                size=(1280,720)
                t=run_item(key,Path(path),size)
                self.assertEqual(t['size'],list(size))
                self.assertEqual(t,run_item(key,Path(path),size))
                hashes.add(t['sha256'])
                x,y=640*(i%2),360*(i//2)
                a=np.asarray(render(key,size).resize((640,360),Image.Resampling.LANCZOS),dtype=np.int16)
                b=np.asarray(proof.crop((x,y,x+640,y+360)),dtype=np.int16)
                self.assertLess(float(np.mean(abs(a-b))),3.5)
            self.assertEqual(len(hashes),5)

    def test_context_scene_camera_parallax(self):
        frames=[]
        for t in (0,.45,1):
            stage=populate(scene_stage((640,360),t))
            self.assertFalse(stage.queue)
            frames.append(np.asarray(stage.image,dtype=np.int16)[:290])
        self.assertGreater(float(np.mean(abs(frames[-1]-frames[0]))),.85)


if __name__=='__main__':
    unittest.main()
