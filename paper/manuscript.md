---
title: "Amorce 505 : construction reproductible d'un carré magique normal d'ordre 10 amorcé par les décimales de π"
subtitle: "Une variante personnalisée par une date au centre"
author:
  - name: "Mustapha Rherrad"
    affiliation: "Chercheur indépendant, MystiMath"
    email: "contact@mystimath.org"
    orcid: "0009-0003-5681-6412"
date: "2026"
lang: fr-FR
keywords:
  - carré magique
  - pi
  - recuit simulé
  - optimisation combinatoire
  - mathématiques récréatives
---

**Mustapha Rherrad**<br>
Chercheur indépendant, MystiMath<br>
Contact : <contact@mystimath.org><br>
ORCID : <https://orcid.org/0009-0003-5681-6412><br>
DOI : <https://doi.org/10.5281/zenodo.21344638>

# Résumé

Les vingt premières décimales de π, regroupées en dix paires successives,
donnent les nombres 14, 15, 92, 65, 35, 89, 79, 32, 38 et 46. Leur somme vaut
505, qui est précisément la constante magique d'un carré normal d'ordre 10.
Cette coïncidence conduit au problème constructif suivant : peut-on disposer
les entiers de 1 à 100 dans un carré magique 10 × 10 tout en imposant ces dix
nombres, dans cet ordre, sur la première ligne ? Cette note présente une
solution historique du problème, puis une méthode reproductible fondée sur une
variante du recuit simulé. Une seconde construction, appelée ici *Carré
Rherrad*, fixe en outre les quatre cases centrales à 12, 6, 19 et 69 afin
d'encoder la date de naissance de l'auteur, le 12 juin 1969. Les programmes,
les paramètres, les grilles obtenues et un validateur indépendant sont fournis
dans un dépôt public. Le résultat est constructif et récréatif : aucune
structure particulière des décimales de π ni aucune propriété de récurrence
n'en est déduite.

**Mots-clés :** carré magique normal, π, recuit simulé, optimisation
combinatoire, reproductibilité, mathématiques récréatives.

# Abstract

The first twenty decimal digits of π, grouped into ten consecutive pairs,
produce the numbers 14, 15, 92, 65, 35, 89, 79, 32, 38, and 46. Their sum is
505, exactly the magic constant of a normal magic square of order 10. This
coincidence suggests a constructive question: can the integers from 1 to 100
be arranged in a 10 × 10 magic square while keeping these ten numbers, in this
order, as its first row? This note presents an early solution to the problem
and a reproducible method based on a simulated-annealing variant. A second
construction, referred to as the *Rherrad Square*, additionally fixes the four
central cells to 12, 6, 19, and 69, thereby encoding the author's birth date,
12 June 1969. The source code, parameters, generated grids, and an independent
validator are made publicly available. The contribution is constructive and
recreational; it does not imply any special structure or recurrence property
in the decimal expansion of π.

**Keywords:** normal magic square, π, simulated annealing, combinatorial
optimization, reproducibility, recreational mathematics.

# 1. Introduction

Un carré magique normal d'ordre $n$ est une grille $n \times n$ contenant une
fois chacun des entiers de 1 à $n^2$, de telle sorte que chaque ligne, chaque
colonne et les deux diagonales principales possèdent la même somme. Cette somme,
appelée constante magique, est nécessairement

$$
M_n = \frac{n(n^2+1)}{2}.
$$

Pour $n=10$, on obtient

$$
M_{10} = \frac{10(10^2+1)}{2}=505.
$$

Vers 2012–2013, en observant les premières décimales de π, l'auteur a regroupé
les vingt premiers chiffres situés après la virgule en paires consécutives :

```text
π = 3,14159265358979323846…
       14 15 92 65 35 89 79 32 38 46
```

Or,

$$
14+15+92+65+35+89+79+32+38+46=505.
$$

