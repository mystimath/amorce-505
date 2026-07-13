"""Jeux de contraintes nommés du projet Amorce 505."""

from datetime import date

from .core import ORDER
from .core import PI_PAIRS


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


def parse_birth_date(value: str) -> date:
    """Analyse une date au format français JJ/MM/AAAA."""
    try:
        day_text, month_text, year_text = value.split("/")
        day, month, year = int(day_text), int(month_text), int(year_text)
        if len(year_text) != 4:
            raise ValueError
        return date(year, month, day)
    except (TypeError, ValueError) as error:
        raise ValueError("La date doit être une date réelle au format JJ/MM/AAAA.") from error


def birth_date_values(value: str) -> tuple[int, int, int, int]:
    """Encode JJ/MM/AAAA sous la forme JJ, MM, AA, AA."""
    parsed = parse_birth_date(value)
    values = (parsed.day, parsed.month, parsed.year // 100, parsed.year % 100)
    if 0 in values:
        raise ValueError(
            "Cette date produit la valeur 0, absente d'un carré normal utilisant 1 à 100."
        )
    if len(set(values)) != 4:
        raise ValueError(
            "Cette date répète une composante centrale ; les 100 valeurs doivent être uniques."
        )
    conflicts = sorted(set(values) & set(PI_PAIRS))
    if conflicts:
        raise ValueError(
            "Cette date réutilise une valeur déjà fixée dans l'amorce de pi : "
            + ", ".join(map(str, conflicts))
            + "."
        )
    return values


def birth_date_fixed_cells(value: str) -> dict[int, int]:
    """Place les quatre composantes d'une date dans le bloc central 2 x 2."""
    positions = (position(5, 5), position(5, 6), position(6, 5), position(6, 6))
    return dict(zip(positions, birth_date_values(value)))
