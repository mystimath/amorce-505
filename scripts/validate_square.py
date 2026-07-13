"""Valide un carré Amorce 505 stocké au format JSON."""

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from amorce505.validate import validation_errors  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=ROOT / "data" / "amorce_505.json")
    args = parser.parse_args()
    document = json.loads(args.path.read_text(encoding="utf-8"))
    errors = validation_errors(document["grid"])
    if errors:
        for error in errors:
            print(f"ERREUR: {error}")
        return 1
    print(f"Carré valide : {args.path}")
    print("100 entiers distincts de 1 à 100.")
    print("10 lignes, 10 colonnes et 2 diagonales de somme 505.")
    print("Première ligne conforme aux vingt premières décimales de pi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
