# 🌊 Ocean Pi

Exploration statistique des décimales de π — fréquences des chiffres, paires, triplets et quadruplets.

## Objectif

Ce projet analyse la distribution des séquences de chiffres dans les décimales de π, en testant empiriquement l'hypothèse de **normalité** : chaque séquence de longueur *n* devrait apparaître avec une fréquence de 1/10ⁿ.

L'exploration est menée sur jusqu'à **100 millions de décimales**, avec deux méthodes de lecture :
- **Fenêtre glissante** — toutes les séquences se chevauchant
- **Fenêtre fixe** — séquences non chevauchantes

## Structure du projet

```
ocean-pi/
├── README.md
├── scripts/
│   ├── 01_chiffres.py       # Fréquence des chiffres 0-9
│   ├── 02_paires.py         # Fréquence des paires 00-99
│   ├── 03_triplets.py       # Fréquence des triplets 000-999
│   ├── 04_quadruplets.py    # Fréquence des quadruplets 0000-9999
│   └── 05_resistants.py     # Analyse des séquences résistantes
├── data/
│   ├── ocean_pi_02_paires.csv
│   ├── ocean_pi_03_triplets.csv
│   └── ocean_pi_04_quadruplets.csv
└── results/
    ├── ocean_pi_02_paires.png
    ├── ocean_pi_03_triplets.png
    ├── ocean_pi_04_quadruplets.png
    └── ocean_pi_resistants_quads.png
```

## Installation

```bash
pip install mpmath matplotlib numpy pandas scipy
```

## Utilisation

Les scripts sont numérotés et s'exécutent dans l'ordre :

```bash
python scripts/01_chiffres.py
python scripts/02_paires.py
python scripts/03_triplets.py
python scripts/04_quadruplets.py
python scripts/05_resistants.py
```

Le paramètre `NB_DECIMALES` en tête de chaque script permet d'ajuster la profondeur d'analyse.

## Résultats principaux

### Convergence vers la normalité

| Niveau | Séquences | Écart min/max observé | Décimales analysées |
|--------|-----------|----------------------|---------------------|
| Chiffres | 10 | ~0.4% | 10 000 000 |
| Paires | 100 | ~0.01% | 10 000 000 |
| Triplets | 1 000 | ~0.002% | 100 000 000 |
| Quadruplets | 10 000 | ~0.0007% | 100 000 000 |

Les écarts se resserrent régulièrement à chaque niveau, conformément à la loi des grands nombres.

### Séquences résistantes

Certaines séquences présentent des écarts persistants à travers les niveaux d'analyse :

**Séquences sous-représentées (résistants bas) :**
- Triplet `478` → fréquence moyenne 0.09901% (théorique : 0.1%)
- Triplet `972` → fréquence moyenne 0.09915%
- Quadruplet `2280` → 9 618 occurrences (attendu : 10 000)

**Séquences sur-représentées (résistants hauts) :**
- Triplet `941` → fréquence moyenne 0.10092%
- Triplet `577` → fréquence moyenne 0.10091%
- Quadruplet `7017` → 10 416 occurrences (attendu : 10 000)

### Observation clé

Les résistants se **transmettent** : les quadruplets contenant un triplet résistant héritent statistiquement de son biais. Cette persistance hiérarchique mérite une analyse approfondie sur un plus grand nombre de décimales.

### Distribution statistique

L'histogramme des fréquences des quadruplets suit une **loi normale** (σ = 0.000099%) centrée sur la valeur théorique, ce qui constitue une validation empirique de la normalité de π sur 100 millions de décimales.

## Pistes d'exploration futures

- Étendre l'analyse aux quintuplets et au-delà (1 milliard de décimales)
- Tester la persistance des résistants sur des corpus plus larges
- Comparer les résistants de π avec ceux d'autres constantes (e, √2, φ)
- Analyser la position d'apparition des séquences résistantes

## Références

- [Pi Search Page](https://www.angio.net/pi/) — recherche de séquences dans π
- Bailey, D.H. et al. — *On the normality of arithmetic constants* (2012)
- Mpmath documentation — https://mpmath.org

## Licence

MIT — libre d'utilisation et de modification.
