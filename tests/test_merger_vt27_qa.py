import unittest

import numpy as np
from engine.camera import pose, camera_image
from engine.studio import render
from assets.merger_vt27_qa import LABELS, illustrative_chirp, phase_model


class MergerVT27QA(unittest.TestCase):
    def test_native_720p_outputs_and_asset_identity(self):
        ids=[]
        for key in LABELS:
            with self.subTest(key=key):
                im=render(key,(1280,720),.53)
                self.assertEqual(im.size,(1280,720))
                rgb=np.asarray(im)[:580]
                self.assertGreater(np.count_nonzero(rgb[:,:,2]>103),1000)
                ids.append(rgb.tobytes())
        self.assertEqual(len(set(ids)),len(LABELS))

    def test_camera_has_fixed_target_and_marker_parallax(self):
        a,b=(pose(15,t) for t in (0,1))
        self.assertEqual(a.target,b.target)
        self.assertEqual(a.fov,b.fov)
        self.assertLess(a.eye[0],-3.)
        self.assertGreater(b.eye[0],3.)
        frames=[np.asarray(camera_image(15,t,(640,360))) for t in (0,.5,1)]
        masks=[(frame[:,:,0]==140)&(frame[:,:,1]==219)&(frame[:,:,2]==247) for frame in frames]
        for mask in masks:
            mask[:180]=False
        xs=[np.mean(np.where(mask)[1]) for mask in masks]
        self.assertGreater(max(xs)-min(xs),23)

    def test_qualitative_stage_and_wave_envelopes(self):
        self.assertEqual([len(phase_model(k)) for k in ('first','near','last')],[2,2,1])
        t=np.linspace(0,1,8000)
        y=illustrative_chirp(t)
        self.assertTrue(np.all(np.isfinite(y)))
        self.assertGreater(np.max(abs(y[(t>.60)&(t<.72)])), 3*np.max(abs(y[t<.25])))
        self.assertLess(np.max(abs(y[t>.90])),.14)
