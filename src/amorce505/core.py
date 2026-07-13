"""Définition mathématique minimale de l'Amorce 505."""

ORDER = 10
PI_DECIMAL_PREFIX = "14159265358979323846"
PI_PAIRS = (14, 15, 92, 65, 35, 89, 79, 32, 38, 46)


def magic_constant(order: int) -> int:
    """Retourne la constante d'un carré magique normal d'ordre ``order``."""
    if order < 1:
        raise ValueError("L'ordre doit être un entier strictement positif.")
    return order * (order * order + 1) // 2


MAGIC_CONSTANT = magic_constant(ORDER)


def pairs_from_decimal_prefix(prefix: str) -> tuple[int, ...]:
    """Découpe une chaîne de longueur paire en paires décimales successives."""
    if len(prefix) % 2:
        raise ValueError("Le préfixe doit contenir un nombre pair de chiffres.")
    if not prefix.isdecimal():
        raise ValueError("Le préfixe ne doit contenir que des chiffres décimaux.")
    return tuple(int(prefix[index : index + 2]) for index in range(0, len(prefix), 2))


def seed_is_valid() -> bool:
    """Vérifie l'identité numérique à l'origine du projet."""
    return (
        pairs_from_decimal_prefix(PI_DECIMAL_PREFIX) == PI_PAIRS
        and len(PI_PAIRS) == ORDER
        and sum(PI_PAIRS) == MAGIC_CONSTANT
    )

