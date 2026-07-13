"""Jeux de contraintes nommés du projet Amorce 505."""

from .core import ORDER


def position(row: int, column: int) -> int:
    """Convertit une ligne et une colonne humaines (à partir de 1) en indice."""
    if not (1 <= row <= ORDER and 1 <= column <= ORDER):
        raise ValueError("La ligne et la colonne doivent être comprises entre 1 et 10.")
    return (row - 1) * ORDER + column - 1


CENTRAL_BLOCK_FIXED_CELLS = {
    position(5, 5): 12,
    position(5, 6): 6,
    position(6, 5): 19,
    position(6, 6): 69,
}

# Les 19 premières contraintes sont les lignes et colonnes ; les deux dernières
# sont les diagonales, renforcées pour éviter qu'elles restent seules imparfaites.
CENTRAL_BLOCK_LINE_WEIGHTS = (1,) * 19 + (4, 4)
