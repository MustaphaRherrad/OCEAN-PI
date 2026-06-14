# 🌊 Ocean Pi

Exploration statistique des décimales de π — étude empirique de la normalité et découverte d'une hiérarchie de séquences résistantes.

## Objectif

Ce projet analyse la distribution des séquences de chiffres dans les décimales de π sur **1 milliard de décimales**, en testant empiriquement l'hypothèse de **normalité** : chaque séquence de longueur *n* devrait apparaître avec une fréquence de 1/10ⁿ.

L'exploration met en évidence un phénomène original : certaines séquences sous ou sur-représentées (**résistants**) transmettent leur biais à leurs séquences filles de niveau supérieur, formant une **hiérarchie de résistants**.

---

## Structure du projet

```
ocean-pi/
├── README.md
├── scripts/
│   ├── 01_chiffres.py                  # Fréquence des chiffres 0-9
│   ├── 02_paires.py                    # Fréquence des paires 00-99
│   ├── 03_triplets.py                  # Fréquence des triplets 000-999
│   ├── 04_quadruplets.py               # Fréquence des quadruplets 0000-9999
│   ├── 05_quintuplets.py               # Fréquence des quintuplets
│   ├── 05_resistants.py                # Identification des résistants
│   └── 06_nuit_v2.py                   # Quintuplets + Sextuplets — 1 milliard
├── data/
│   ├── ocean_pi_02_paires.csv
│   ├── ocean_pi_03_triplets.csv
│   ├── ocean_pi_04_quadruplets.csv
│   ├── ocean_pi_06_quintuplets_1B.csv
│   └── ocean_pi_06_sextuplets_1B.csv
└── results/
    ├── ocean_pi_02_paires.png
    ├── ocean_pi_03_triplets.png
    ├── ocean_pi_04_quadruplets.png
    ├── ocean_pi_05_quintuplets.png
    └── ocean_pi_06_synthese_1B.png
```

---

## Installation

```bash
pip install mpmath matplotlib numpy pandas scipy requests
```

---

## Utilisation

### 1. Télécharger les décimales de Pi

```bash
python scripts/telecharger_pi.py
# Choisir option 1 : 1 milliard depuis MIT
# Génère : pi_decimales.txt (~1 GB)
```

### 2. Lancer les analyses dans l'ordre

```bash
python scripts/01_chiffres.py
python scripts/02_paires.py
python scripts/03_triplets.py
python scripts/04_quadruplets.py
python scripts/05_quintuplets.py
python scripts/05_resistants.py
python scripts/06_nuit_v2.py
```

Le paramètre `NB_DECIMALES` en tête de chaque script permet d'ajuster la profondeur d'analyse.

---

## Résultats

### Convergence vers la normalité

| Niveau | Séquences | Écart min/max | Décimales |
|--------|-----------|---------------|-----------|
| Chiffres (n=1) | 10 | ~0.400% | 10 000 000 |
| Paires (n=2) | 100 | ~0.010% | 10 000 000 |
| Triplets (n=3) | 1 000 | ~0.002% | 100 000 000 |
| Quadruplets (n=4) | 10 000 | ~0.0007% | 100 000 000 |
| Quintuplets (n=5) | 100 000 | ~0.0001% | 1 000 000 000 |
| Sextuplets (n=6) | 1 000 000 | ~0.00003% | 1 000 000 000 |

Les écarts se resserrent régulièrement à chaque niveau, conformément à la loi des grands nombres. La distribution des fréquences suit une **loi normale** à chaque niveau, validant empiriquement la normalité de π.

---

### Séquences résistantes

Certaines séquences présentent des écarts persistants. Voici les plus notables :

**Sous-représentées (résistants bas) :**

| Séquence | Niveau | Occurrences | Fréquence | Théorique |
|----------|--------|-------------|-----------|-----------|
| 478 | 3 | 99 006 / 100M | 0.09901% | 0.1% |
| 2280 | 4 | 9 618 / 100M | 0.009618% | 0.01% |
| 74649 | 5 | 9 486 / 1B | 0.000949% | 0.001% |
| 161759 | 6 | 850 / 1B | 0.000085% | 0.0001% |

**Sur-représentées (résistants hauts) :**

| Séquence | Niveau | Occurrences | Fréquence | Théorique |
|----------|--------|-------------|-----------|-----------|
| 941 | 3 | 100 917 / 100M | 0.10092% | 0.1% |
| 7017 | 4 | 10 416 / 100M | 0.010416% | 0.01% |
| 16939 | 5 | 10 436 / 1B | 0.001044% | 0.001% |
| 813824 | 6 | 1 171 / 1B | 0.000117% | 0.0001% |

---

### Hiérarchie des résistants — observation principale

Les séquences résistantes transmettent leur biais à leurs séquences filles :

| Niveau origine | Persistance → niv.5 | Persistance → niv.6 |
|---------------|---------------------|---------------------|
| Résistants niv.3 | 60% | 60% |
| Résistants niv.4 | 80% | 80% |
| Résistants niv.5 | 100% | 60% |

**Observation clé :** plus la séquence résistante est récente (niveau élevé), plus elle persiste dans ses séquences filles. Cette décroissance de persistance avec la distance générationnelle suggère une **mémoire locale** dans les décimales de π — les anomalies récentes persistent, les anciennes s'effacent progressivement.

Cette hiérarchie de résistants n'a pas été documentée dans la littérature existante, qui analyse les niveaux indépendamment sans chercher de liens inter-niveaux.

---

### Distribution statistique

L'histogramme des fréquences suit une **loi normale** à chaque niveau :

| Niveau | σ observé |
|--------|-----------|
| Paires | ~0.000099% |
| Triplets | ~0.0000316% |
| Quadruplets | ~0.0000099% |
| Quintuplets | ~0.0000032% |
| Sextuplets | ~0.0000010% |

σ décroît d'un facteur ~√10 à chaque niveau — cohérent avec la loi des grands nombres.

---

## Pistes d'exploration futures

- Segmentation par blocs de 250M pour étudier la distribution spatiale des résistants
- Extension aux septuplets et au-delà
- Comparaison des résistants de π avec ceux de e, √2, φ
- Test statistique formel (chi-carré) de la persistance hiérarchique

---

## Références

- Bailey, D.H. et al. — *On the normality of arithmetic constants* (2012)
- Mpmath documentation — https://mpmath.org
- Pi Search Page — https://www.angio.net/pi/
- Source des décimales (1 milliard) — https://stuff.mit.edu/afs/sipb/contrib/pi/pi-billion.txt

---

## Licence

MIT — libre d'utilisation et de modification.
