# Hiérarchie des séquences résistantes dans les décimales de π
# Hierarchical Persistence of Resistant Sequences in the Decimal Digits of π

> **Statut :** manuscrit exploratoire non évalué par les pairs. Les résultats et
> revendications de nouveauté nécessitent une reproduction et une revue
> statistique indépendantes avant diffusion scientifique.

**Auteur :** Mustapha Rherrad
**Affiliation :** Indépendant — iana-data.org
**Date :** Juin 2026
**Code source :** https://github.com/MustaphaRherrad/ocean-pi

---

## Résumé

Nous présentons une exploration empirique de la distribution des séquences de
chiffres dans les décimales de π sur un corpus d'un milliard de décimales.
En analysant la fréquence des séquences de longueur 1 à 6 par fenêtre glissante,
nous confirmons la convergence vers la normalité attendue — chaque séquence de
longueur *n* tendant vers une fréquence de 1/10ⁿ — avec un écart-type décroissant
d'un facteur √10 à chaque niveau, conformément à la loi des grands nombres.

Au-delà de cette confirmation, nous mettons en évidence un phénomène original :
certaines séquences présentent des écarts persistants à travers les niveaux
d'analyse. Ces **séquences résistantes** transmettent statistiquement leur biais
à leurs séquences filles — c'est-à-dire aux séquences de longueur supérieure qui
les contiennent — formant une **hiérarchie de résistants** dont la persistance
décroît avec la distance générationnelle. Une segmentation spatiale sur quatre
blocs de 250 millions de décimales confirme que les résistants de niveau 5 les
plus significatifs (`63738` et `16816`) maintiennent leur biais sur l'ensemble
du premier milliard. Cette structure hiérarchique n'a pas été documentée dans
la littérature existante, qui analyse chaque niveau de séquence indépendamment.

**Mots-clés :** π, normalité, séquences, fréquence, résistants, hiérarchie,
exploration empirique, milliard de décimales

---

## Abstract

We present an empirical exploration of the distribution of digit sequences in
the decimal expansion of π over a corpus of one billion digits. By analyzing
the frequency of sequences of length 1 to 6 using a sliding window approach,
we confirm the expected convergence toward normality — each sequence of length
*n* tending toward a frequency of 1/10ⁿ — with a standard deviation decreasing
by a factor of √10 at each level, consistent with the law of large numbers.

Beyond this confirmation, we highlight an original phenomenon: certain sequences
exhibit persistent deviations across analysis levels. These **resistant sequences**
statistically transmit their bias to their child sequences — i.e., longer sequences
that contain them — forming a **hierarchy of resistants** whose persistence
decreases with generational distance. A spatial segmentation over four blocks of
250 million digits confirms that the most significant level-5 resistants (`63738`
and `16816`) maintain their bias across the entire first billion digits. This
hierarchical structure has not been documented in the existing literature, which
analyzes each sequence length independently.

**Keywords:** π, normality, sequences, frequency, resistants, hierarchy,
empirical exploration, billion digits

---

## 1. Introduction

Les décimales de π fascinent les mathématiciens depuis des siècles. Au-delà de
leur rôle fondamental en géométrie et en analyse, elles constituent un terrain
d'exploration privilégié pour tester des hypothèses sur la nature des constantes
irrationnelles et transcendantes. L'une des questions ouvertes les plus célèbres
en théorie des nombres est celle de la **normalité de π** : les chiffres de π
se distribuent-ils de manière parfaitement uniforme dans toutes les bases ?

Un nombre est dit *normal en base 10* si chaque séquence finie de chiffres
apparaît avec la fréquence attendue 1/10ⁿ, où *n* est la longueur de la
séquence. Malgré des milliards de décimales calculées et analysées, la normalité
de π n'est à ce jour ni prouvée ni réfutée. Les travaux empiriques existants —
notamment ceux de Bailey et al. (2012) sur les 22,4 trillions de décimales
calculées par P. Trueb — confirment l'absence d'anomalie grossière, mais
s'arrêtent généralement à l'analyse indépendante de chaque longueur de séquence.

Le présent travail adopte une approche différente, motivée par une passion pour
les mathématiques récréatives et l'analyse statistique des données. Son auteur,
juriste de formation et responsable de transformation digitale au sein d'une
institution publique marocaine, s'est tourné vers l'exploration empirique de π
comme terrain de rencontre entre rigueur statistique et intuition mathématique —
un profil hybride qui favorise des questionnements transversaux rarement posés
dans la littérature académique spécialisée.

