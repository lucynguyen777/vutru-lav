import unittest
from math import dist
from engine.camera import pose, camera_stage
from engine.studio import render
from assets.camera_lab_qa import track
from engine.camera import easing


class CameraLabTests(unittest.TestCase):
    def test_distinct_camera_intents(self):
        for n in (1,22):
            self.assertEqual(pose(n,0),pose(n,1))
        self.assertLess(pose(22,0).eye[1],pose(1,0).eye[1])
        self.assertLess(dist(pose(3,1).eye,pose(3,1).target),
                        dist(pose(3,0).eye,pose(3,0).target))
        self.assertGreater(pose(9,1).eye[1]-pose(9,0).eye[1],2)
        for n in (2,3,9):
            self.assertEqual(pose(n,0).fov,pose(n,1).fov)
            self.assertLess(dist(pose(n,0).eye,pose(n,.01).eye),
                            dist(pose(n,.50).eye,pose(n,.51).eye))

    def test_tracking_and_safe_subject(self):
        for n in (1,2,3,9,22):
            for t in (0,.5,1):
                s=camera_stage(n,t,(640,360))
                subject=track(easing(t)) if n==2 else ((-.32,.25,.29) if n==3 else (.21,.27,-.22))
                x,y,*_=s.project(subject)
                self.assertTrue(190<x<450 and 90<y<240,(n,t,x,y))

    def test_static_and_animated_images(self):
        for n in (1,2,3,9,22):
            key=f'CAM{n:03}'
            a,b=(render(key,(640,360),t) for t in (0,1))
            self.assertEqual(a.tobytes()==b.tobytes(), n in (1,22))
