"""Snabbkontroll av figurstilen. Prova även originalrutorna när filmerna finns."""
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

import cv2 as cv
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import characterlook as look
import emmajaw


class NeckShadow(unittest.TestCase):
    def setUp(self):
        self.skin = np.full((120, 160, 3), [110, 150, 232], np.uint8)

    def test_default_and_mask(self):
        self.assertEqual(look.settings['default'], 'polished')
        self.assertTrue(look.neck_style['enabled'])
        self.assertEqual(look.neck_style['tracking'], 'auto')
        visible = np.ones(self.skin.shape[:2], np.float32)
        visible[:, :80] = 0
        with patch.object(look, 'emma_neck_shadow', True):
            layer = look.shade_emma_neck(self.skin.copy(), 100, 50, 64, visible=visible)
        self.assertTrue((layer[55, 89] < self.skin[55, 89]).all())
        np.testing.assert_array_equal(layer[:, :80], self.skin[:, :80])
        np.testing.assert_array_equal(layer[80:], self.skin[80:])

    def test_mirrored_and_cropped(self):
        with patch.object(look, 'emma_neck_shadow', True):
            left = look.shade_emma_neck(self.skin.copy(), 16, 50, 64)
            right = look.shade_emma_neck(self.skin.copy(), 143, 50, -64)
        self.assertTrue((left[:, :16] != self.skin[:, :16]).any())
        np.testing.assert_array_equal(left, right[:, ::-1])

    def test_existing_shadow_and_opt_out(self):
        for enabled, strength in [(True, 0), (False, 1)]:
            with patch.object(look, 'emma_neck_shadow', enabled):
                layer = look.shade_emma_neck(self.skin.copy(), 100, 50, 64, strength=strength)
                np.testing.assert_array_equal(layer, self.skin)


class JawTracking(unittest.TestCase):
    @staticmethod
    def frame(x, y, scale):
        # Reconstruct a skin-coloured test layer from the stored green plane.
        green = cv.resize(emmajaw.BASE[0], (61*scale, 49*scale))
        layer = np.zeros((300, 360, 3), np.uint8)
        layer[y:y+49*scale, x:x+61*scale] = cv.merge([
            np.uint8(.75*green), green, np.uint8(np.minimum(255, 1.6*green))])
        return layer

    def test_motion_cut_and_mirror(self):
        tracker = emmajaw.Tracker()
        for x, y in [(40, 52), (47, 50)]:
            p = tracker.locate(self.frame(x, y, 3))
            self.assertIsNotNone(p)
            np.testing.assert_allclose(p[:3], (x+91, y+124, 30), atol=1.5)
        self.assertIsNone(tracker.locate(np.zeros((300, 360, 3), np.uint8)))
        p = tracker.locate(cv.flip(self.frame(123, 83, 2), 1))
        self.assertIsNotNone(p)
        np.testing.assert_allclose(p[:3], (175.5, 165.5, -20), atol=1.5)

    def test_source_frames(self):
        folder = Path(__file__).resolve().parent
        for episode, version, frames in [(1, 15, [268, 2922, 2924]),
                                         (2, 14, [120, 297, 299, 759, 788])]:
            name = f'{episode:03}-TikTok-Tempo-v{version}-polerad.mp4'
            path = folder.parent / name
            if not path.is_file():
                self.skipTest(f'Missing {name}')
            rows = np.loadtxt(folder/f'{episode:03}-v{version}.csv', delimiter=',')
            expected = {int(n): (x, y, abs(r)) for n, x, y, r, *_ in rows}
            cap = cv.VideoCapture(str(path))
            try:
                for n in frames:
                    with self.subTest(episode=episode, frame=n):
                        cap.set(cv.CAP_PROP_POS_FRAMES, n)
                        ok, frame = cap.read()
                        self.assertTrue(ok)
                        image = cv.resize(frame, (360, 640), interpolation=cv.INTER_AREA)
                        point = emmajaw.locate(image)
                        if n in expected:
                            x, y, width = expected[n]
                            self.assertIsNotNone(point)
                            self.assertLess(np.hypot(point.x-x, point.y-y), .16*width)
                        else:
                            self.assertIsNone(point)
            finally:
                cap.release()

    def test_encoded_head_turns(self):
        # Use the exact MP4 colour conversion, including chroma subsampling.
        prod = Path(__file__).resolve().parents[1]
        for name, start, count in [('001-TikTok-Tempo-v19-polerad', 2864, 12),
                                   ('002-TikTok-Tempo-v14-polerad', 2744, 12)]:
            path = prod / (name + '.mp4')
            if not path.exists():
                self.skipTest(f'Missing {name}')
            buf = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(start/24),
                '-i', path, '-frames:v', str(count), '-pix_fmt', 'yuv420p', '-f', 'rawvideo', '-'])
            tracker = emmajaw.Tracker()
            points = []
            for frame in np.frombuffer(buf, np.uint8).reshape(count, 2880, 1080):
                image = cv.cvtColor(frame, cv.COLOR_YUV2BGR_I420)
                points.append(tracker.locate(cv.resize(image, (360, 640), interpolation=cv.INTER_AREA)))
            if name.startswith('001'):
                # The painted shadow takes over and must stay in place.
                self.assertEqual(list(map(bool, points)), [True]*7+[False]*5)
            else:
                self.assertTrue(all(points))
                # No sudden flips as Emma switches to the tilted pose.
                self.assertLess(max(abs(a.tilt-b.tilt) for a,b in zip(points,points[1:])), .15)

    def test_auto_shades_once(self):
        image = self.frame(40, 52, 3)
        with patch.object(look, 'emma_neck_shadow', True):
            shaded = look.shade_emma_neck(image.copy())
            self.assertLess(shaded[179, 123, 1], image[179, 123, 1])
            np.testing.assert_array_equal(shaded[:160], image[:160])
            np.testing.assert_array_equal(look.shade_emma_neck(shaded.copy()), shaded)
            with self.assertRaises(ValueError):
                look.shade_emma_neck(image, x=42)


if __name__ == '__main__':
    unittest.main()
