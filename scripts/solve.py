"""Recherche une nouvelle solution de l'Amorce 505 par recuit simulé."""

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from amorce505.anneal import solve  # noqa: E402
from amorce505.validate import validation_errors  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=505)
    parser.add_argument("--steps", type=int, default=2_000_000)
    parser.add_argument("--restarts", type=int, default=8)
    parser.add_argument("--candidates", type=int, default=4)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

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
        progress=report,
    )
    print(
        f"Terminé : énergie={result.energy}, redémarrage={result.restart}, "
        f"étape={result.steps:,}, durée={result.elapsed_seconds:.2f} s"
    )
    for row in result.grid:
        print("|".join(map(str, row)))

    if result.solved:
        errors = validation_errors(result.grid)
        if errors:
            raise RuntimeError("Énergie nulle mais validation en échec: " + "; ".join(errors))
        if args.output:
            document = {
                "id": f"amorce-505-generated-seed-{args.seed}",
                "method": "simulated_annealing",
                "seed": args.seed,
                "steps": result.steps,
                "restart": result.restart,
                "elapsed_seconds": result.elapsed_seconds,
                "grid": result.grid,
            }
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
            print(f"Solution écrite dans {args.output}")
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
