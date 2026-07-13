"""Recuit simulé pour le carré magique contraint Amorce 505.

La solution publiée n'est jamais lue par ce module. Chaque essai part de la
première ligne imposée, suivie d'une permutation aléatoire des 90 autres
entiers.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import exp
import random
from time import perf_counter
from typing import Callable

from .core import MAGIC_CONSTANT, ORDER, PI_PAIRS

CELL_COUNT = ORDER * ORDER
MOVABLE_START = ORDER


def _line_positions() -> tuple[tuple[int, ...], ...]:
    """Construit les 21 contraintes non triviales de la grille."""
    rows = [tuple(range(row * ORDER, (row + 1) * ORDER)) for row in range(1, ORDER)]
    columns = [tuple(range(column, CELL_COUNT, ORDER)) for column in range(ORDER)]
    main_diagonal = tuple(index * (ORDER + 1) for index in range(ORDER))
    other_diagonal = tuple((index + 1) * (ORDER - 1) for index in range(ORDER))
    return tuple(rows + columns + [main_diagonal, other_diagonal])


LINES = _line_positions()
POSITION_LINES = tuple(
    tuple(line_id for line_id, positions in enumerate(LINES) if position in positions)
    for position in range(CELL_COUNT)
)
POSITION_LINE_SETS = tuple(frozenset(lines) for lines in POSITION_LINES)


def _energy(line_sums: list[int]) -> int:
    return sum((line_sum - MAGIC_CONSTANT) ** 2 for line_sum in line_sums)


def _initial_state(rng: random.Random) -> tuple[list[int], list[int], int]:
    remaining = [value for value in range(1, CELL_COUNT + 1) if value not in PI_PAIRS]
    rng.shuffle(remaining)
    cells = list(PI_PAIRS) + remaining
    line_sums = [sum(cells[position] for position in positions) for positions in LINES]
    return cells, line_sums, _energy(line_sums)


def _swap_delta(
    cells: list[int], line_sums: list[int], first: int, second: int
) -> tuple[int, tuple[tuple[int, int], ...]]:
    """Calcule exactement l'effet d'un échange sur les seules sommes touchées."""
    first_value, second_value = cells[first], cells[second]
    first_lines = POSITION_LINE_SETS[first]
    second_lines = POSITION_LINE_SETS[second]
    changes: list[tuple[int, int]] = []
    delta = 0

    for line_id in first_lines ^ second_lines:
        change = second_value - first_value if line_id in first_lines else first_value - second_value
        old_sum = line_sums[line_id]
        new_sum = old_sum + change
        delta += (new_sum - MAGIC_CONSTANT) ** 2 - (old_sum - MAGIC_CONSTANT) ** 2
        changes.append((line_id, change))

    return delta, tuple(changes)


@dataclass(frozen=True)
class AnnealingResult:
    grid: list[list[int]]
    energy: int
    steps: int
    restart: int
    seed: int
    elapsed_seconds: float

    @property
    def solved(self) -> bool:
        return self.energy == 0


def solve(
    *,
    seed: int = 505,
    max_steps: int = 2_000_000,
    restarts: int = 8,
    start_temperature: float = 20_000.0,
    end_temperature: float = 0.05,
    candidates: int = 4,
    progress: Callable[[int, int, int], None] | None = None,
) -> AnnealingResult:
    """Cherche un carré magique sans consulter la solution de référence.

    ``candidates`` mutations aléatoires sont évaluées à chaque étape et la
    meilleure est soumise au critère de Metropolis. Cette sélection accélère
    la descente tout en conservant la possibilité d'accepter une dégradation.
    """
    if max_steps < 1 or restarts < 1 or candidates < 1:
        raise ValueError("max_steps, restarts et candidates doivent être positifs.")
    if not (start_temperature > end_temperature > 0):
        raise ValueError("Les températures doivent vérifier début > fin > 0.")

    started = perf_counter()
    master_rng = random.Random(seed)
    best_cells: list[int] | None = None
    best_energy = 10**30
    best_steps = 0
    best_restart = 0
    cooling = (end_temperature / start_temperature) ** (1.0 / max_steps)

    for restart in range(1, restarts + 1):
        rng = random.Random(master_rng.getrandbits(64))
        cells, line_sums, energy = _initial_state(rng)
        temperature = start_temperature

        for step in range(1, max_steps + 1):
            proposal = None
            for _ in range(candidates):
                first = rng.randrange(MOVABLE_START, CELL_COUNT)
                second = rng.randrange(MOVABLE_START, CELL_COUNT - 1)
                if second >= first:
                    second += 1
                delta, changes = _swap_delta(cells, line_sums, first, second)
                if proposal is None or delta < proposal[0]:
                    proposal = (delta, first, second, changes)

            assert proposal is not None
            delta, first, second, changes = proposal
            if delta <= 0 or rng.random() < exp(-delta / temperature):
                cells[first], cells[second] = cells[second], cells[first]
                for line_id, change in changes:
                    line_sums[line_id] += change
                energy += delta

                if energy < best_energy:
                    best_cells = cells.copy()
                    best_energy = energy
                    best_steps = step
                    best_restart = restart
                    if progress is not None:
                        progress(restart, step, energy)
                    if energy == 0:
                        elapsed = perf_counter() - started
                        grid = [cells[index : index + ORDER] for index in range(0, CELL_COUNT, ORDER)]
                        return AnnealingResult(grid, 0, step, restart, seed, elapsed)

            temperature *= cooling

    assert best_cells is not None
    elapsed = perf_counter() - started
    grid = [best_cells[index : index + ORDER] for index in range(0, CELL_COUNT, ORDER)]
    return AnnealingResult(grid, best_energy, best_steps, best_restart, seed, elapsed)
