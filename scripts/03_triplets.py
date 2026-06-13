"""
🌊 OCEAN PI - Étape 03 : Fréquence des triplets 000-999
========================================================
Auteur      : RHERRAD MUSTAPHA
Date        : 2026
Description : Analyse des occurrences des triplets 000 à 999
              dans les décimales de Pi.
              - Fenêtre glissante : toutes les triplets possibles
              - Fenêtre fixe     : triplets non chevauchants
"""

from mpmath import mp, pi
from collections import Counter
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np

# ──────────────────────────────────────────────
# PARAMÈTRES
# ──────────────────────────────────────────────
NB_DECIMALES = 100_000_000  # 10 millions comme pour les paires

# ──────────────────────────────────────────────
# GÉNÉRATION DES DÉCIMALES
# ──────────────────────────────────────────────
print(f"⏳ Calcul de {NB_DECIMALES:,} décimales de Pi...")
mp.dps = NB_DECIMALES + 10

pi_str = mp.nstr(pi, NB_DECIMALES + 5, strip_zeros=False)
decimales = pi_str.replace("3.", "").replace(".", "")[:NB_DECIMALES]
print(f"✅ {len(decimales):,} décimales extraites.\n")

# ──────────────────────────────────────────────
# FENÊTRE GLISSANTE
# ──────────────────────────────────────────────
print("🔍 Fenêtre GLISSANTE en cours...")
triplets_glissants = [decimales[i:i+3] for i in range(len(decimales) - 2)]
compteur_glissant = Counter(triplets_glissants)
total_glissant = len(triplets_glissants)
attendu_glissant = total_glissant / 1000  # 1000 triplets possibles

# ──────────────────────────────────────────────
# FENÊTRE FIXE
# ──────────────────────────────────────────────
print("🔍 Fenêtre FIXE en cours...")
triplets_fixes = [decimales[i:i+3] for i in range(0, len(decimales) - 2, 3)]
compteur_fixe = Counter(triplets_fixes)
total_fixe = len(triplets_fixes)
attendu_fixe = total_fixe / 1000

# ──────────────────────────────────────────────
# AFFICHAGE STATS GLOBALES
# ──────────────────────────────────────────────
tous_triplets = [f"{i:03d}" for i in range(1000)]

print("\n" + "=" * 50)
print("📊 STATS GLOBALES")
print("=" * 50)

for nom, compteur, total, attendu in [
    ("Glissante", compteur_glissant, total_glissant, attendu_glissant),
    ("Fixe",      compteur_fixe,     total_fixe,     attendu_fixe)
]:
    freqs = [(compteur.get(t, 0) / total) * 100 for t in tous_triplets]
    print(f"\n🔍 Fenêtre {nom} :")
    print(f"   Total triplets analysés : {total:,}")
    print(f"   Attendu par triplet      : {attendu:,.1f}")
    print(f"   Fréquence min            : {min(freqs):.4f}%")
    print(f"   Fréquence max            : {max(freqs):.4f}%")
    print(f"   Écart min/max            : {max(freqs)-min(freqs):.4f}%")

    # Triplets absents
    absents = [t for t in tous_triplets if compteur.get(t, 0) == 0]
    if absents:
        print(f"   ⚠️  Triplets absents : {absents}")
    else:
        print(f"   ✅ Les 1000 triplets sont présents.")

# ──────────────────────────────────────────────
# TOP / BOTTOM 20
# ──────────────────────────────────────────────
print("\n" + "=" * 50)
print("📊 TOP & BOTTOM 20 (fenêtre glissante)")
print("=" * 50)

top20 = compteur_glissant.most_common(20)
print("\n🔺 Top 20 triplets les PLUS fréquents :")
for t, occ in top20:
    freq = (occ / total_glissant) * 100
    ecart = freq - 0.1
    print(f"   {t} → {occ:,} fois ({freq:.4f}%  écart: {ecart:+.4f}%)")

bottom20 = compteur_glissant.most_common()[:-21:-1]
print("\n🔻 Top 20 triplets les MOINS fréquents :")
for t, occ in bottom20:
    freq = (occ / total_glissant) * 100
    ecart = freq - 0.1
    print(f"   {t} → {occ:,} fois ({freq:.4f}%  écart: {ecart:+.4f}%)")

# ──────────────────────────────────────────────
# VISUALISATION — 4 HEATMAPS (tranches de 250)
# ──────────────────────────────────────────────
print("\n📊 Génération des graphiques...")

fig, axes = plt.subplots(2, 2, figsize=(18, 14))
fig.suptitle(f"🌊 Océan Pi — Fréquence des triplets 000-999\n({NB_DECIMALES:,} décimales — Fenêtre glissante)",
             fontsize=13, fontweight='bold')

tranches = [
    (0,   250, "000–249"),
    (250, 500, "250–499"),
    (500, 750, "500–749"),
    (750, 1000,"750–999"),
]

# Calcul global min/max pour échelle cohérente
toutes_freqs = [(compteur_glissant.get(t, 0) / total_glissant) * 100 for t in tous_triplets]
vmin, vmax = min(toutes_freqs), max(toutes_freqs)

for ax, (debut, fin, label) in zip(axes.flat, tranches):
    sous_triplets = tous_triplets[debut:fin]
    n = len(sous_triplets)
    cols = 25
    rows = n // cols

    matrice = np.zeros((rows, cols))
    for idx, t in enumerate(sous_triplets):
        r, c = divmod(idx, cols)
        matrice[r][c] = (compteur_glissant.get(t, 0) / total_glissant) * 100

    im = ax.imshow(matrice, cmap='RdYlGn', aspect='auto', vmin=vmin, vmax=vmax)
    plt.colorbar(im, ax=ax, label='Fréquence (%)')
    ax.set_title(f"Triplets {label}")
    ax.set_xlabel("Colonne (unités)")
    ax.set_ylabel("Ligne (dizaines dans la tranche)")

    # Labels X : 0-24
    ax.set_xticks(range(cols))
    ax.set_xticklabels([str(i) for i in range(cols)], fontsize=6)
    ax.set_yticks(range(rows))
    ax.set_yticklabels([str(debut + i*cols) for i in range(rows)], fontsize=6)

plt.tight_layout()
plt.savefig("ocean_pi_03_triplets.png", dpi=150, bbox_inches='tight')
plt.show()
print("📊 Graphique sauvegardé : ocean_pi_03_triplets.png")

# ──────────────────────────────────────────────
# EXPORT CSV pour analyse ultérieure
# ──────────────────────────────────────────────
import csv
with open("ocean_pi_03_triplets.csv", "w", newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["triplet", "occ_glissant", "freq_glissant%", "occ_fixe", "freq_fixe%"])
    for t in tous_triplets:
        og = compteur_glissant.get(t, 0)
        of = compteur_fixe.get(t, 0)
        writer.writerow([
            t,
            og, f"{(og/total_glissant)*100:.5f}",
            of, f"{(of/total_fixe)*100:.5f}"
        ])
print("📄 Données exportées : ocean_pi_03_triplets.csv")
