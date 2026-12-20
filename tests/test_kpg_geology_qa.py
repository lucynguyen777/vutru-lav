import unittest

import numpy as np

from assets.kpg_geology_qa import LABELS
from engine.studio import render


class KpgGeologyQA(unittest.TestCase):
    def test_native_720p_distinct_assets(self):
        frames=[]
        for key in LABELS:
            with self.subTest(key=key):
                image=render(key,(1280,720),.69)
                self.assertEqual(image.size,(1280,720))
                data=np.asarray(image)[:575]
                self.assertGreater(np.count_nonzero(data[:,:,0] > 140),3500)
                frames.append(data.tobytes())
        self.assertEqual(len(set(frames)),len(LABELS))

    def test_ejecta_only_changes_and_terrain_keeps_registration(self):
        dims=(640,360)
        for key in LABELS:
            with self.subTest(key=key):
                a=np.asarray(render(key,dims,.12))
                b=np.asarray(render(key,dims,.85))
                self.assertEqual(a.tobytes()==b.tobytes(),key!='FX017')
        a,b=(np.asarray(render('FX017',(1280,720),t)) for t in (.12,.85))
        self.assertTrue(np.array_equal(a[526:576],b[526:576]))
        self.assertGreater(np.abs(a[170:430].astype(float)-b[170:430]).mean(),4.)
