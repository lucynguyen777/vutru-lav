import unittest

import numpy as np

from assets.titan_atmosphere_qa import LABELS, SOURCES
from engine.camera import pose, camera_stage
from engine.canvas import Stage, Prop
from engine.studio import draw_asset, render
from pipeline.studio import fingerprint


class TitanAtmosphereQA(unittest.TestCase):
    def test_hd_repeatability_distinctness_and_sources(self):
        self.assertEqual(set(LABELS),{'CAM023','FX011','GEO006'})
        self.assertEqual(set(LABELS),set(SOURCES))
        self.assertTrue(all(v.startswith('https://science.nasa.gov/') for v in SOURCES.values()))
        for key in LABELS:
            a=render(key,(1280,720),.4)
            b=render(key,(1280,720),.4)
            self.assertEqual(a.mode,'RGB')
            self.assertEqual(a.size,(1280,720))
            self.assertEqual(a.tobytes(),b.tobytes())
            colors=np.asarray(a)[40:580:4,::4]
            self.assertGreater(np.std(colors),13)
            self.assertGreater(len(np.unique(colors.reshape(-1,3),axis=0)),110)
            self.assertEqual(len(fingerprint(key)),64)

    def test_real_translation_without_horizon_roll(self):
        poses=[pose(23,t) for t in np.linspace(0,1,31)]
        eye=np.asarray([p.eye for p in poses])
        target=np.asarray([p.target for p in poses])
        self.assertTrue(np.all(np.diff(eye[:,0])>0))
        self.assertTrue(np.allclose(eye[:,1:],eye[0,1:]))
        self.assertTrue(np.allclose(target-eye,target[0]-eye[0]))
        self.assertTrue(all(p.fov==45 and p.up==(0,1,0) for p in poses))
        starts,ends=[camera_stage(23,t,(448,252)) for t in (0.,1.)]
        self.assertAlmostEqual(starts.project((-.95,0,-5.))[1],ends.project((-.95,0,-5.))[1],delta=2.4)
        self.assertGreater(abs(starts.project((-.95,0,-5.))[0]-ends.project((-.95,0,-5.))[0]),65)
        a=np.asarray(starts.image,dtype=np.int16); b=np.asarray(ends.image,dtype=np.int16)
        self.assertGreater(np.mean(abs(a-b)),3.)

    def test_weather_moves_and_props_reuse_world_queue(self):
        a=np.asarray(render('FX011',(448,252),0.0),dtype=np.int16)
        b=np.asarray(render('FX011',(448,252),1.0),dtype=np.int16)
        self.assertGreater(np.sum(abs(a[:155]-b[:155])>3),500)
        for group,index in (('FX',11),('GEO',6)):
            stage=Stage((448,252),seed=606,backdrop='space',time=.4)
            raw=stage.image.tobytes()
            draw_asset(Prop(stage),group,index)
            self.assertTrue(stage.queue)
            self.assertNotEqual(raw,stage.finish().tobytes())
