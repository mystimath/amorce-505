"""Recherche une Amorce 505 personnalisée par une date placée au centre."""

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from amorce505.anneal import solve  # noqa: E402
from amorce505.constraints import (  # noqa: E402
    CENTRAL_BLOCK_LINE_WEIGHTS,
    birth_date_fixed_cells,
    parse_birth_date,
)
from amorce505.validate import validation_errors  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=505)
    parser.add_argument(
        "--date",
        default="12/06/1969",
        help="date centrale au format JJ/MM/AAAA (défaut : 12/06/1969)",
    )
    parser.add_argument("--steps", type=int, default=500_000)
    parser.add_argument("--restarts", type=int, default=8)
    parser.add_argument("--candidates", type=int, default=4)
    parser.add_argument("--start-temperature", type=float, default=20_000.0)
    parser.add_argument("--end-temperature", type=float, default=0.05)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    try:
        fixed_cells = birth_date_fixed_cells(args.date)
        parsed_date = parse_birth_date(args.date)
    except ValueError as error:
        parser.error(str(error))

    last_reported = None

    def report(restart: int, step: int, energy: int) -> None:
        nonlocal last_reported
        band = energy.bit_length()
        if not args.quiet and band != last_reported:
            print(f"redémarrage={restart} étape={step:,} énergie={energy:,}")
            last_reported = band

    result = solve(
        seed=args.seed,
        max_steps=args.steps,
        restarts=args.restarts,
        candidates=args.candidates,
        start_temperature=args.start_temperature,
        end_temperature=args.end_temperature,
        fixed_cells=fixed_cells,
        line_weights=CENTRAL_BLOCK_LINE_WEIGHTS,
        progress=report,
    )
    print(
        f"Terminé : énergie={result.energy}, redémarrage={result.restart}, "
        f"étape={result.steps:,}, durée={result.elapsed_seconds:.2f} s"
    )
    for row in result.grid:
        print("|".join(map(str, row)))

    if not result.solved:
        return 2
    errors = validation_errors(result.grid)
    if errors:
        raise RuntimeError("Énergie nulle mais validation en échec: " + "; ".join(errors))
    for position, expected in fixed_cells.items():
        actual = result.grid[position // 10][position % 10]
        if actual != expected:
            raise RuntimeError(f"Contrainte perdue en position {position}: {actual} != {expected}")

    if args.output:
        document = {
            "id": f"amorce-505-date-{parsed_date.isoformat()}-seed-{args.seed}",
            "method": "simulated_annealing",
            "encoded_date": parsed_date.isoformat(),
            "seed": args.seed,
            "steps": result.steps,
            "restart": result.restart,
            "elapsed_seconds": result.elapsed_seconds,
            "start_temperature": args.start_temperature,
            "end_temperature": args.end_temperature,
            "fixed_cells_one_based": [
                {"row": position // 10 + 1, "column": position % 10 + 1, "value": value}
                for position, value in fixed_cells.items()
            ],
            "grid": result.grid,
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
        print(f"Solution écrite dans {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
