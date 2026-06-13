"""
🌊 OCEAN PI - Étape 02 : Fréquence des paires 00-99
====================================================
Auteur      : RHERRAD MUSTAPHA
Date        : 2026
Description : Analyse des occurrences des paires 00 à 99
              dans les décimales de Pi.
              - Fenêtre glissante : toutes les paires possibles
              - Fenêtre fixe     : paires non chevauchantes
"""

from mpmath import mp, pi
from collections import Counter
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np

# ──────────────────────────────────────────────
# PARAMÈTRES
# ──────────────────────────────────────────────
NB_DECIMALES = 10_000_000  # Ajuste selon ta machine

# ──────────────────────────────────────────────
# GÉNÉRATION DES DÉCIMALES
# ──────────────────────────────────────────────
print(f"⏳ Calcul de {NB_DECIMALES:,} décimales de Pi...")
mp.dps = NB_DECIMALES + 10

pi_str = mp.nstr(pi, NB_DECIMALES + 5, strip_zeros=False)
decimales = pi_str.replace("3.", "").replace(".", "")[:NB_DECIMALES]
print(f"✅ {len(decimales):,} décimales extraites.\n")

# ──────────────────────────────────────────────
# FENÊTRE GLISSANTE (toutes les paires)
# ──────────────────────────────────────────────
print("🔍 Fenêtre GLISSANTE en cours...")
paires_glissantes = [decimales[i:i+2] for i in range(len(decimales) - 1)]
compteur_glissant = Counter(paires_glissantes)
total_glissant = len(paires_glissantes)
attendu_glissant = total_glissant / 100  # 100 paires possibles

# ──────────────────────────────────────────────
# FENÊTRE FIXE (paires non chevauchantes)
# ──────────────────────────────────────────────
print("🔍 Fenêtre FIXE en cours...")
paires_fixes = [decimales[i:i+2] for i in range(0, len(decimales) - 1, 2)]
compteur_fixe = Counter(paires_fixes)
total_fixe = len(paires_fixes)
attendu_fixe = total_fixe / 100

# ──────────────────────────────────────────────
# AFFICHAGE TABLEAU COMPARATIF
# ──────────────────────────────────────────────
print("\n" + "=" * 70)
print(f"{'Paire':>6} {'Glissant':>12} {'Freq%':>8} {'Fixe':>12} {'Freq%':>8}")
print("=" * 70)

toutes_paires = [f"{i:02d}" for i in range(100)]
for p in toutes_paires:
    occ_g = compteur_glissant.get(p, 0)
    occ_f = compteur_fixe.get(p, 0)
    freq_g = (occ_g / total_glissant) * 100
    freq_f = (occ_f / total_fixe) * 100
    print(f"{p:>6} {occ_g:>12,} {freq_g:>8.4f}% {occ_f:>12,} {freq_f:>8.4f}%")

print("=" * 70)
print(f"{'TOTAL':>6} {total_glissant:>12,} {'100%':>9} {total_fixe:>12,} {'100%':>9}\n")

# ──────────────────────────────────────────────
# STATS REMARQUABLES
# ──────────────────────────────────────────────
print("\n📊 STATS REMARQUABLES (fenêtre glissante) :")
print("-" * 45)

# Top 10 les plus fréquentes
top10 = compteur_glissant.most_common(10)
print("\n🔺 Top 10 paires les PLUS fréquentes :")
for p, occ in top10:
    freq = (occ / total_glissant) * 100
    ecart = freq - 1.0
    print(f"   {p} → {occ:,} fois ({freq:.4f}%  écart: {ecart:+.4f}%)")

# Top 10 les moins fréquentes
bottom10 = compteur_glissant.most_common()[:-11:-1]
print("\n🔻 Top 10 paires les MOINS fréquentes :")
for p, occ in bottom10:
    freq = (occ / total_glissant) * 100
    ecart = freq - 1.0
    print(f"   {p} → {occ:,} fois ({freq:.4f}%  écart: {ecart:+.4f}%)")

# Paires manquantes
manquantes = [p for p in toutes_paires if compteur_glissant.get(p, 0) == 0]
if manquantes:
    print(f"\n⚠️  Paires ABSENTES : {manquantes}")
else:
    print(f"\n✅ Toutes les 100 paires sont présentes.")

# ──────────────────────────────────────────────
# VISUALISATION — HEATMAP 10x10
# ──────────────────────────────────────────────
print("\n📊 Génération des graphiques...")

fig, axes = plt.subplots(1, 2, figsize=(16, 7))
fig.suptitle(f"🌊 Océan Pi — Fréquence des paires 00-99\n({NB_DECIMALES:,} décimales)",
             fontsize=13, fontweight='bold')

for ax, compteur, total, titre in [
    (axes[0], compteur_glissant, total_glissant, "Fenêtre glissante"),
    (axes[1], compteur_fixe,     total_fixe,     "Fenêtre fixe")
]:
    # Matrice 10x10
    matrice = np.zeros((10, 10))
    for i in range(10):
        for j in range(10):
            paire = f"{i}{j}"
            matrice[i][j] = (compteur.get(paire, 0) / total) * 100

    im = ax.imshow(matrice, cmap='RdYlGn', aspect='auto',
                   vmin=matrice.min(), vmax=matrice.max())
    plt.colorbar(im, ax=ax, label='Fréquence (%)')

    ax.set_title(titre)
    ax.set_xlabel("2ème chiffre")
    ax.set_ylabel("1er chiffre")
    ax.set_xticks(range(10))
    ax.set_yticks(range(10))

    # Valeurs dans chaque cellule
    for i in range(10):
        for j in range(10):
            val = matrice[i][j]
            ax.text(j, i, f"{val:.2f}", ha='center', va='center',
                    fontsize=7, color='black')

plt.tight_layout()
plt.savefig("ocean_pi_02_paires.png", dpi=150, bbox_inches='tight')
plt.show()
print("📊 Graphique sauvegardé : ocean_pi_02_paires.png")
