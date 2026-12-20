import hashlib
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path

import numpy as np
from PIL import Image

from assets.space_gear_qa import GEAR_IDS, gear_stage
from engine.studio import component_id, render
from pipeline.studio import fingerprint, run_item


class GearProofTests(unittest.TestCase):
    def test_five_illustrations_render_at_hd_and_move(self):
        with TemporaryDirectory() as temp:
            self.check_proofs(Path(temp))

    def check_proofs(self, tmp_path):
        assert GEAR_IDS == {'EQ001', 'EQ002', 'EQ004', 'EQ005', 'EQ006'}
        hashes = set()
        for key in sorted(GEAR_IDS):
            evidence = run_item(key, tmp_path, (1280, 720))
            assert evidence['size'] == [1280, 720]
            assert evidence['inputs'] == fingerprint(key)
            assert run_item(key, tmp_path, (1280, 720)) == evidence
            frame = render(key,(1280,720),.4)
            assert frame.size == (1280,720) and frame.mode == 'RGB'
            assert frame.tobytes() == render(key,(1280,720),.4).tobytes()
            hashes.add(hashlib.sha256(frame.tobytes()).hexdigest())
            # Compare views of 3D props, not just different backdrops.
            _, n = component_id(key)
            for t in (.08,.82):
                stage = gear_stage(n,(640,360),t)
                assert stage.queue == []
                assert abs(np.linalg.norm(stage.forward)-1) < 1e-8
            start,end=(np.asarray(render(key,(640,360),t),dtype=np.int16)[55:270,120:520] for t in (.08,.82))
            assert np.mean(np.abs(start-end)) > 3
            jpg = tmp_path/f'{key}-gear-qa.jpg'
            frame.save(jpg,quality=86,optimize=True)
            with Image.open(jpg) as photo:
                assert photo.format == 'JPEG' and photo.size == (1280,720)
                photo.verify()
        assert len(hashes)==5
        with Image.open(Path('qa/space-gear/overview.jpg')) as photo:
            assert photo.format == 'JPEG' and photo.width>=1080
            photo.verify()
