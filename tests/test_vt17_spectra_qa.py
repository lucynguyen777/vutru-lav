from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from PIL import Image

from assets.spectra_vt17_qa import BANDS, LABELS, absorb_depth, frequency_hz, light_curve, wavelength_index
from engine.studio import render
from pipeline.inventory import ROOT
from pipeline.studio import run_item
from scenes.sets import draw_set, stage_for


class VT17SpectraTests(unittest.TestCase):
    def test_em_bands_contiguous_with_correct_wavelength_order(self):
        self.assertEqual(len(BANDS),7)
        for _,short,long,_ in BANDS:
            self.assertLess(short,long)
            self.assertGreater(frequency_hz(short),frequency_hz(long))
            self.assertLess(wavelength_index(long),wavelength_index(short))
        for a,b in zip(BANDS,BANDS[1:]):
            self.assertEqual(a[1],b[2])
        self.assertEqual(wavelength_index(1e2),0)
        self.assertEqual(wavelength_index(1e-13),1)
        self.assertAlmostEqual(frequency_hz(700e-9),4.2827494e14,delta=1e7)

    def test_deeper_atmospheric_bands_correspond_to_lower_light_curve(self):
        for x,y in [(1.4,1),(4.3,4.8)]:
            self.assertGreater(absorb_depth(x),absorb_depth(y)+.05)
        times=np.array([-1.,-.5,0.,.5,1.])
        for x in (1.,1.4,4.3):
            depth=absorb_depth(x)/100
            self.assertAlmostEqual(1-light_curve(times,depth)[2],depth)
            self.assertEqual(light_curve(times,depth)[0],1)
            self.assertEqual(light_curve(times,depth)[4],1)
        self.assertLess(light_curve(0,absorb_depth(4.3)/100),light_curve(0,absorb_depth(1.)/100))

    def test_public_hd_routes_and_jpeg(self):
        self.assertEqual(set(LABELS),{'GFX008','GFX010','SC042','SC045'})
        with Image.open(ROOT/'qa/VT17-spectrum-workflow.jpg') as before:
            self.assertEqual(before.size,(1280,720))
            proof=before.copy()
        with TemporaryDirectory() as work:
            hashes=set()
            for i,key in enumerate(LABELS):
                size=(1280,720)
                meta=run_item(key,Path(work),size)
                self.assertEqual(meta['size'],list(size))
                self.assertEqual(meta,run_item(key,Path(work),size))
                hashes.add(meta['sha256'])
                left,top=640*(i%2),360*(i//2)
                a=np.asarray(render(key,size).resize((640,360),Image.Resampling.LANCZOS),dtype=np.int16)
                b=np.asarray(proof.crop((left,top,left+640,top+360)),dtype=np.int16)
                self.assertLess(np.mean(abs(a-b)),3.5)
            self.assertEqual(len(hashes),4)

    def test_room_has_3d_parallax_and_chart_is_screen_fixed(self):
        a,b=(np.asarray(draw_set(stage_for(42,(640,360),t),42).image,dtype=np.int16) for t in (0,1))
        self.assertGreater(float(np.mean(abs(a-b))),1)
        a,b=(np.asarray(draw_set(stage_for(45,(640,360),t),45).image,dtype=np.int16) for t in (0,1))
        np.testing.assert_array_equal(a,b)


if __name__=='__main__':
    unittest.main()
