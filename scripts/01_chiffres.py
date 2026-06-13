"""
🌊 OCEAN PI - Étape 01 : Fréquence des chiffres simples (0-9)
=============================================================
Auteur      : RHERRAD MUSTAPHA
Date        : 2026
Description : Analyse des occurrences des chiffres 0 à 9
              dans les décimales de Pi.
"""

from mpmath import mp, pi
from collections import Counter
import matplotlib.pyplot as plt

# ──────────────────────────────────────────────
# PARAMÈTRES
# ──────────────────────────────────────────────
NB_DECIMALES = 1_000_000  # Change ici : 100_000 / 1_000_000 / 10_000_000

# ──────────────────────────────────────────────
# GÉNÉRATION DES DÉCIMALES
# ──────────────────────────────────────────────
print(f"⏳ Calcul de {NB_DECIMALES:,} décimales de Pi...")
mp.dps = NB_DECIMALES + 10  # quelques chiffres de marge

pi_str = mp.nstr(pi, NB_DECIMALES + 5, strip_zeros=False)
# On enlève "3." pour ne garder que les décimales
decimales = pi_str.replace("3.", "").replace(".", "")[:NB_DECIMALES]

print(f"✅ {len(decimales):,} décimales extraites.\n")

# ──────────────────────────────────────────────
# COMPTAGE CHIFFRES 0-9
# ──────────────────────────────────────────────
compteur = Counter(decimales)
total = len(decimales)

print("=" * 45)
print(f"{'Chiffre':>10} {'Occurrences':>15} {'Fréquence %':>12}")
print("=" * 45)

for chiffre in sorted(compteur.keys()):
    occ = compteur[chiffre]
    freq = (occ / total) * 100
    ecart = freq - 10.0  # écart par rapport à 10% théorique
    signe = "+" if ecart >= 0 else ""
    print(f"{chiffre:>10} {occ:>15,} {freq:>11.4f}%  (écart: {signe}{ecart:.4f}%)")

print("=" * 45)
print(f"{'TOTAL':>10} {total:>15,} {'100.0000%':>12}\n")

# ──────────────────────────────────────────────
# VISUALISATION
# ──────────────────────────────────────────────
chiffres = sorted(compteur.keys())
occurrences = [compteur[c] for c in chiffres]
frequences = [(compteur[c] / total) * 100 for c in chiffres]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle(f"🌊 Océan Pi — Fréquence des chiffres 0-9\n({NB_DECIMALES:,} décimales)", 
             fontsize=13, fontweight='bold')

# Graphe 1 : Occurrences brutes
bars1 = ax1.bar(chiffres, occurrences, color='steelblue', edgecolor='white', linewidth=0.5)
ax1.axhline(y=total/10, color='red', linestyle='--', linewidth=1.5, label=f'Attendu ({total//10:,})')
ax1.set_title("Occurrences brutes")
ax1.set_xlabel("Chiffre")
ax1.set_ylabel("Nombre d'occurrences")
ax1.legend()
ax1.set_xticks(range(10))

# Graphe 2 : Écart à 10%
ecarts = [f - 10.0 for f in frequences]
couleurs = ['tomato' if e < 0 else 'seagreen' for e in ecarts]
bars2 = ax2.bar(chiffres, ecarts, color=couleurs, edgecolor='white', linewidth=0.5)
ax2.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
ax2.set_title("Écart à la fréquence théorique (10%)")
ax2.set_xlabel("Chiffre")
ax2.set_ylabel("Écart (%)")
ax2.set_xticks(range(10))

plt.tight_layout()
plt.savefig("ocean_pi_01_chiffres.png", dpi=150, bbox_inches='tight')
plt.show()
print("📊 Graphique sauvegardé : ocean_pi_01_chiffres.png")
