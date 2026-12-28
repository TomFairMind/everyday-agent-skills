import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "accessible-media-check" / "scripts"))
from cue_budget import check_cue


class CueBudget(unittest.TestCase):
    def test_rounded_readout_hides_shortfall(self):
        self.assertEqual(round(7000 / 583, 1), 12.0)
        self.assertEqual(check_cue(len("[click]"), 12, 5500, 6083, 6100), ("too short", 6084))
        self.assertEqual(check_cue(7, 12, 5500, 6084, 6100), ("fits", 6084))

    def test_cannot_extend_over_next_cue(self):
        self.assertEqual(check_cue(7, 12, 5500, 6083, 6083), ("no fit", 6084))
        self.assertEqual(check_cue(7, 12, 5500, 6085, 6084), ("crosses boundary", 6084))

    def test_exact_decimal_at_boundary(self):
        self.assertEqual(check_cue(5, "12.5", 0, 400, 400), ("fits", 400))

    def test_invalid_interval(self):
        with self.assertRaises(ValueError):
            check_cue(7, 12, 5500, 5500, 6100)
