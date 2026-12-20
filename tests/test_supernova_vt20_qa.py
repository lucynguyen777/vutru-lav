import unittest

import numpy as np

from assets.supernova_vt20_qa import LABELS
from engine.studio import render


class SupernovaVT20QA(unittest.TestCase):
    def test_native_720p_artworks_and_route(self):
        tiles=[]
        for key in LABELS:
            with self.subTest(key=key):
                im=render(key,(1280,720),.61)
                self.assertEqual(im.size,(1280,720))
                q=np.asarray(im)[:580,:,:]
                self.assertGreater(np.count_nonzero(q[:,:,0]>130),1000)
                tiles.append(q.tobytes())
        self.assertEqual(len(set(tiles)),len(LABELS))

    def test_shock_front_expands_but_chart_is_static(self):
        dims=(640,360)
        y,x=np.mgrid[:360,:640]
        r=np.hypot(x-.53*640,y-.48*582/2)
        radii=[]
        for t in (0.,1.):
            frame=np.asarray(render('SC012',dims,t)).astype(float)
            red,green,blue=np.moveaxis(frame,2,0)
            mask=(r>45)&(r<112)&(red-green>38)&(red-blue>40)&(red>100)
            self.assertGreater(np.count_nonzero(mask),1500)
            radii.append(float(np.median(r[mask])))
        self.assertGreater(radii[1],radii[0]+24)
        for key in ('AST011','SC049','GFX033'):
            self.assertEqual(render(key,dims,.17).tobytes(),render(key,dims,.83).tobytes())
