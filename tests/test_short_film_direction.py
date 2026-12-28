import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "short-film-direction" / "scripts"))
from reveal_frames import visible_frames


class RevealFrames(unittest.TestCase):
    def test_trim_and_speed(self):
        self.assertEqual(visible_frames(50, 151, 152, 200, 1), (101, 102))
        self.assertIsNone(visible_frames(50, 151, 152, 100, 2))
        self.assertEqual(visible_frames(50, 151, 153, 100, 2), (51, 52))

    def test_clip_at_both_ends(self):
        self.assertEqual(visible_frames(50, 49, 55, 3, 1), (0, 3))
        self.assertIsNone(visible_frames(50, 49, 50, 3, 1))
        self.assertIsNone(visible_frames(50, 53, 54, 3, 1))

    def test_fractional_speed_against_direct_sampling(self):
        for p, q in [(1, 2), (3, 2), (5, 3)]:
            for clue in range(15):
                hits = [i for i in range(8) if 2 + i * p // q == clue]
                expected = (hits[0], hits[-1] + 1) if hits else None
                self.assertEqual(visible_frames(2, clue, clue + 1, 8, f"{p}/{q}"), expected)

    def test_freeze_not_supported(self):
        with self.assertRaises(ValueError):
            visible_frames(50, 50, 51, 3, 0)
