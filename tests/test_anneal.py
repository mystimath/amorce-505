import random
import json
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from amorce505.anneal import LINES, _initial_state, _swap_delta  # noqa: E402
from amorce505.constraints import CENTRAL_BLOCK_FIXED_CELLS  # noqa: E402
from amorce505.core import PI_PAIRS  # noqa: E402


class TestAnnealingMechanics(unittest.TestCase):
    def test_initial_state_keeps_seed_and_normal_values(self) -> None:
        cells, _, _ = _initial_state(random.Random(505))
        self.assertEqual(tuple(cells[:10]), PI_PAIRS)
        self.assertEqual(set(cells), set(range(1, 101)))

    def test_incremental_swap_delta_matches_full_recalculation(self) -> None:
        cells, sums, energy = _initial_state(random.Random(505))
        first, second = 10, 99
        delta, changes = _swap_delta(cells, sums, first, second)
        cells[first], cells[second] = cells[second], cells[first]
        for line_id, change in changes:
            sums[line_id] += change
        recalculated = [sum(cells[position] for position in line) for line in LINES]
        new_energy = sum((line_sum - 505) ** 2 for line_sum in recalculated)
        self.assertEqual(sums, recalculated)
        self.assertEqual(energy + delta, new_energy)

    def test_constrained_initial_state_keeps_all_fixed_cells(self) -> None:
        cells, _, _ = _initial_state(random.Random(505), CENTRAL_BLOCK_FIXED_CELLS)
        self.assertEqual(tuple(cells[:10]), PI_PAIRS)
        self.assertEqual(set(cells), set(range(1, 101)))
        for position, value in CENTRAL_BLOCK_FIXED_CELLS.items():
            self.assertEqual(cells[position], value)

    def test_archived_constrained_solution_keeps_fixed_cells(self) -> None:
        path = (
            Path(__file__).resolve().parents[1]
            / "results"
            / "solution_central_block_seed_505.json"
        )
        grid = json.loads(path.read_text(encoding="utf-8"))["grid"]
        for position, value in CENTRAL_BLOCK_FIXED_CELLS.items():
            self.assertEqual(grid[position // 10][position % 10], value)


if __name__ == "__main__":
    unittest.main()
