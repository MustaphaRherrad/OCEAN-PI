"""
🌊 OCEAN PI - Étape 05 : Quintuplets + Hiérarchie des résistants
=================================================================
Auteur      : Mustapha Rherrad
Date        : 2026
Description : Analyse des quintuplets 00000-99999 et suivi
              de la hiérarchie des résistants à travers les niveaux.
              - Nouveaux résistants au niveau 5
              - Persistance des résistants connus (478, 941...)
"""

from mpmath import mp, pi
from collections import Counter
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np
import pandas as pd
import csv

# ──────────────────────────────────────────────
# PARAMÈTRES
# ──────────────────────────────────────────────
NB_DECIMALES = 100_000_000

# Résistants connus des niveaux précédents
RESISTANTS_BAS  = ["478", "972", "336", "377", "789", "2280", "7392", "4972"]
RESISTANTS_HAUT = ["941", "577", "417", "621", "7017", "4175", "8832", "5771"]

# ──────────────────────────────────────────────
# GÉNÉRATION DES DÉCIMALES
# ──────────────────────────────────────────────
print(f"⏳ Calcul de {NB_DECIMALES:,} décimales de Pi...")
mp.dps = NB_DECIMALES + 10
pi_str = mp.nstr(pi, NB_DECIMALES + 5, strip_zeros=False)
decimales = pi_str.replace("3.", "").replace(".", "")[:NB_DECIMALES]
print(f"✅ {len(decimales):,} décimales extraites.\n")

# ──────────────────────────────────────────────
# ANALYSE QUINTUPLETS
# ──────────────────────────────────────────────
print("🔍 Calcul des quintuplets (fenêtre glissante)...")
quints = [decimales[i:i+5] for i in range(len(decimales) - 4)]
compteur = Counter(quints)
total = len(quints)
attendu = total / 100000
tous_quints = [f"{i:05d}" for i in range(100000)]

print(f"   Total quintuplets analysés : {total:,}")
print(f"   Attendu par quintuplet     : {attendu:,.1f}\n")

# ──────────────────────────────────────────────
# STATS GLOBALES
# ──────────────────────────────────────────────
freqs = [(compteur.get(q, 0) / total) * 100 for q in tous_quints]
absents = [q for q in tous_quints if compteur.get(q, 0) == 0]

print("=" * 55)
print("📊 STATS GLOBALES — Quintuplets")
print("=" * 55)
print(f"   Fréquence min  : {min(freqs):.6f}% (théorique: 0.001%)")
print(f"   Fréquence max  : {max(freqs):.6f}%")
print(f"   Écart min/max  : {max(freqs)-min(freqs):.6f}%")
if absents:
    print(f"   ⚠️  Quintuplets absents : {len(absents)}")
    print(f"   Exemples : {absents[:5]}")
else:
    print(f"   ✅ Les 100 000 quintuplets sont présents.")

# ──────────────────────────────────────────────
# TOP / BOTTOM 20
# ──────────────────────────────────────────────
df = pd.DataFrame({
    "quintuplet": tous_quints,
    "occurrences": [compteur.get(q, 0) for q in tous_quints],
    "freq%": freqs
})
df["ecart"] = df["occurrences"] - attendu

print("\n" + "=" * 55)
print("🔻 Top 20 quintuplets les MOINS fréquents :")
print("=" * 55)
print(df.nsmallest(20, "freq%")[["quintuplet","occurrences","freq%","ecart"]].to_string(index=False))

print("\n" + "=" * 55)
print("🔺 Top 20 quintuplets les PLUS fréquents :")
print("=" * 55)
print(df.nlargest(20, "freq%")[["quintuplet","occurrences","freq%","ecart"]].to_string(index=False))

# ──────────────────────────────────────────────
# HIÉRARCHIE DES RÉSISTANTS
# ──────────────────────────────────────────────
print("\n" + "=" * 55)
print("🔍 HIÉRARCHIE DES RÉSISTANTS — Persistance niveau 5")
print("=" * 55)

def analyser_resistants(sequences, label, direction):
    print(f"\n{'🔻' if direction == 'bas' else '🔺'} Résistants {label.upper()} :")
    for seq in sequences:
        # Quintuplets contenant cette séquence
        matches = df[df["quintuplet"].str.contains(seq)]
        if len(matches) == 0:
            print(f"\n   {seq} → aucun quintuplet trouvé")
            continue
        moy = matches["freq%"].mean()
        ecart_moy = moy - 0.001
        if direction == "bas":
            extreme = matches.nsmallest(1, "freq%").iloc[0]
            label_extreme = "Plus discret"
        else:
            extreme = matches.nlargest(1, "freq%").iloc[0]
            label_extreme = "Plus bavard"

        persistance = "✅ PERSISTE" if (direction == "bas" and moy < 0.001) or \
                                        (direction == "haut" and moy > 0.001) else "❌ S'EFFACE"

        print(f"\n   Séquence {seq} → {len(matches)} quintuplets")
        print(f"   Fréquence moyenne : {moy:.6f}% (théorique: 0.001%)")
        print(f"   Écart moyen       : {ecart_moy:+.6f}%")
        print(f"   {label_extreme}    : {extreme['quintuplet']} → {int(extreme['occurrences']):,} fois ({extreme['freq%']:.6f}%)")
        print(f"   Persistance       : {persistance}")

analyser_resistants(RESISTANTS_BAS,  "bas",  "bas")
analyser_resistants(RESISTANTS_HAUT, "haut", "haut")

