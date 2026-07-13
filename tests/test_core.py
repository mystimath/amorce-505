import json
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from amorce505.core import (  # noqa: E402
    MAGIC_CONSTANT,
    PI_DECIMAL_PREFIX,
    PI_PAIRS,
    magic_constant,
    pairs_from_decimal_prefix,
    seed_is_valid,
)
from amorce505.validate import validation_errors  # noqa: E402


class TestAmorce505(unittest.TestCase):
    def test_magic_constant(self) -> None:
        self.assertEqual(magic_constant(10), 505)
        self.assertEqual(MAGIC_CONSTANT, 505)

    def test_pi_pairing(self) -> None:
        self.assertEqual(pairs_from_decimal_prefix(PI_DECIMAL_PREFIX), PI_PAIRS)

    def test_seed(self) -> None:
        self.assertTrue(seed_is_valid())
        self.assertEqual(sum(PI_PAIRS), 505)

    def test_invalid_prefix(self) -> None:
        with self.assertRaises(ValueError):
            pairs_from_decimal_prefix("123")
        with self.assertRaises(ValueError):
            pairs_from_decimal_prefix("12ab")

    def test_published_square(self) -> None:
        path = Path(__file__).resolve().parents[1] / "data" / "amorce_505.json"
        grid = json.loads(path.read_text(encoding="utf-8"))["grid"]
        self.assertEqual(validation_errors(grid), [])


if __name__ == "__main__":
    unittest.main()
