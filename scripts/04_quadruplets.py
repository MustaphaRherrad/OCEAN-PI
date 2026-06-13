"""
🌊 OCEAN PI - Étape 04 : Fréquence des quadruplets 0000-9999
=============================================================
Auteur      : RHERRAD MUSTAPHA
Date        : 2026
Description : Analyse des occurrences des quadruplets 0000 à 9999
              dans les décimales de Pi.
              - Fenêtre glissante : toutes les quadruplets possibles
              - Fenêtre fixe     : quadruplets non chevauchants
"""

from mpmath import mp, pi
from collections import Counter
import matplotlib.pyplot as plt
import numpy as np
import csv

# ──────────────────────────────────────────────
# PARAMÈTRES
# ──────────────────────────────────────────────
NB_DECIMALES = 100_000_000  # 100 millions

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
quads_glissants = [decimales[i:i+4] for i in range(len(decimales) - 3)]
compteur_glissant = Counter(quads_glissants)
total_glissant = len(quads_glissants)

# ──────────────────────────────────────────────
# FENÊTRE FIXE
# ──────────────────────────────────────────────
print("🔍 Fenêtre FIXE en cours...")
quads_fixes = [decimales[i:i+4] for i in range(0, len(decimales) - 3, 4)]
compteur_fixe = Counter(quads_fixes)
total_fixe = len(quads_fixes)

# ──────────────────────────────────────────────
# STATS GLOBALES
# ──────────────────────────────────────────────
tous_quads = [f"{i:04d}" for i in range(10000)]

print("\n" + "=" * 55)
print("📊 STATS GLOBALES")
print("=" * 55)

for nom, compteur, total in [
    ("Glissante", compteur_glissant, total_glissant),
    ("Fixe",      compteur_fixe,     total_fixe)
]:
    freqs = [(compteur.get(q, 0) / total) * 100 for q in tous_quads]
    absents = [q for q in tous_quads if compteur.get(q, 0) == 0]
    print(f"\n🔍 Fenêtre {nom} :")
    print(f"   Total quadruplets analysés : {total:,}")
    print(f"   Attendu par quadruplet     : {total/10000:,.1f}")
    print(f"   Fréquence min              : {min(freqs):.5f}%")
    print(f"   Fréquence max              : {max(freqs):.5f}%")
    print(f"   Écart min/max              : {max(freqs)-min(freqs):.5f}%")
    if absents:
        print(f"   ⚠️  Quadruplets absents ({len(absents)}) : {absents[:10]}...")
    else:
        print(f"   ✅ Les 10,000 quadruplets sont présents.")

# ──────────────────────────────────────────────
# TOP / BOTTOM 20
# ──────────────────────────────────────────────
print("\n" + "=" * 55)
print("📊 TOP & BOTTOM 20 (fenêtre glissante)")
print("=" * 55)

top20 = compteur_glissant.most_common(20)
print("\n🔺 Top 20 quadruplets les PLUS fréquents :")
for q, occ in top20:
    freq = (occ / total_glissant) * 100
    print(f"   {q} → {occ:,} fois ({freq:.5f}%  écart: {freq-0.01:+.5f}%)")

bottom20 = compteur_glissant.most_common()[:-21:-1]
print("\n🔻 Top 20 quadruplets les MOINS fréquents :")
for q, occ in bottom20:
    freq = (occ / total_glissant) * 100
    print(f"   {q} → {occ:,} fois ({freq:.5f}%  écart: {freq-0.01:+.5f}%)")

# ──────────────────────────────────────────────
# VISUALISATION — HEATMAP 100x100
# ──────────────────────────────────────────────
print("\n📊 Génération de la heatmap 100x100...")

freqs_matrix = np.zeros((100, 100))
for i in range(100):
    for j in range(100):
        quad = f"{i:02d}{j:02d}"
        freqs_matrix[i][j] = (compteur_glissant.get(quad, 0) / total_glissant) * 100

fig, ax = plt.subplots(figsize=(16, 14))
fig.suptitle(f"🌊 Océan Pi — Fréquence des quadruplets 0000-9999\n({NB_DECIMALES:,} décimales — Fenêtre glissante)",
             fontsize=13, fontweight='bold')

im = ax.imshow(freqs_matrix, cmap='RdYlGn', aspect='auto')
plt.colorbar(im, ax=ax, label='Fréquence (%)')
ax.set_title("Heatmap 100×100 — chaque cellule = une paire de paires")
ax.set_xlabel("2ème paire (00-99)")
ax.set_ylabel("1ère paire (00-99)")

# Labels tous les 10
ticks = range(0, 100, 10)
ax.set_xticks(ticks)
ax.set_xticklabels([f"{i:02d}" for i in ticks], fontsize=8)
ax.set_yticks(ticks)
ax.set_yticklabels([f"{i:02d}" for i in ticks], fontsize=8)

plt.tight_layout()
plt.savefig("ocean_pi_04_quadruplets.png", dpi=150, bbox_inches='tight')
plt.show()
print("📊 Graphique sauvegardé : ocean_pi_04_quadruplets.png")

# ──────────────────────────────────────────────
# EXPORT CSV
# ──────────────────────────────────────────────
with open("ocean_pi_04_quadruplets.csv", "w", newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["quadruplet", "occ_glissant", "freq_glissant%", "occ_fixe", "freq_fixe%"])
    for q in tous_quads:
        og = compteur_glissant.get(q, 0)
        of = compteur_fixe.get(q, 0)
        writer.writerow([
            q,
            og, f"{(og/total_glissant)*100:.6f}",
            of, f"{(of/total_fixe)*100:.6f}"
        ])
print("📄 Données exportées : ocean_pi_04_quadruplets.csv")
