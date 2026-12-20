import unittest
import numpy as np
from engine.studio import render
from engine.camera import pose
from assets.andromeda import render_andromeda
from PIL import Image
from pipeline.upgrade_queue import queue


class UpgradeEvidenceTests(unittest.TestCase):
    def test_inventory_retained(self):
        rows=queue()
        self.assertEqual(len(rows),410)
        reviewed=[r for r in rows if r['verified_target']]
        self.assertTrue(all(r['evidence'] and r['review_score']>=5 for r in reviewed))

    def test_projection_changes_real_framing(self):
        a=np.asarray(render('CAM010',(640,360),0),dtype=np.float32)
        b=np.asarray(render('CAM010',(640,360),1),dtype=np.float32)
        self.assertGreater(np.abs(a[:290]-b[:290]).mean(),1.0)

    def test_dolly_has_fixed_focal_length_and_direction(self):
        poses=[pose(6,i/24) for i in range(25)]
        self.assertTrue(all(p.fov==poses[0].fov and p.target==poses[0].target for p in poses))
        self.assertTrue(all(a.eye[2]>b.eye[2] for a,b in zip(poses,poses[1:])))
        self.assertNotEqual(render('CAM006',(400,224),0).tobytes(),render('CAM006',(400,224),1).tobytes())

    def test_m31_is_repeatable_and_screen_safe(self):
        bg=Image.new('RGB',(640,360),(8,15,32))
        a=np.asarray(render_andromeda(bg))
        self.assertTrue(np.array_equal(a,np.asarray(render_andromeda(bg))))
        self.assertGreater(a[80:210,220:420].mean(),a[:25].mean()+15)
        self.assertLess(a[-12:,:,:].mean(),35)

    def test_s2_period_and_motion_near_focus(self):
        from assets.sgr_a import E, anomaly, point_at, focus
        from math import sin, tau
        for t in np.linspace(0,.99,30):
            x=anomaly(t)
            self.assertAlmostEqual(x-E*sin(x),t*tau,places=8)
        origin=np.array(focus())
        self.assertLess(np.linalg.norm(np.array(point_at(0))-origin),np.linalg.norm(np.array(point_at(.5))-origin))
        self.assertGreater(np.linalg.norm(np.array(point_at(.01))-np.array(point_at(0))),
                           np.linalg.norm(np.array(point_at(.51))-np.array(point_at(.50))))

    def test_scene_labels_and_silhouettes_720(self):
        for n in ('SC057','EQ009','GFX003','SC005','SC006','GFX001','AST015','SC016','SC017','GEO004','PL010','EQ003','GFX007','CAM019','CAM014','SC002','SC003','AST008','GFX004'):
            with self.subTest(asset=n):
                a=np.asarray(render(n,(640,360),.4))
                self.assertEqual(a.shape,(360,640,3))
                self.assertGreater(a[:283].std(),10)


if __name__=='__main__':
    unittest.main()
