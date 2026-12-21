import unittest
import numpy as np
from math import dist
from engine.camera import pose
from engine.studio import render
from assets.camera_lab2_qa import focus_amount

class CameraLabTwoTests(unittest.TestCase):
    def test_focus_swaps_local_edges_with_camera_fixed(self):
        self.assertEqual(pose(24,0),pose(24,1))
        np.testing.assert_allclose([focus_amount(t) for t in (0,.5,1)],[0,.5,1])
        a,b=(np.asarray(render('CAM024',(640,360),t),dtype=float) for t in (0,1))
        def edge(im,x0,x1):
            return np.abs(np.diff(im[70:246,x0:x1],axis=1)).mean()
        self.assertGreater(edge(a,130,310),edge(b,130,310)*1.18)
        self.assertGreater(edge(b,325,470),edge(a,325,470)*1.18)
        np.testing.assert_array_equal(a[296:],b[296:])

    def test_locked_follow_preserves_relative_pose(self):
        a,b=pose(27,0),pose(27,1)
        self.assertGreater(dist(a.target,b.target),2)
        for t in (0,.1,.5,.9,1):
            q=pose(27,t)
            np.testing.assert_allclose(np.subtract(q.eye,q.target),np.subtract(a.eye,a.target))
            self.assertEqual(q.fov,a.fov)

    def test_scenes_own_their_compositions(self):
        imgs=[np.asarray(render(k,(640,360))) for k in ('SC028','SC039','SC040')]
        for idx,a in enumerate(imgs):
            self.assertGreater(a[:280].std(),12)
            for b in imgs[:idx]:
                self.assertGreater(np.count_nonzero(a[:280]!=b[:280]),10000)