Les dix paires forment donc déjà une ligne admissible d'un carré magique
normal d'ordre 10 : elles sont distinctes, appartiennent à l'intervalle
$[1,100]$ et leur somme est la constante recherchée. Cette observation a
motivé une question simple à énoncer mais difficile à résoudre par exploration
directe : compléter les 90 cases restantes avec tous les autres entiers de 1 à
100.

De premières tentatives en C++ n'ont pas abouti à une construction. Plus d'une
décennie après l'observation initiale, une recherche en Python fondée sur le
recuit simulé a permis d'obtenir une solution. Le présent travail vise à fixer
précisément le problème, conserver la grille obtenue et proposer une procédure
publique capable de retrouver indépendamment une solution.

# 2. Définition du problème Amorce 505

Soit $G=(g_{r,c})$ une matrice $10 \times 10$. Le problème *Amorce 505*
consiste à satisfaire simultanément les conditions suivantes :

1. les cent valeurs de $G$ sont exactement les entiers de 1 à 100, sans
   répétition ;
2. la première ligne est fixée à
   $(14,15,92,65,35,89,79,32,38,46)$ ;
3. chacune des dix lignes et des dix colonnes somme à 505 ;
4. les deux diagonales principales somment à 505.

La première ligne satisfait déjà sa contrainte de somme. Une fois cette ligne
fixée, l'espace brut contient $90!$ permutations possibles des autres valeurs.
Cette taille rend une énumération exhaustive inadaptée. Le but du calcul n'est
pas de démontrer l'unicité — qui n'est ni attendue ni revendiquée — mais de
fournir une preuve constructive d'existence.

# 3. Une première construction

La grille suivante est la solution initialement obtenue par l'auteur :

```text
14  15  92  65  35  89  79  32  38  46
71  24  82  69  88  10   9  56  54  42
87  73  19  72   2  97  41  61  26  27
18  64  99   1  81  23  75  60  77   7
58  50  40  68  48  51  86  20  47  37
39  52  74  94  29  76  21  13  11  96
36  34  16   3  70  30  85  67  80  84
55  44  25  12   4  45  59 100  98  63
49  83  53  93  91  62  17   6  43   8
78  66   5  28  57  22  33  90  31  95
```

La vérification ne repose pas sur une inspection visuelle. Le fichier
`data/amorce_505.json` conserve la grille et le programme
`scripts/validate_square.py` contrôle indépendamment sa forme, l'ensemble de
ses valeurs, sa première ligne et ses 22 sommes magiques.

# 4. Recherche reproductible par recuit simulé

## 4.1 Représentation d'un état

Un état est une permutation des entiers de 1 à 100 dont la première ligne reste
immobile. L'état initial est construit en mélangeant uniformément les 90
valeurs absentes de l'amorce. Cette représentation garantit par construction
deux propriétés : chaque entier apparaît exactement une fois et la première
ligne ne peut jamais être modifiée.

Une mutation échange deux cases mobiles. Elle conserve donc également ces deux
invariants. Seules les sommes des lignes, colonnes ou diagonales passant par les
deux cases doivent être mises à jour.

## 4.2 Fonction d'énergie

Pour une grille $G$, notons $R_r$ la somme de la ligne $r$, $C_c$ la somme de
la colonne $c$, et $D_1,D_2$ les sommes diagonales. La première ligne étant
fixée et déjà correcte, l'énergie utilisée par le solveur libre est

$$
E(G)=\sum_{r=2}^{10}(R_r-505)^2
    +\sum_{c=1}^{10}(C_c-505)^2
    +(D_1-505)^2+(D_2-505)^2.
$$

Cette énergie est un entier positif ou nul. Elle vaut zéro si et seulement si
toutes les sommes encore variables sont exactes. Une énergie nulle ne suffit
toutefois pas à elle seule à publier un résultat : la grille finale est ensuite
soumise au validateur indépendant complet.

## 4.3 Refroidissement et acceptation

Le recuit simulé autorise temporairement certaines dégradations afin de sortir
des minima locaux [1,2]. Si une mutation modifie l'énergie de $\Delta E$, elle
est acceptée systématiquement lorsque $\Delta E\leq 0$, et avec la probabilité

