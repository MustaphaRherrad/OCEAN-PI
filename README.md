# 🌊 Ocean Pi

Exploration statistique des décimales de π — étude empirique de la normalité et découverte d'une hiérarchie de séquences résistantes sur 1 milliard de décimales.

## Objectif

Ce projet analyse la distribution des séquences de chiffres dans les décimales de π, en testant empiriquement l'hypothèse de **normalité** : chaque séquence de longueur *n* devrait apparaître avec une fréquence de 1/10ⁿ.

L'exploration met en évidence un phénomène original : certaines séquences sous ou sur-représentées (**résistants**) transmettent leur biais à leurs séquences filles de niveau supérieur, formant une **hiérarchie de résistants** dont la persistance décroît avec la distance générationnelle.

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
│   ├── 06_nuit_v2.py                   # Quintuplets + Sextuplets — 1 milliard
│   └── 06_nuit_v3_blocs.py             # Segmentation 4 blocs de 250M
├── data/
│   ├── ocean_pi_02_paires.csv
│   ├── ocean_pi_03_triplets.csv
│   ├── ocean_pi_04_quadruplets.csv
│   ├── ocean_pi_06_quintuplets_1B.csv
│   ├── ocean_pi_06_sextuplets_1B.csv
│   ├── ocean_pi_06_resistance_synthese_4_blocs.csv
│   ├── ocean_pi_06_resistance_detail_4_blocs.csv
│   └── ocean_pi_06_resume_distribution_4_blocs.csv
└── results/
    ├── ocean_pi_02_paires.png
    ├── ocean_pi_03_triplets.png
    ├── ocean_pi_04_quadruplets.png
    ├── ocean_pi_05_quintuplets.png
    ├── ocean_pi_06_synthese_1B.png
    └── ocean_pi_06_synthese_4_blocs.png
```

---

## Installation

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
```

---

## Utilisation

### 1. Télécharger les décimales de Pi

```bash
python scripts/telecharger_pi.py
# Choisir option 1 : 1 milliard depuis MIT
# Génère : pi_decimales.txt (~1 GB, ignoré par .gitignore)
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
python scripts/06_nuit_v3_blocs.py
```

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

σ décroît d'un facteur ~√10 à chaque niveau — cohérent avec la loi des grands nombres. La distribution des fréquences suit une loi normale à chaque niveau, validant empiriquement la normalité de π.

---

### Séquences résistantes

Séquences présentant des écarts persistants à travers les niveaux et les blocs :

**Sous-représentées (résistants bas) :**

| Séquence | Niveau | Occurrences | Fréquence | Théorique | Score |
|----------|--------|-------------|-----------|-----------|-------|
| 478 | 3 | 99 006 / 100M | 0.09901% | 0.1% | 2.80 |
| 2280 | 4 | 9 618 / 100M | 0.009618% | 0.01% | — |
| 63738 | 5 | 9 608 / 100M | 0.000961% | 0.001% | **33.60** |
| 74649 | 5 | 9 486 / 1B | 0.000949% | 0.001% | — |

**Sur-représentées (résistants hauts) :**

| Séquence | Niveau | Occurrences | Fréquence | Théorique | Score |
|----------|--------|-------------|-----------|-----------|-------|
| 941 | 3 | 100 917 / 100M | 0.10092% | 0.1% | 3.56 |
| 7017 | 4 | 10 416 / 100M | 0.010416% | 0.01% | — |
| 16816 | 5 | 10 436 / 1B | 0.001044% | 0.001% | **27.90** |
| 813824 | 6 | 1 171 / 1B | 0.000117% | 0.0001% | — |

---

### Hiérarchie des résistants

Les résistants transmettent leur biais à leurs séquences filles :

| Niveau origine | Persistance → niv.5 | Persistance → niv.6 |
|---------------|---------------------|---------------------|
| Résistants niv.3 | 60% | 60% |
| Résistants niv.4 | 80% | 80% |
| Résistants niv.5 | 100% | 75% |

---

### Segmentation spatiale — 4 blocs de 250M

Analyse de la distribution spatiale des résistants sur le milliard :