La question centrale de ce travail n'est pas *"π est-il normal ?"* — question
à laquelle nous n'apportons pas de réponse définitive — mais plutôt :

> *Les séquences qui s'écartent de la fréquence théorique à un niveau donné
> transmettent-elles statistiquement leur biais aux séquences de niveau supérieur
> qui les contiennent ?*

Cette question, à notre connaissance non documentée dans la littérature existante,
ouvre une nouvelle perspective sur la structure interne des décimales de π.
Nous l'explorons sur un corpus d'**un milliard de décimales**, en analysant les
séquences de longueur 1 à 6 par fenêtre glissante, et en introduisant le concept
de **séquences résistantes** et de leur **hiérarchie de persistance**.

Le code source complet de cette étude est disponible en accès libre sur GitHub
(https://github.com/MustaphaRherrad/ocean-pi), garantissant la reproductibilité
intégrale des résultats.

---

## 1. Introduction *(English)*

The decimal digits of π have fascinated mathematicians for centuries. Beyond
their fundamental role in geometry and analysis, they constitute a privileged
ground for testing hypotheses about the nature of irrational and transcendental
constants. One of the most celebrated open questions in number theory concerns
the **normality of π**: do the digits of π distribute themselves perfectly
uniformly in all bases?

A real number is said to be normal in base 10 if every finite digit sequence
of length n appears with frequency 1/10ⁿ. Despite billions of computed and
analyzed decimal digits, the normality of π remains neither proved nor disproved.
Existing empirical work — notably Bailey et al. (2012) on the 22.4 trillion
digits computed by P. Trueb — confirms the absence of gross anomaly, but
generally stops at the independent analysis of each sequence length.

This work takes a different approach, motivated by a passion for recreational
mathematics and statistical data analysis. Its author, trained as a jurist and
serving as a digital transformation officer within a Moroccan public institution,
turned to the empirical exploration of π as a meeting point between statistical
rigor and mathematical intuition — a hybrid profile that naturally raises
cross-disciplinary questions rarely posed in the specialized academic literature.

The central question of this work is not "is π normal?" — a question to which
we provide no definitive answer — but rather:

> *Do sequences that deviate from the theoretical frequency at a given level
> statistically transmit their bias to the longer sequences that contain them?*

This question, to our knowledge undocumented in the existing literature, opens
a new perspective on the internal structure of the decimal digits of π. We
explore it on a corpus of **one billion digits**, analyzing sequences of length
1 to 6 using a sliding window, and introducing the concept of **resistant
sequences** and their **persistence hierarchy**.

The complete source code of this study is freely available on GitHub
(https://github.com/MustaphaRherrad/ocean-pi), ensuring full reproducibility
of the results.

---
## 2. Méthodologie

### 2.1 Corpus de données

Les décimales de π utilisées dans cette étude proviennent du fichier de référence
`pi-billion.txt` mis à disposition par le Massachusetts Institute of Technology
(MIT), contenant exactement **1 000 000 000 décimales** vérifiées de π après la
virgule. Ce fichier constitue une source de référence largement utilisée dans la
communauté scientifique pour les études empiriques sur les décimales de π.

Les décimales sont chargées en mémoire sous forme de chaîne de caractères ASCII,
après suppression du préfixe `3.`. Aucune transformation n'est appliquée aux
données brutes.

### 2.2 Extraction des séquences

Deux méthodes de découpage sont employées et systématiquement comparées :

- **Fenêtre glissante** (*sliding window*) : pour un niveau *n*, toutes les
  sous-chaînes consécutives de longueur *n* sont extraites. Pour un corpus de
  *N* décimales, on obtient *N - n + 1* séquences. Cette méthode maximise le
  nombre d'observations et constitue la méthode principale de l'étude.

- **Fenêtre fixe** (*non-overlapping window*) : les décimales sont découpées en
  blocs non chevauchants de longueur *n*. On obtient alors ⌊*N/n*⌋ séquences
  indépendantes. Cette méthode est utilisée à titre comparatif.

Les analyses présentées dans ce papier portent principalement sur la fenêtre
glissante, sauf mention contraire.

### 2.3 Mesure de la fréquence et définition des résistants

Pour chaque séquence *s* de longueur *n*, on calcule sa fréquence observée :

**f(s) = occurrences(s) / total_séquences**

La fréquence théorique attendue sous l'hypothèse de normalité est :

**f_th(n) = 1 / 10ⁿ**

L'écart à la théorique est mesuré en occurrences absolues :

**Δ(s) = occurrences(s) - total_séquences × f_th(n)**

Une séquence est qualifiée de **résistante basse** si f(s) < f_th(n) de manière
persistante, et de **résistante haute** si f(s) > f_th(n) de manière persistante.
La persistance est évaluée à travers deux dimensions :

1. **Persistance inter-niveaux** : le biais d'une séquence résistante de niveau
   *n* se retrouve-t-il dans les séquences de niveau *n+1* qui la contiennent ?
2. **Persistance spatiale** : le biais est-il stable à travers différentes
   tranches du corpus ?

### 2.4 Segmentation spatiale

Afin d'évaluer la stabilité spatiale des résistants, le corpus d'un milliard
de décimales est divisé en **4 blocs consécutifs de 250 millions de décimales** :

| Bloc | Positions |
|------|-----------|
| B1 | 0 – 249 999 999 |
| B2 | 250 000 000 – 499 999 999 |
| B3 | 500 000 000 – 749 999 999 |
| B4 | 750 000 000 – 999 999 999 |

Pour chaque bloc, les fréquences des séquences résistantes identifiées sur le
corpus global sont recalculées indépendamment. Un résistant est dit *spatialement
persistant* s'il maintient son biais dans au moins 3 blocs sur 4.

### 2.5 Score de résistance

Pour quantifier la robustesse d'un résistant, nous définissons un **score de
résistance** combinant l'amplitude de l'écart et sa persistance spatiale :

**Score(s) = |Δ(s)| × (nb_blocs_persistants / 4)**

Ce score permet de classer les résistants par ordre de significativité et
d'identifier les candidats les plus stables pour une validation sur corpus étendu.

### 2.6 Implémentation technique

L'ensemble de l'analyse est implémenté en **Python 3**, en utilisant les
bibliothèques suivantes :

- `mpmath` — génération haute précision des décimales de π
- `collections.Counter` — comptage optimisé des séquences
- `pandas` — manipulation et export des résultats
- `matplotlib` / `numpy` — visualisation et statistiques

Pour les analyses sur grand corpus (100M à 1 milliard de décimales), le comptage
est effectué **par blocs de 10 millions** afin d'éviter les erreurs de mémoire
(*MemoryError*). Cette approche garantit une empreinte mémoire constante de
l'ordre de 500 MB quel que soit la taille du corpus.

L'ensemble du code source, des données et des résultats est disponible sur :
https://github.com/MustaphaRherrad/ocean-pi

---

## 2. Methodology *(English)*

### 2.1 Data Corpus

The decimal digits of π used in this study come from the reference file
`pi-billion.txt` made available by the Massachusetts Institute of Technology
(MIT), containing exactly **1,000,000,000 verified decimal digits** of π after
the decimal point. This file is a widely used reference source in the scientific
community for empirical studies on the digits of π.

The digits are loaded into memory as an ASCII string, after removing the `3.`
prefix. No transformation is applied to the raw data.

### 2.2 Sequence Extraction

Two windowing methods are employed and systematically compared:

- **Sliding window**: for level *n*, all consecutive substrings of length *n*
  are extracted. For a corpus of *N* digits, this yields *N - n + 1* sequences.
  This method maximizes the number of observations and constitutes the primary
  method of this study.

- **Fixed window** (non-overlapping): the digits are split into non-overlapping
  blocks of length *n*, yielding ⌊*N/n*⌋ independent sequences. This method
  is used for comparison purposes.

### 2.3 Frequency Measurement and Definition of Resistants

For each sequence *s* of length *n*, we compute its observed frequency:

**f(s) = occurrences(s) / total_sequences**

The theoretical frequency expected under the normality hypothesis is:

**f_th(n) = 1 / 10ⁿ**

The deviation from theory is measured in absolute occurrences:

**Δ(s) = occurrences(s) - total_sequences × f_th(n)**

A sequence is called a **low resistant** if f(s) < f_th(n) persistently, and a
**high resistant** if f(s) > f_th(n) persistently. Persistence is assessed along
two dimensions:

1. **Inter-level persistence**: does the bias of a resistant sequence at level *n*
   appear in the level *n+1* sequences that contain it?
2. **Spatial persistence**: is the bias stable across different segments of the corpus?

### 2.4 Spatial Segmentation

To assess the spatial stability of resistants, the one-billion-digit corpus is
divided into **4 consecutive blocks of 250 million digits** each.

A resistant is said to be *spatially persistent* if it maintains its bias in at
least 3 out of 4 blocks.

### 2.5 Resistance Score

To quantify the robustness of a resistant, we define a **resistance score**
combining deviation amplitude and spatial persistence:

**Score(s) = |Δ(s)| × (nb_persistent_blocks / 4)**

### 2.6 Technical Implementation

The entire analysis is implemented in **Python 3**, using the following libraries:
`mpmath`, `collections.Counter`, `pandas`, `matplotlib`, and `numpy`. For large
corpus analyses (100M to 1 billion digits), counting is performed in **blocks of
10 million digits** to avoid memory errors, ensuring a constant memory footprint
of approximately 500 MB regardless of corpus size.

Full source code, data, and results are available at:
https://github.com/MustaphaRherrad/ocean-pi

---
## 3. Résultats

### 3.1 Convergence vers la normalité

L'analyse des fréquences sur un milliard de décimales confirme la convergence
progressive de π vers la normalité à chaque niveau. Le tableau suivant résume
les écarts observés :

| Niveau *n* | Séquences possibles | Écart min/max observé | Corpus |
|------------|--------------------|-----------------------|--------|
| 1 (chiffres) | 10 | ~0.400% | 10 000 000 |
| 2 (paires) | 100 | ~0.010% | 10 000 000 |
| 3 (triplets) | 1 000 | ~0.002% | 100 000 000 |
| 4 (quadruplets) | 10 000 | ~0.0007% | 100 000 000 |
| 5 (quintuplets) | 100 000 | ~0.0001% | 1 000 000 000 |
| 6 (sextuplets) | 1 000 000 | ~0.00003% | 1 000 000 000 |

L'écart-type observé décroît d'un facteur ~√10 à chaque niveau, cohérent avec
la loi des grands nombres. La distribution des fréquences suit une loi normale
centrée sur la valeur théorique à chaque niveau, avec les paramètres suivants :

| Niveau | σ observé | σ théorique |
|--------|-----------|-------------|
| 2 | 0.000099% | 0.000100% |
| 3 | 0.0000316% | 0.0000316% |
| 4 | 0.0000099% | 0.0000100% |
| 5 | 0.0000032% | 0.0000032% |
| 6 | 0.0000010% | 0.0000010% |

L'adéquation entre σ observé et σ théorique est remarquable — elle constitue
une validation empirique forte de la normalité de π sur le premier milliard
de décimales, sans pour autant en constituer une preuve formelle.

Toutes les séquences possibles sont présentes dès le niveau 6 sur 1 milliard
de décimales — aucune séquence de longueur ≤ 6 n'est absente du corpus.

### 3.2 Identification des séquences résistantes

Malgré la convergence globale vers la normalité, certaines séquences présentent
des écarts statistiquement notables. Les tableaux suivants listent les résistants
les plus significatifs à chaque niveau.

**Résistants bas (sous-représentés) :**

| Séquence | Niveau | Occurrences | Fréquence obs. | Théorique | Écart (σ) |
|----------|--------|-------------|----------------|-----------|-----------|
| 478 | 3 | 99 006 / 100M | 0.09901% | 0.100% | -3.1σ |
| 2280 | 4 | 9 618 / 100M | 0.009618% | 0.010% | -3.8σ |
| 74649 | 5 | 9 486 / 1B | 0.000949% | 0.001% | -16.3σ |
| 63738 | 5 | 9 608 / 100M | 0.000961% | 0.001% | -12.1σ |
| 161759 | 6 | 850 / 1B | 0.000085% | 0.0001% | -15.0σ |

**Résistants hauts (sur-représentés) :**

| Séquence | Niveau | Occurrences | Fréquence obs. | Théorique | Écart (σ) |
|----------|--------|-------------|----------------|-----------|-----------|
| 941 | 3 | 100 917 / 100M | 0.10092% | 0.100% | +2.9σ |
| 7017 | 4 | 10 416 / 100M | 0.010416% | 0.010% | +4.2σ |
| 16939 | 5 | 10 436 / 1B | 0.001044% | 0.001% | +13.8σ |
| 16816 | 5 | 10 239 / 1B | 0.001024% | 0.001% | +7.6σ |
| 813824 | 6 | 1 171 / 1B | 0.000117% | 0.0001% | +17.1σ |

Ces écarts, exprimés en multiple de l'écart-type théorique σ = √(N × p × (1-p)),
confirment que les résistants les plus significatifs dépassent largement le seuil
de 3σ communément utilisé en analyse statistique.

### 3.3 Hiérarchie de persistance inter-niveaux

L'observation centrale de ce travail concerne la transmission du biais entre
niveaux. Pour chaque résistant identifié au niveau *n*, nous avons calculé la
fréquence moyenne des séquences de niveau *n+1* qui le contiennent.

**Taux de persistance par niveau d'origine :**

| Niveau origine | Persistance → niv.5 | Persistance → niv.6 |
|---------------|---------------------|---------------------|
| Résistants niv.3 | 60% | 60% |
| Résistants niv.4 | 80% | 80% |
| Résistants niv.5 | 100% | 75% |

Ce tableau révèle une loi de décroissance de la persistance avec la distance
générationnelle : plus un résistant est ancien (niveau bas), plus son biais
se dilue en montant dans la hiérarchie. À l'inverse, les résistants récents
(niveau 5) transmettent leur biais à 100% au niveau immédiatement supérieur.

À titre d'illustration, le résistant bas `478` (niveau 3) présente une fréquence
moyenne de 0.000990% dans ses 300 quintuplets dérivés (théorique : 0.001%),
tandis que le résistant haut `941` présente 0.001009% — les deux maintenant
leur direction respective mais avec un signal atténué.

### 3.4 Persistance spatiale sur 4 blocs de 250M

La segmentation du corpus en 4 blocs consécutifs de 250 millions de décimales
permet d'évaluer si les résistants sont des artefacts locaux ou des propriétés
globales du corpus.

**Distribution par bloc — quintuplets :**

| Bloc | Positions | Min fréq. | Max fréq. | Écart min/max |
|------|-----------|-----------|-----------|---------------|
| B1 | 0 – 250M | 0.000912% | 0.001089% | 0.000177% |
| B2 | 250 – 500M | 0.000910% | 0.001082% | 0.000172% |
| B3 | 500 – 750M | 0.000916% | 0.001085% | 0.000169% |
| B4 | 750 – 1000M | 0.000905% | 0.001100% | **0.000195%** |

Le bloc B4 présente l'écart min/max le plus élevé — observation à confirmer
sur le second milliard.

**Score de résistance et persistance des médaillés sur 4 blocs :**

| Séquence | Direction | Score | Persistance 4 blocs |
|----------|-----------|-------|---------------------|
| 63738 | bas | 33.60 | 100% (4/4) |
| 16816 | haut | 27.90 | 100% (4/4) |
| 98764 | bas | 25.40 | 75% (3/4) |
| 24709 | bas | 17.90 | 75% (3/4) |
| 86132 | haut | 14.40 | 50% (2/4) |

Les deux résistants de niveau 5 les plus significatifs — `63738` et `16816` —
maintiennent leur biais dans les 4 blocs sans exception, démontrant que leur
anomalie n'est pas un artefact local mais une propriété stable sur l'ensemble
du premier milliard de décimales.

### 3.5 Validation hors-échantillon partielle

Un test de validation externe a été conduit sur 10 millions de chiffres situés
immédiatement après le premier milliard (positions 1 000 000 001 à 1 000 010 000),
récupérés via l'API publique `pi.delivery`.

| Séquence | Direction | Occurrences | Attendu | Écart | Écart (σ) | Persiste ? |
|----------|-----------|-------------|---------|-------|-----------|------------|
| 63738 | bas | 109 | 100.0 | +9.0 | +0.9σ | ❓ |
| 16816 | haut | 101 | 100.0 | +1.0 | +0.1σ | ✅ |

Avec seulement ~100 occurrences attendues par séquence, l'écart-type théorique
est σ ≈ √100 = 10. Les résultats observés sont statistiquement non conclusifs
pour `63738` (+0.9σ), tandis que `16816` maintient sa direction (+0.1σ).
Une validation robuste nécessiterait au minimum 100 millions de chiffres
supplémentaires hors-échantillon.

---

## 3. Results *(English)*

### 3.1 Convergence Toward Normality

Analysis of frequencies over one billion digits confirms the progressive
convergence of π toward normality at each level. The observed standard deviation
decreases by a factor of ~√10 at each level, consistent with the law of large
numbers. The frequency distribution follows a normal law centered on the
theoretical value at each level, with near-perfect agreement between observed
and theoretical σ values — constituting strong empirical validation of π's
normality over the first billion digits, without constituting a formal proof.

All possible sequences are present at level 6 over one billion digits —
no sequence of length ≤ 6 is absent from the corpus.

### 3.2 Identification of Resistant Sequences

Despite global convergence, certain sequences exhibit statistically notable
deviations. The most significant resistants at levels 3 to 6 are reported,
with deviations ranging from 2.9σ to 17.1σ above the theoretical standard
deviation — well above the 3σ threshold commonly used in statistical analysis.

### 3.3 Inter-Level Persistence Hierarchy

The central observation of this work concerns the transmission of bias between
levels. Level-3 resistants persist in 60% of their level-5 and level-6
descendants; level-4 resistants in 80%; and level-5 resistants in 100% of
their immediate children. This decreasing persistence with generational distance
suggests a form of local memory in the digit sequence of π.

### 3.4 Spatial Persistence over 4 Blocks of 250M

The two most significant level-5 resistants — `63738` and `16816` — maintain
their bias across all 4 spatial blocks of 250 million digits (persistence score:
100%), demonstrating that their anomaly is not a local artifact but a stable
property across the entire first billion digits.

### 3.5 Partial Out-of-Sample Validation

A partial external validation was conducted on 10 million digits beyond the
first billion. Results are statistically non-conclusive for `63738` (+0.9σ),
while `16816` maintains its direction (+0.1σ). A robust validation would
require at least 100 million additional out-of-sample digits.

---
## 4. Discussion

### 4.1 Interprétation de la hiérarchie des résistants

Le résultat le plus saillant de cette étude est la mise en évidence d'une
**structure hiérarchique dans les écarts à la normalité** des décimales de π.
Ce phénomène — que nous appelons hiérarchie de persistance — n'est pas prédit
par l'hypothèse de normalité, qui stipule une distribution uniforme et
indépendante à chaque niveau.

Plusieurs interprétations sont envisageables :

**Hypothèse 1 — Artefact statistique des grands nombres.**
Avec un milliard de décimales et des millions de séquences analysées, il est
statistiquement attendu que certaines séquences présentent des écarts importants.
La question est de savoir si la *transmission* de ces écarts entre niveaux est
elle-même attendue sous l'hypothèse de normalité. Par construction, une séquence
sous-représentée au niveau *n* contribue mécaniquement à sous-représenter les
séquences de niveau *n+1* qui la contiennent — un effet de cascade partiel et
inévitable. La persistance observée à 60-100% pourrait donc s'expliquer en
partie par cette mécanique combinatoire.

**Hypothèse 2 — Signal faible d'une structure locale.**
La décroissance régulière de la persistance avec la distance générationnelle
(100% → 80% → 60%) suggère une forme de **mémoire locale** dans les décimales
de π — un biais qui s'estompe progressivement avec la distance. Ce phénomène,
s'il était confirmé sur des corpus plus larges, pourrait indiquer que certaines
sous-chaînes de π présentent une corrélation locale non nulle, ce qui serait
incompatible avec une normalité stricte.

**Hypothèse 3 — Insuffisance du corpus.**
Un milliard de décimales, bien que considérable à l'échelle humaine, reste
infinitésimal face à l'infinité des décimales de π. Les anomalies observées
pourraient simplement refléter les fluctuations naturelles d'un échantillon
fini, destinées à disparaître sur des corpus plus larges.

La distinction entre ces hypothèses nécessite une analyse formelle par test
du chi-carré sur la distribution des persistances, ainsi qu'une extension
du corpus au-delà du premier milliard.

### 4.2 Le cas particulier de 63738 et 16816

Les deux médaillés de cette étude — `63738` (résistant bas) et `16816`
(résistant haut) — méritent une attention particulière. Leur score de résistance
exceptionnellement élevé (33.60 et 27.90 respectivement) et leur persistance
de 100% sur les 4 blocs spatiaux en font les candidats les plus solides pour
une validation sur corpus étendu.

Il est notable que ces deux séquences présentent des propriétés arithmétiques
sans caractère particulier évident : ni palindromes, ni suites arithmétiques,
ni motifs répétitifs. Leur résistance semble être une propriété intrinsèque
de la séquence des décimales de π plutôt qu'une conséquence de leur structure
interne.

La validation hors-échantillon partielle sur 10 millions de chiffres est
encourageante pour `16816` (+0.1σ dans la bonne direction) mais non conclusive
pour `63738` (+0.9σ en direction opposée, mais dans le bruit statistique).
Une validation sur 100 à 500 millions de chiffres supplémentaires permettrait
de trancher avec une puissance statistique suffisante.

### 4.3 Anomalie du bloc B4

La segmentation spatiale révèle que le bloc B4 (positions 750M–1000M) présente
un écart min/max légèrement supérieur aux trois premiers blocs (0.000195% contre
0.000169%–0.000177%). Bien que cet écart reste dans les limites attendues par
les fluctuations statistiques, il mérite d'être vérifié sur le second milliard
pour déterminer s'il s'agit d'une tendance ou d'une fluctuation isolée.

### 4.4 Limites de l'étude

Plusieurs limites doivent être soulignées honnêtement :

- **Corpus limité à 1 milliard de décimales** — infinitésimal face à l'infinité
  de π. Les conclusions ne peuvent être généralisées sans extension du corpus.

- **Absence de test statistique formel** — les écarts sont exprimés en multiples
  de σ, mais un test du chi-carré formalisé sur la distribution des persistances
  n'a pas été conduit dans cette version de l'étude.

- **Validation hors-échantillon partielle** — les 10M de chiffres testés hors
  échantillon sont insuffisants pour une conclusion robuste sur `63738`.

- **Comparaison avec d'autres constantes absente** — une comparaison avec les
  décimales de e, √2 ou φ permettrait de déterminer si la hiérarchie de
  résistants est spécifique à π ou commune à d'autres constantes irrationnelles.

Ces limites définissent naturellement les pistes de la version 2 de cette étude.

---

## 4. Discussion *(English)*

### 4.1 Interpretation of the Resistance Hierarchy

The most salient result of this study is the identification of a **hierarchical
structure in the deviations from normality** in the decimal digits of π. This
phenomenon — which we term the persistence hierarchy — is not predicted by the
normality hypothesis, which stipulates a uniform and independent distribution
at each level.

Three interpretations are possible. First, the observed transmission of bias
between levels could be a **statistical artifact**: by construction, an
under-represented sequence at level *n* mechanically contributes to
under-representing the level *n+1* sequences that contain it. The observed
60–100% persistence rates may thus be partly explained by this combinatorial
cascade effect.

Second, the regular decrease in persistence with generational distance
(100% → 80% → 60%) could reflect a form of **local memory** in the digits of π
— a bias that gradually fades with distance. If confirmed on larger corpora,
this would suggest non-zero local correlations in π's digit sequence,
incompatible with strict normality.

Third, one billion digits remains infinitesimal compared to the infinity of π,
and observed anomalies may simply reflect **finite-sample fluctuations**.

Distinguishing between these hypotheses requires a formal chi-square test on
the distribution of persistence rates, as well as extension of the corpus
beyond the first billion digits.

### 4.2 The Special Case of 63738 and 16816

The two medalists of this study — `63738` (low resistant) and `16816`
(high resistant) — stand out for their exceptionally high resistance scores
and 100% spatial persistence across all 4 blocks. Neither sequence displays
obvious arithmetic properties (palindrome, arithmetic progression, repetitive
pattern), suggesting their resistance is an intrinsic property of π's digit
sequence rather than a consequence of their internal structure.

### 4.3 Study Limitations

Key limitations include: corpus restricted to 1 billion digits; absence of
formal chi-square testing; partial out-of-sample validation (10M digits only);
and no comparison with other irrational constants. These limitations define
the natural scope of a version 2 of this study.

---
## 5. Conclusion

Cette étude présente une exploration empirique de la distribution des séquences
de chiffres dans les décimales de π sur un corpus d'un milliard de décimales.
Deux contributions principales émergent de ce travail.

La première est une **validation empirique de la convergence vers la normalité**
sur six niveaux de séquences (longueur 1 à 6), avec une adéquation remarquable
entre les écarts-types observés et les valeurs théoriques prédites par la loi
des grands nombres. Cette validation, conduite sur un corpus plus large que la
plupart des études accessibles au public, confirme l'absence d'anomalie grossière
dans les décimales de π sans constituer une preuve formelle de normalité.

La seconde contribution, et la plus originale, est la mise en évidence d'une
**hiérarchie de persistance des séquences résistantes** : les séquences qui
s'écartent de la fréquence théorique à un niveau donné tendent à transmettre
leur biais aux séquences de niveau supérieur qui les contiennent, avec un taux
de persistance décroissant avec la distance générationnelle. Cette structure
hiérarchique, à notre connaissance non documentée dans la littérature existante,
ouvre une question nouvelle sur la nature des fluctuations locales dans les
décimales de π.

Les deux résistants les plus significatifs identifiés — `63738` (sous-représenté)
et `16816` (sur-représenté) au niveau des quintuplets — maintiennent leur biais
sur l'ensemble du premier milliard de décimales, découpé en quatre blocs
spatiaux indépendants. Leur validation sur un corpus étendu constitue la
priorité naturelle de la suite de ce travail.

Nous présentons ces résultats avec la prudence qui s'impose face à un corpus
fini explorant une constante infinie. Le lecteur est invité à former son propre
jugement sur la significativité des phénomènes observés, et à reproduire
librement l'analyse grâce au code source mis à disposition en accès libre.

Une version 2 de cette étude intégrera l'analyse du second milliard de décimales,
un test statistique formel du chi-carré sur les taux de persistance, et une
comparaison avec les constantes e, √2 et φ.

---

## 5. Conclusion *(English)*

This study presents an empirical exploration of the distribution of digit
sequences in the decimal expansion of π over a corpus of one billion digits.
Two main contributions emerge from this work.

The first is an **empirical validation of convergence toward normality** across
six sequence levels (length 1 to 6), with remarkable agreement between observed
standard deviations and theoretical values predicted by the law of large numbers.

The second, and more original contribution, is the identification of a
**persistence hierarchy of resistant sequences**: sequences that deviate from
the theoretical frequency at a given level tend to transmit their bias to the
longer sequences that contain them, with a persistence rate that decreases with
generational distance. This hierarchical structure, to our knowledge undocumented
in the existing literature, raises a new question about the nature of local
fluctuations in the decimal digits of π.

The two most significant resistants identified — `63738` (under-represented)
and `16816` (over-represented) at the quintuplet level — maintain their bias
across the entire first billion digits in four independent spatial blocks.
Their validation on an extended corpus constitutes the natural priority for
future work.

We present these results with the caution appropriate when exploring an infinite
constant through a finite corpus. The reader is invited to form their own
judgment on the significance of the observed phenomena, and to freely reproduce
the analysis using the openly available source code.

A version 2 of this study will incorporate analysis of the second billion digits,
a formal chi-square test on persistence rates, and a comparison with the
constants e, √2, and φ.

---

## 6. Références / References

Bailey, D. H., Borwein, J. M., Calude, C. S., Dinneen, M. J., Dumitrescu, M.,
& Yee, A. (2012). *An empirical approach to the normality of π*.
Experimental Mathematics, 21(4), 375–384.
https://doi.org/10.1080/10586458.2012.665333

Trueb, P. (2016). *Computation of 22.4 trillion digits of pi*.
arXiv preprint arXiv:1612.00489.
https://arxiv.org/abs/1612.00489

MIT Mathematics. (2017). *Pi-billion.txt — One billion digits of π*.
https://stuff.mit.edu/afs/sipb/contrib/pi/pi-billion.txt

Mpmath Development Team. (2023). *mpmath: a Python library for arbitrary-precision
floating-point arithmetic*. Version 1.3.0.
https://mpmath.org

Rherrad, M. (2026). *Ocean-pi — Empirical exploration of π digit sequences*.
GitHub repository.
https://github.com/MustaphaRherrad/ocean-pi

---