$$
p=\exp\left(-\frac{\Delta E}{T}\right)
$$

lorsque $\Delta E>0$. La température $T$ décroît géométriquement de 20 000 à
0,05 pendant un essai.

L'implémentation emploie une variante heuristique : à chaque étape, quatre
échanges aléatoires sont évalués et le meilleur des quatre est soumis au
critère d'acceptation. Cette sélection accélère la descente, mais signifie que
le programme ne doit pas être confondu avec une simulation physique respectant
strictement une chaîne de Markov canonique. Si aucun état d'énergie nulle n'est
atteint avant la limite d'étapes, le calcul repart d'une nouvelle permutation
aléatoire.

## 4.4 Résultat de reproduction libre

Avec Python 3.11, la graine pseudo-aléatoire 505, 100 000 étapes au maximum, un
seul essai et quatre candidats par étape, le programme atteint une nouvelle
solution à l'étape 85 892. Le temps observé lors de l'exécution archivée est
d'environ 0,74 seconde ; cette durée dépend naturellement de la machine et ne
constitue pas un résultat mathématique.

La grille produite diffère de la construction initiale. Ce fait confirme de
manière constructive que le programme ne recharge pas la solution publiée. La
sortie complète et ses métadonnées sont conservées dans
`results/solution_seed_505.json`.

# 5. Le Carré Rherrad : une signature biographique

La construction a ensuite été personnalisée en imposant les quatre cases
centrales suivantes :

```text
12   6
19  69
```

Lues ligne par ligne, ces valeurs encodent la date de naissance de l'auteur :
12 juin 1969. Elles occupent respectivement les positions $(5,5)$, $(5,6)$,
$(6,5)$ et $(6,6)$, avec une numérotation des lignes et colonnes commençant à
1. La première ligne issue de π et ce bloc central sont tous deux immobiles
pendant la recherche.

Pour éviter que les diagonales, directement touchées par le bloc central, ne
restent les dernières contraintes imparfaites, leur contribution à l'énergie
est multipliée par quatre. Ce poids modifie le chemin de recherche, mais pas la
condition d'arrêt : seule une énergie exactement nulle est acceptée.

Avec la graine 505, 500 000 étapes au maximum par essai, huit essais au maximum
et quatre candidats par étape, une solution est atteinte au troisième essai, à
l'étape 411 170. Le temps observé est d'environ 12,51 secondes.

```text
14  15  92  65  35  89  79  32  38  46
28  61  42  39  66  63  86  17  47  56
83  72  11   2  99  26   5  50  81  76
18  59  44  80  55  16  78  41  85  29
64  40 100   3  12   6  93  90   9  88
77  87  13  68  19  69  21  23  71  57
10  98   4  67  97  52  70  48  58   1
43   8  73  37  82  84  22  95  25  36
94  45  30  91   7  51  27  75  31  54
74  20  96  53  33  49  24  34  60  62
```

Cette grille est appelée ici *Carré Rherrad*. Elle combine une amorce
universelle, issue de π, et une contrainte biographique propre à son auteur.

# 6. Personnalisation par une autre date

Le script contraint accepte l'option `--date JJ/MM/AAAA`. Une date est découpée
en quatre valeurs : jour, mois, siècle et année dans le siècle. Par exemple,
`12/06/1969` devient $(12,6,19,69)$.

Cet encodage direct n'est pas possible pour toutes les dates. Comme la grille
est normale, ses valeurs doivent être comprises entre 1 et 100 et rester
uniques. Le programme refuse donc une date lorsqu'une composante :

- vaut zéro, par exemple l'année 2000 qui produit la composante 00 ;
- est répétée dans les quatre valeurs, par exemple 05/05/1982 ;
- est déjà immobilisée dans la première ligne, par exemple un jour égal à 14
  ou à 15.

Le refus est explicite : aucune transformation silencieuse n'est appliquée à
la date. Une personnalisation universelle pourrait utiliser ultérieurement la
date comme graine déterministe du calcul, mais elle ne constituerait plus un
encodage visuel direct dans le carré.

