# Consignes locales — Amorce 505

Ce dépôt est un paquet de construction et de reproductibilité. Lire
`README.md` avant toute modification ; le carré de référence est dans
`data/amorce_505.json`.

- Le cœur est dans `src/amorce505/`; les commandes reproductibles dans
  `scripts/`; les tests dans `tests/`.
- Une modification de contrainte ou de validation doit être couverte par un
  test et validée par le script ciblé.
- Ne pas remplacer les fichiers de `results/` ou `data/` sans demande explicite
  et vérification de la provenance.
- `paper/` est le manuscrit : reconstruire seulement si son contenu change.
- Éviter les relances longues de recuit sans objectif, graine et budget définis.
