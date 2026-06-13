"""
🌊 OCEAN PI - Résistants des quadruplets
=========================================
On cherche si les triplets résistants (478, 941...)
persistent dans les quadruplets.
"""

import pandas as pd

# ──────────────────────────────────────────────
# CHARGEMENT
# ──────────────────────────────────────────────
df = pd.read_csv("ocean_pi_04_quadruplets.csv", dtype={"quadruplet": str})
df["freq"] = df["freq_glissant%"].astype(float)

total = df["occ_glissant"].sum()
attendu = total / 10000

print(f"Total quadruplets analysés : {total:,}")
print(f"Attendu par quadruplet     : {attendu:,.1f}\n")

# ──────────────────────────────────────────────
# TOP / BOTTOM 20
# ──────────────────────────────────────────────
print("=" * 55)
print("🔻 Top 20 quadruplets les MOINS fréquents :")
print("=" * 55)
bottom = df.nsmallest(20, "freq")[["quadruplet","occ_glissant","freq_glissant%"]]
bottom["écart"] = bottom["occ_glissant"] - attendu
print(bottom.to_string(index=False))

print("\n" + "=" * 55)
print("🔺 Top 20 quadruplets les PLUS fréquents :")
print("=" * 55)
top = df.nlargest(20, "freq")[["quadruplet","occ_glissant","freq_glissant%"]]
top["écart"] = top["occ_glissant"] - attendu
print(top.to_string(index=False))

# ──────────────────────────────────────────────
# EST-CE QUE 478 ET 941 PERSISTENT ?
# ──────────────────────────────────────────────
print("\n" + "=" * 55)
print("🔍 Les triplets résistants persistent-ils ?")
print("=" * 55)

resistants_bas  = ["478", "972", "336", "377", "789"]
resistants_haut = ["941", "577", "417", "87",  "621"]

print("\n🔻 Anciens résistants BAS — leurs quadruplets :")
for t in resistants_bas:
    quads = df[df["quadruplet"].str.contains(f"^{t}|{t}$|^.{t}|{t}.$")]
    if len(quads) > 0:
        mean_freq = quads["freq"].mean()
        min_quad  = quads.nsmallest(1, "freq").iloc[0]
        print(f"\n   Triplet {t} → {len(quads)} quadruplets contenant '{t}'")
        print(f"   Fréquence moyenne : {mean_freq:.5f}% (théorique: 0.01000%)")
        print(f"   Plus discret : {min_quad['quadruplet']} → {min_quad['occ_glissant']:,} fois ({min_quad['freq_glissant%']:.5f}%)")

print("\n🔺 Anciens résistants HAUT — leurs quadruplets :")
for t in resistants_haut:
    quads = df[df["quadruplet"].str.contains(f"^{t}|{t}$|^.{t}|{t}.$")]
    if len(quads) > 0:
        mean_freq = quads["freq"].mean()
        max_quad  = quads.nlargest(1, "freq").iloc[0]
        print(f"\n   Triplet {t} → {len(quads)} quadruplets contenant '{t}'")
        print(f"   Fréquence moyenne : {mean_freq:.5f}% (théorique: 0.01000%)")
        print(f"   Plus bavard : {max_quad['quadruplet']} → {max_quad['occ_glissant']:,} fois ({max_quad['freq_glissant%']:.5f}%)")

# ──────────────────────────────────────────────
# VISUALISATION — ÉCARTS
# ──────────────────────────────────────────────
import matplotlib.pyplot as plt
import numpy as np

df_sorted = df.sort_values("freq").reset_index(drop=True)
df_sorted["ecart"] = df_sorted["freq"] - 0.01

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 10))
fig.suptitle("🌊 Océan Pi — Résistants des quadruplets\n(100,000,000 décimales)", 
             fontsize=13, fontweight='bold')

# Graphe 1 : Distribution des fréquences
ax1.plot(df_sorted.index, df_sorted["freq"], color='steelblue', linewidth=0.5, alpha=0.7)
ax1.axhline(y=0.01, color='red', linestyle='--', linewidth=1.5, label='Théorique (0.01%)')
ax1.fill_between(df_sorted.index, df_sorted["freq"], 0.01,
                 where=df_sorted["freq"] < 0.01, color='tomato', alpha=0.3, label='Sous théorique')
ax1.fill_between(df_sorted.index, df_sorted["freq"], 0.01,
                 where=df_sorted["freq"] > 0.01, color='seagreen', alpha=0.3, label='Sur théorique')
ax1.set_title("Distribution des fréquences (triées)")
ax1.set_xlabel("Rang (0=moins fréquent, 9999=plus fréquent)")
ax1.set_ylabel("Fréquence (%)")
ax1.legend()

# Annotations des extrêmes
bottom5 = df_sorted.head(5)
top5 = df_sorted.tail(5)
for _, row in pd.concat([bottom5, top5]).iterrows():
    ax1.annotate(row["quadruplet"], 
                xy=(row.name, row["freq"]),
                xytext=(row.name, row["freq"] + (0.0002 if row["freq"] > 0.01 else -0.0002)),
                fontsize=7, ha='center', color='darkred' if row["freq"] < 0.01 else 'darkgreen')

# Graphe 2 : Histogramme des fréquences
ax2.hist(df_sorted["freq"], bins=50, color='steelblue', edgecolor='white', linewidth=0.5)
ax2.axvline(x=0.01, color='red', linestyle='--', linewidth=1.5, label='Théorique (0.01%)')
ax2.set_title("Histogramme des fréquences — forme de la distribution")
ax2.set_xlabel("Fréquence (%)")
ax2.set_ylabel("Nombre de quadruplets")
ax2.legend()

# Courbe normale théorique
mu = df_sorted["freq"].mean()
sigma = df_sorted["freq"].std()
x = np.linspace(df_sorted["freq"].min(), df_sorted["freq"].max(), 100)
from scipy.stats import norm
y = norm.pdf(x, mu, sigma) * len(df_sorted) * (df_sorted["freq"].max() - df_sorted["freq"].min()) / 50
ax2.plot(x, y, 'r-', linewidth=2, alpha=0.7, label=f'Normale théorique (σ={sigma:.6f})')
ax2.legend()

plt.tight_layout()
plt.savefig("ocean_pi_resistants_quads.png", dpi=150, bbox_inches='tight')
plt.show()
print("\n📊 Graphique sauvegardé : ocean_pi_resistants_quads.png")
