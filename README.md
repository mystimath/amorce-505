# Amorce 505

**Auteur :** Mustapha Rherrad — Chercheur indépendant, MystiMath<br>
**Contact :** <contact@mystimath.org><br>
**ORCID :** <https://orcid.org/0009-0003-5681-6412>

**Amorce 505** est un projet de mathématiques récréatives consacré à la
construction d'un carré magique normal d'ordre 10 dont la première ligne est
imposée par les vingt premières décimales de π, regroupées deux par deux :

```text
14  15  92  65  35  89  79  32  38  46
```

Ces dix nombres ont pour somme 505, qui est précisément la constante magique
d'un carré normal d'ordre 10 :

```text
14 + 15 + 92 + 65 + 35 + 89 + 79 + 32 + 38 + 46 = 505
M = n(n² + 1) / 2 = 10(10² + 1) / 2 = 505
```

Le dépôt a vocation à réunir :

- la définition vérifiable du problème ;
- le carré construit par recuit simulé ;
- le code de construction et de validation ;
- une note de recherche reproductible ;
- les métadonnées nécessaires à un archivage Zenodo.

La solution construite par Mustapha Rherrad est conservée dans
`data/amorce_505.json`. Elle est lisible par une machine et validable
indépendamment du programme de recherche.

## Vérifier l'observation initiale

Le projet ne dépend que de Python pour cette première vérification :

```bash
python scripts/verify_seed.py
python scripts/validate_square.py
```

Les tests peuvent être lancés avec :

```bash
python -m unittest discover -s tests
```

## État du dépôt

Le carré témoin et un recuit simulé indépendant sont en place. Le solveur ne
lit pas le carré publié : il repart de la seule première ligne imposée et d'une
permutation aléatoire des autres nombres.

```bash
python scripts/solve.py --seed 505 --steps 100000 --restarts 1 \
  --output results/solution_seed_505.json
```

Avec Python 3.11, la graine 505 et ces paramètres, une solution indépendante
a été atteinte au premier essai à l'étape 85 892. Le fichier produit est
conservé dans `results/solution_seed_505.json`.

## Personnaliser le carré avec une date

Un second solveur place une date au centre du carré. La date de Mustapha
Rherrad, le 12 juin 1969, est encodée ainsi :

```text
ligne 5, colonne 5 = 12    ligne 5, colonne 6 = 6
ligne 6, colonne 5 = 19    ligne 6, colonne 6 = 69
```

Il se lance indépendamment du solveur initial :

```bash
python scripts/solve_constrained.py --seed 505 --steps 500000 --restarts 8 \
  --candidates 4 --date 12/06/1969 \
  --output results/solution_central_block_seed_505.json
```

Une autre personne peut remplacer la date :

```bash
python scripts/solve_constrained.py --date JJ/MM/AAAA
```

L'encodage direct n'est pas possible pour toutes les dates. Les quatre
composantes `jour, mois, siècle, année` doivent être non nulles, distinctes et
absentes de la première ligne imposée. Le programme contrôle également que la
date existe réellement et explique toute incompatibilité avant de lancer le
calcul.

La solution personnelle archivée a été atteinte au troisième redémarrage, à l'étape
411 170. Les diagonales ont un poids de 4 dans l'énergie afin qu'elles ne
restent pas les dernières contraintes imparfaites. Ce poids guide uniquement
la recherche : une solution n'est acceptée que lorsque toutes les lignes,
colonnes et diagonales somment exactement à 505.

## Citation et archivage

Une version figée du dépôt pourra être déposée sur Zenodo. Le DOI attribué à la
première release stable sera ensuite ajouté ici et dans `CITATION.cff`.
