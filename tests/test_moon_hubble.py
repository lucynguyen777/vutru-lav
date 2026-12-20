import unittest
import numpy as np
from PIL import Image
from engine.studio import render
from assets.moon_hubble import moon_face, LABELS

class MoonHubbleQA(unittest.TestCase):
    def test_phases_have_expected_illuminated_hemisphere(self):
        scores=[]
        for a in (0,np.pi/2,np.pi):
            i=Image.new('RGB',(200,200));moon_face(i,100,100,65,a,False)
            scores.append(np.count_nonzero(np.array(i)[:,:,0]>35))
        self.assertEqual(scores,sorted(scores,reverse=True))
        self.assertEqual(scores[-1],0)

    def test_720p_renders_are_unique(self):
        proof=[]
        for key in LABELS:
            i=np.asarray(render(key,(1280,720)))
            self.assertGreater(i[:575].std(),10)
            proof.append(i.tobytes())
        self.assertEqual(len(proof),len(set(proof)))
