"""Validation d'un candidat carré magique normal pour l'Amorce 505."""

from collections.abc import Sequence

from .core import MAGIC_CONSTANT, ORDER, PI_PAIRS


def validation_errors(grid: Sequence[Sequence[int]]) -> list[str]:
    """Retourne toutes les violations constatées, ou une liste vide."""
    errors: list[str] = []

    if len(grid) != ORDER or any(len(row) != ORDER for row in grid):
        return [f"La grille doit avoir exactement {ORDER} lignes de {ORDER} valeurs."]

    values = [value for row in grid for value in row]
    expected = set(range(1, ORDER * ORDER + 1))
    if set(values) != expected or len(values) != len(set(values)):
        errors.append("La grille doit contenir chaque entier de 1 à 100 exactement une fois.")

    if tuple(grid[0]) != PI_PAIRS:
        errors.append("La première ligne ne correspond pas à l'amorce décimale de π.")

    for index, row in enumerate(grid, start=1):
        if sum(row) != MAGIC_CONSTANT:
            errors.append(f"La ligne {index} ne somme pas à {MAGIC_CONSTANT}.")

    for column in range(ORDER):
        if sum(grid[row][column] for row in range(ORDER)) != MAGIC_CONSTANT:
            errors.append(f"La colonne {column + 1} ne somme pas à {MAGIC_CONSTANT}.")

    if sum(grid[index][index] for index in range(ORDER)) != MAGIC_CONSTANT:
        errors.append(f"La diagonale principale ne somme pas à {MAGIC_CONSTANT}.")
    if sum(grid[index][ORDER - 1 - index] for index in range(ORDER)) != MAGIC_CONSTANT:
        errors.append(f"La diagonale secondaire ne somme pas à {MAGIC_CONSTANT}.")

    return errors


def is_valid(grid: Sequence[Sequence[int]]) -> bool:
    """Indique si ``grid`` est une solution complète de l'Amorce 505."""
    return not validation_errors(grid)