# ──────────────────────────────────────────────
# EXPORT CSV
# ──────────────────────────────────────────────
df.to_csv("ocean_pi_05_quintuplets.csv", index=False)
print("\n📄 Données exportées : ocean_pi_05_quintuplets.csv")

# ──────────────────────────────────────────────
# VISUALISATION
# ──────────────────────────────────────────────
print("\n📊 Génération des graphiques...")

fig = plt.figure(figsize=(18, 12))
fig.suptitle(f"Ocean Pi — Quintuplets & Hierarchie des resistants\n({NB_DECIMALES:,} decimales)",
             fontsize=13, fontweight='bold')

gs = gridspec.GridSpec(2, 2, figure=fig)

# ── Graphe 1 : Distribution triée
ax1 = fig.add_subplot(gs[0, :])
df_sorted = df.sort_values("freq%").reset_index(drop=True)
ax1.plot(df_sorted.index, df_sorted["freq%"], color='steelblue', linewidth=0.3, alpha=0.8)
ax1.axhline(y=0.001, color='red', linestyle='--', linewidth=1.5, label='Theorique (0.001%)')
ax1.fill_between(df_sorted.index, df_sorted["freq%"], 0.001,
                 where=df_sorted["freq%"] < 0.001, color='tomato', alpha=0.3)
ax1.fill_between(df_sorted.index, df_sorted["freq%"], 0.001,
                 where=df_sorted["freq%"] > 0.001, color='seagreen', alpha=0.3)
# Annotations extrêmes
for _, row in df_sorted.head(3).iterrows():
    ax1.annotate(row["quintuplet"],
                xy=(row.name, row["freq%"]),
                xytext=(row.name + 500, row["freq%"] - 0.00005),
                fontsize=7, color='darkred')
for _, row in df_sorted.tail(3).iterrows():
    ax1.annotate(row["quintuplet"],
                xy=(row.name, row["freq%"]),
                xytext=(row.name - 2000, row["freq%"] + 0.00005),
                fontsize=7, color='darkgreen')
ax1.set_title("Distribution des frequences des quintuplets (triees)")
ax1.set_xlabel("Rang")
ax1.set_ylabel("Frequence (%)")
ax1.legend()

# ── Graphe 2 : Histogramme
ax2 = fig.add_subplot(gs[1, 0])
ax2.hist(df["freq%"], bins=60, color='steelblue', edgecolor='white', linewidth=0.3)
ax2.axvline(x=0.001, color='red', linestyle='--', linewidth=1.5, label='Theorique')
from scipy.stats import norm
mu, sigma = df["freq%"].mean(), df["freq%"].std()
x = np.linspace(df["freq%"].min(), df["freq%"].max(), 200)
y = norm.pdf(x, mu, sigma) * len(df) * (df["freq%"].max() - df["freq%"].min()) / 60
ax2.plot(x, y, 'r-', linewidth=2, alpha=0.7, label=f'Normale (sigma={sigma:.7f})')
ax2.set_title("Histogramme des frequences")
ax2.set_xlabel("Frequence (%)")
ax2.set_ylabel("Nombre de quintuplets")
ax2.legend(fontsize=8)

# ── Graphe 3 : Comparaison hiérarchique des résistants
ax3 = fig.add_subplot(gs[1, 1])

niveaux = ["Triplets\n(100M)", "Quadruplets\n(100M)", "Quintuplets\n(100M)"]

# Fréquences moyennes de 478 et ses descendants
freq_478_t3 = 0.09901   # triplet
freq_478_t4 = 0.00990   # quadruplets contenant 478
freq_478_t5_matches = df[df["quintuplet"].str.contains("478")]
freq_478_t5 = freq_478_t5_matches["freq%"].mean() if len(freq_478_t5_matches) > 0 else None

freq_941_t3 = 0.10092
freq_941_t4 = 0.01009
freq_941_t5_matches = df[df["quintuplet"].str.contains("941")]
freq_941_t5 = freq_941_t5_matches["freq%"].mean() if len(freq_941_t5_matches) > 0 else None

theoriques = [0.1, 0.01, 0.001]

if freq_478_t5 and freq_941_t5:
    vals_478 = [freq_478_t3, freq_478_t4 * 10, freq_478_t5 * 100]
    vals_941 = [freq_941_t3, freq_941_t4 * 10, freq_941_t5 * 100]
    # Normalisation pour comparaison visuelle (écart en %)
    ecarts_478 = [freq_478_t3 - 0.1, (freq_478_t4 - 0.01) * 10, (freq_478_t5 - 0.001) * 100]
    ecarts_941 = [freq_941_t3 - 0.1, (freq_941_t4 - 0.01) * 10, (freq_941_t5 - 0.001) * 100]

    x = np.arange(len(niveaux))
    width = 0.35
    ax3.bar(x - width/2, ecarts_478, width, label='478 (resistant bas)', color='tomato', alpha=0.8)
    ax3.bar(x + width/2, ecarts_941, width, label='941 (resistant haut)', color='seagreen', alpha=0.8)
    ax3.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
    ax3.set_title("Persistance des resistants 478 vs 941\n(ecart normalise a la theorique)")
    ax3.set_xticks(x)
    ax3.set_xticklabels(niveaux)
    ax3.set_ylabel("Ecart normalise (%)")
    ax3.legend(fontsize=8)

plt.tight_layout()
plt.savefig("ocean_pi_05_quintuplets.png", dpi=150, bbox_inches='tight')
plt.show()
print("Graphique sauvegarde : ocean_pi_05_quintuplets.png")
