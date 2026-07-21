# Architecture — Amorce 505

```text
data/problem*.json → contraintes → recuit / solveur → results/*.json
                         ↓
                    validation indépendante → tests et paper/
```

- `src/amorce505/core.py` porte le modèle et les invariants ; `constraints.py`
  les contraintes ; `anneal.py` la recherche ; `validate.py` le contrôle.
- `scripts/verify_seed.py` et `scripts/validate_square.py` sont les entrées de
  vérification ; `scripts/build_paper.ps1` produit le document.
- `data/` contient les entrées et le témoin de référence ; `results/` les
  sorties reproduites. Les sources du papier vivent dans `paper/`.

Le README et les tests sont les références d'usage ; ce document décrit les
frontières, sans dupliquer le protocole scientifique.
