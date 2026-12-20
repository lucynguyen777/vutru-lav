from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from PIL import Image

from assets.hominin_vt39_qa import AGES, FEATURES, LABELS, PROFILES, skull
from engine.studio import SCIENCE_LABELS
from pipeline.inventory import ROOT
from pipeline.studio import run_item
from scenes.sets import draw_set, stage_for


class HomininEvidenceTests(unittest.TestCase):
    def test_selection_and_science(self):
        self.assertEqual(set(LABELS), {'BIO025', 'BIO056', 'BIO057', 'BIO058',
                                      'BIO059', 'BIO060', 'SC036', 'SC078'})
        self.assertIn('Không khẳng định', LABELS['BIO025'])
        self.assertIn('Không phải thang tiến bộ', LABELS['SC036'])
        self.assertIn('Ví dụ A. afarensis', LABELS['BIO056'])
        self.assertIn('cách điệu', LABELS['SC078'])
        self.assertEqual({k: SCIENCE_LABELS[k] for k in LABELS}, LABELS)
        for early, late in AGES.values():
            self.assertGreater(early, late)
            self.assertGreaterEqual(late, 0)
        self.assertEqual(AGES[60][1], 0)
        self.assertGreater(AGES[58][0], AGES[57][1])
        self.assertGreater(AGES[60][0], AGES[59][1])
        self.assertEqual(len(set(PROFILES.values())), 5)
        self.assertGreater(FEATURES[58][3], FEATURES[60][3])
        self.assertGreater(FEATURES[59][4], FEATURES[60][4])
        for n in range(56, 61):
            im = skull(n, (360, 270))
            self.assertEqual(im.mode, 'RGBA')
            self.assertGreater(np.count_nonzero(np.asarray(im)[:, :, 3]), 18000)

    def test_hd_render_and_saved_review_evidence(self):
        with TemporaryDirectory() as work:
            hashes = set()
            for key in LABELS:
                result = run_item(key, Path(work), (1280, 720))
                self.assertEqual(result['size'], [1280, 720])
                self.assertEqual(result, run_item(key, Path(work), (1280, 720)))
                hashes.add(result['sha256'])
                with Image.open(Path(work) / result['file']) as a, Image.open(
                    ROOT / 'qa/vt39-hominin' / f'{key}.jpg'
                ) as b:
                    self.assertEqual(b.size, (1280, 720))
                    err = np.mean(abs(np.asarray(a, dtype=np.int16)-np.asarray(b, dtype=np.int16)))
                    self.assertLess(err, 2.5, key)
            self.assertEqual(len(hashes), len(LABELS))

    def test_scene_routes(self):
        for n in (36, 78):
            stage = draw_set(stage_for(n, (640, 360), .4), n)
            self.assertEqual(stage.image.size, (640, 360))
            self.assertEqual(stage.image.mode, 'RGB')


if __name__ == '__main__':
    unittest.main()
