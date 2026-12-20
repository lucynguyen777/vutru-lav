import unittest
import numpy as np
from engine.camera import pose
from engine.studio import render
from assets.maps_scales_vt31 import DIAMETERS,LABELS

class MapsScalesProof(unittest.TestCase):
    def test_data_and_discrete_outputs(self):
        self.assertEqual(range(8)[int(np.argmax(DIAMETERS))],4)
        self.assertEqual(DIAMETERS[2],12756)
        a=[np.asarray(render(k,(640,360)))[:288] for k in LABELS]
        self.assertEqual(len(a),len({m.tobytes() for m in a}))
        self.assertTrue(all(m.std()>12 for m in a))

    def test_dolly_retreats_without_focal_length_change(self):
        first,last=pose(7,0),pose(7,1)
        self.assertEqual(first.fov,last.fov)
        self.assertEqual(first.target,last.target)
        self.assertGreater(last.eye[2]-first.eye[2],4)
        self.assertNotEqual(render('CAM007',(448,252),0).tobytes(),render('CAM007',(448,252),1).tobytes())