# 7. Reproductibilité

Le dépôt ne requiert aucune bibliothèque Python externe pour exécuter les
validateurs, les tests et les solveurs. Les commandes principales sont :

```bash
python scripts/verify_seed.py
python scripts/validate_square.py data/amorce_505.json
python -m unittest discover -s tests

python scripts/solve.py \
  --seed 505 --steps 100000 --restarts 1 --candidates 4 \
  --output results/solution_seed_505.json

python scripts/solve_constrained.py \
  --date 12/06/1969 --seed 505 --steps 500000 --restarts 8 \
  --candidates 4 \
  --output results/solution_central_block_seed_505.json
```

Les sommes sont mises à jour de façon incrémentale pendant la recherche, mais
les sorties sont toujours revérifiées depuis la grille complète. Les tests
automatisés contrôlent notamment la constante 505, la découpe des décimales,
le carré historique, le calcul incrémental de l'énergie, la conservation des
cases fixes et le rejet des dates incompatibles.

Le code source, les données structurées et les résultats sont disponibles à
l'adresse suivante :

<https://github.com/mystimath/amorce-505>

DOI réservé pour l'archive Zenodo de la version stable 1.0.0 :
<https://doi.org/10.5281/zenodo.21344638>.

# 8. Portée et limites

L'égalité observée au début de π est exacte, et les carrés présentés sont
valides. En revanche, cette note ne prétend pas que les décimales de π ont été
organisées pour produire un carré magique, ni que l'observation révèle une
structure arithmétique nouvelle.

Il faut également distinguer deux notions de « motif ». La suite exacte des
vingt chiffres initiaux est un mot décimal extrêmement spécifique. La propriété
beaucoup plus large « dix paires dont la somme vaut 505 » concerne au contraire
un grand nombre de suites possibles et ne doit pas être qualifiée d'isolée sans
un protocole statistique préalable. Aucune conclusion de récurrence ou de
non-récurrence n'est donc tirée ici.

Enfin, le recuit simulé est une méthode stochastique. Les graines et paramètres
archivés permettent de reproduire les exécutions décrites avec l'environnement
indiqué, mais d'autres graines peuvent demander davantage d'étapes ou échouer
dans la limite allouée. Un échec de calcul ne démontrerait pas l'inexistence
d'une solution.

# 9. Conclusion

Les vingt premières décimales de π fournissent fortuitement une première ligne
dont la somme est exactement la constante magique d'ordre 10. Cette observation
permet de définir un problème combinatoire autonome : construire un carré
normal 10 × 10 sur les entiers de 1 à 100 avec cette ligne imposée.

Une première grille établit l'existence d'une solution. Le programme public de
recuit simulé en produit une autre à partir d'une permutation aléatoire, ce qui
rend la construction reproductible. L'ajout du bloc central $(12,6;19,69)$
aboutit au Carré Rherrad, objet personnalisé qui associe l'amorce de π à la date
de naissance de l'auteur.

L'intérêt de l'Amorce 505 tient ainsi moins à une hypothèse sur π qu'à la
rencontre entre une coïncidence numérique, un problème de contraintes et une
construction algorithmique vérifiable.

# Remerciements et déclaration d'assistance

La structuration du dépôt, l'implémentation reproductible et la préparation de
ce manuscrit ont bénéficié d'une assistance d'OpenAI Codex, sous la direction
de l'auteur. Les choix mathématiques, les données personnelles publiées et la
validation finale relèvent de l'auteur.

# Références

[1] Metropolis, N., Rosenbluth, A. W., Rosenbluth, M. N., Teller, A. H. et
Teller, E. (1953). “Equation of State Calculations by Fast Computing
Machines.” *The Journal of Chemical Physics*, 21(6), 1087–1092.
<https://doi.org/10.1063/1.1699114>

[2] Kirkpatrick, S., Gelatt, C. D. et Vecchi, M. P. (1983). “Optimization by
Simulated Annealing.” *Science*, 220(4598), 671–680.
<https://doi.org/10.1126/science.220.4598.671>