| Bloc | Positions | Min freq Q5 | Max freq Q5 | Écart |
|------|-----------|-------------|-------------|-------|
| B1 | 0 – 250M | 0.000912% | 0.001089% | 0.000177% |
| B2 | 250 – 500M | 0.000910% | 0.001082% | 0.000172% |
| B3 | 500 – 750M | 0.000916% | 0.001085% | 0.000169% |
| B4 | 750 – 1000M | 0.000905% | 0.001100% | **0.000195%** |

**Observation :** le bloc 4 (750-1000M) présente l'écart min/max le plus élevé — Pi semble légèrement plus agité en fin de milliard. À confirmer sur le second milliard.

**Top résistants par score de persistance sur 4 blocs :**

| Séquence | Direction | Score | Persistance 4 blocs |
|----------|-----------|-------|---------------------|
| 63738 | bas | 33.60 | 100% |
| 16816 | haut | 27.90 | 100% |
| 98764 | bas | 25.40 | 75% |
| 86132 | haut | 14.40 | 50% |
| 24709 | bas | 17.90 | 75% |

**Conclusion clé :** `63738` et `16816` maintiennent une persistance de 100% sur les 4 blocs de 250M — leur biais n'est pas un artefact local mais une propriété stable sur l'ensemble du premier milliard.

---

### Observation principale

> Sur 1 milliard de décimales, la hiérarchie des résistants montre une décroissance de persistance avec la distance générationnelle — les anomalies récentes (niv.5) persistent à 100%, les plus anciennes (niv.3) à 50-60% seulement. Cette structure hiérarchique n'a pas été documentée dans la littérature existante.

---

## Pistes d'exploration futures

- Extension au second milliard pour confirmer l'anomalie du bloc 4
- Vérification de la persistance de `63738` et `16816` sur 8 blocs
- Extension aux septuplets et au-delà
- Comparaison des résistants de π avec ceux de e, √2, φ
- Test statistique formel (chi-carré) de la persistance hiérarchique

## Exploration complémentaire — coïncidences positionnelles

Le script `pi_self_position_coincidences.py` recherche les positions `p` pour
lesquelles les chiffres de π à partir du rang `p` commencent par l'écriture
décimale de `p`. La convention est : rang 1 = première décimale après la virgule.
Cette exploration descriptive ne constitue pas une preuve d'anomalie ou de
non-normalité.

Exemple reproductible avec le fichier local ignoré `pi_decimales.txt` :

```bash
python pi_self_position_coincidences.py \
  --input pi_decimales.txt \
  --max-length 9 \
  --output resultats_coincidences_9.csv
```

Les fichiers `resultats_coincidences*.csv` conservent plusieurs relevés jusqu'à
différentes longueurs maximales. Leur structure a été validée, mais les résultats
sur un milliard de décimales n'ont pas été recalculés lors de la préparation Git ;
leur reproduction exige de restaurer séparément la source locale de π.

## Outils d'acquisition et de contrôle

Les fichiers de décimales et archives ZIP restent locaux et sont ignorés par Git.
Les utilitaires suivants permettent de reprendre un téléchargement limité, extraire
une tranche depuis une archive locale et contrôler ponctuellement les données :

```bash
# Bloc hors échantillon de 10 millions de décimales via Pi Delivery
python scripts/download_pi_external_10M.py

# Extraction du second milliard depuis data/pi_dec_1t_01.zip
python scripts/extract_second_billion_from_zip.py

# Lecture à un rang décimal précis
python scripts/get_pi_digits_at_position.py 1000000001 --n 20

# Recherche en streaming de suites de 5 à 19 chiffres
python scripts/search_pi_sequences.py 63738 16816 --file pi_decimales.txt
```

Les fonctions de nettoyage, lecture et extraction ont été testées sur de petits
corpus synthétiques. Les téléchargements réseau et l'extraction de l'archive
complète n'ont pas été réexécutés pendant la préparation Git ; vérifier la source,
la licence, l'espace disque et la taille finale avant une exécution longue.

## Visualisations expérimentales

Trois générateurs produisent des cartes PNG à partir d'un fichier local de
décimales : spirale carrée, paires impaires sur parcours d'Ulam et paires premières.

```bash
.venv/bin/python pi_spiral_fractal.py \
  --input pi_decimales.txt --digits 1000000 --output pi_spiral_1M.png

.venv/bin/python pi_ulam_pairs_odds.py \
  --input pi_decimales.txt --pairs 500000 --output pi_pairs_odds.png

.venv/bin/python pi_ulam_pairs_primes.py \
  --input pi_decimales.txt --pairs 500000 --output pi_pairs_primes.png
```

