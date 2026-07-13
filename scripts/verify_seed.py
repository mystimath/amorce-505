"""Vérifie l'observation numérique qui définit l'Amorce 505."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from amorce505.core import MAGIC_CONSTANT, PI_PAIRS, seed_is_valid  # noqa: E402


if __name__ == "__main__":
    if not seed_is_valid():
        raise SystemExit("Échec de la vérification de l'Amorce 505.")
    print("Paires :", " ".join(map(str, PI_PAIRS)))
    print("Somme  :", sum(PI_PAIRS))
    print("Constante magique d'ordre 10 :", MAGIC_CONSTANT)
    print("Observation vérifiée.")