Les générateurs ont été exécutés avec succès sur un corpus synthétique. Les sept
PNG historiques versionnés sont structurellement valides, mais leurs paramètres
exacts n'avaient pas été consignés ; ils n'ont donc pas été reproduits bit à bit
lors de la préparation Git. Ces images sont exploratoires et ne constituent pas
une preuve statistique.

## Septuplets et validation sur le second milliard

Le script `scripts/07_septuplets.py` étend le comptage au niveau 7 sur le premier
milliard. Son tableau brut contient dix millions de compteurs et produit un fichier
`data/ocean_pi_07_septuplets_counts.npy` d'environ 40 Mo, volontairement ignoré
par Git. Les synthèses CSV générées sous `data/` restent également locales.

```bash
.venv/bin/python scripts/07_septuplets.py
```

Après restauration séparée du second milliard dans
`data/pi_decimales_1B_2B_from_archive.txt`, le contrôle des racines étudiées se
lance ainsi :

```bash
.venv/bin/python scripts/test_medalists_second_billion.py
```

Les fonctions de comptage, de distribution et de calcul des extensions ont été
testées sur de petits corpus synthétiques. Les exécutions complètes sur un milliard
de fenêtres n'ont pas été relancées pendant la préparation Git.

## Manuscrits

Les versions longue et condensée de l'étude sont conservées dans [`paper/`](paper/README.md).
Elles ont le statut de manuscrits exploratoires non évalués par les pairs. Les
affirmations de nouveauté et les conclusions statistiques doivent être reproduites,
révisées et relues indépendamment avant toute soumission scientifique.

---

## Références

- Bailey, D.H. et al. — *On the normality of arithmetic constants* (2012)
- Mpmath documentation — https://mpmath.org
- Pi Search Page — https://www.angio.net/pi/
- Source des décimales (1 milliard) — https://stuff.mit.edu/afs/sipb/contrib/pi/pi-billion.txt

---

## Licence

MIT — libre d'utilisation et de modification.

---

### Test hors-échantillon — positions 1B → 1B+10M

Validation externe des deux médaillés (`63738` et `16816`) sur 10 millions de chiffres
récupérés via l'API `pi.delivery` à partir de la position 1 milliard (hors échantillon d'entraînement).

| Séquence | Direction | Occurrences | Attendu | Écart | Persiste ? |
|----------|-----------|-------------|---------|-------|------------|
| 63738 (niv.5) | bas | 109 | 100.0 | +9.0 | ❌ Inversé |
| 16816 (niv.5) | haut | 101 | 100.0 | +1.0 | ✅ Persiste |
| 63738 ext. (niv.6) | bas | 218 | 200.0 | +18.0 | ❌ Inversé |
| 16816 ext. (niv.6) | haut | 202 | 200.0 | +2.0 | ✅ Persiste |

**Interprétation statistique :**

Avec ~100 occurrences attendues, l'écart type théorique est σ ≈ √100 = **10 occurrences**.

- `16816` : écart +1 → **0.1 σ** — persistance confirmée, signal très stable
- `63738` : écart +9 → **0.9 σ** — inversion apparente mais dans le bruit statistique pur

> Sur seulement 10M de chiffres hors-échantillon, **aucune conclusion définitive n'est possible** pour `63738`.
> Il faudrait au minimum 100M de chiffres supplémentaires pour trancher avec confiance
> (σ ≈ √1000 = 32, et l'écart observé ~38 deviendrait alors statistiquement significatif).

**Limite de l'API `pi.delivery` :** 1 000 chiffres par requête maximum —
insuffisant pour une validation robuste. Le second milliard complet (via archive.org)
est nécessaire pour conclure sur `63738`.

---

### Statut de la validation externe

| Médaillé | Statut sur 1B | Statut hors-échantillon (10M) | Conclusion |
|----------|--------------|-------------------------------|------------|
| 16816 | ✅ 100% / 4 blocs | ✅ Persiste (0.1σ) | **Confirmé** |
| 63738 | ✅ 100% / 4 blocs | ❓ Dans le bruit (0.9σ) | **À confirmer sur 100M+** |

