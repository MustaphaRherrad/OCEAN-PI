"""
🌊 OCEAN PI - Étape 06 : Quintuplets + Sextuplets — 1 Milliard
===============================================================
Auteur      : Mustapha Rherrad
Date        : 2026
Description : Analyse quintuplets (00000-99999) et sextuplets
              (000000-999999) sur 1 milliard de décimales.
              - Identification des nouveaux résistants
              - Suivi hiérarchique des anciens résistants
              - Mesure de l'amplification inter-niveaux
"""

from mpmath import mp, pi
from collections import Counter
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np
import pandas as pd
import csv
import time

# ──────────────────────────────────────────────
# PARAMÈTRES
# ──────────────────────────────────────────────
NB_DECIMALES = 1_000_000_000  # 1 milliard

# Résistants connus des niveaux précédents
RESISTANTS_BAS  = {
    3: ["478", "972", "336", "377", "789"],
    4: ["2280", "7392", "4972", "6585", "8009"],
    5: ["74052", "63738", "98764", "06484", "24709"]
}
RESISTANTS_HAUT = {
    3: ["941", "577", "417", "621", "883"],
    4: ["7017", "4175", "8832", "5771", "4406"],
    5: ["16816", "86360", "86132", "80944", "84491"]
}

"""
# ──────────────────────────────────────────────
# GÉNÉRATION DES DÉCIMALES
# ──────────────────────────────────────────────
print(f"⏳ Calcul de {NB_DECIMALES:,} décimales de Pi...")
print(f"   Estimation : 2 à 4 heures. Heure de début : {time.strftime('%H:%M:%S')}")
t0 = time.time()

mp.dps = NB_DECIMALES + 10
pi_str = mp.nstr(pi, NB_DECIMALES + 5, strip_zeros=False)
decimales = pi_str.replace("3.", "").replace(".", "")[:NB_DECIMALES]

t1 = time.time()
print(f"✅ {len(decimales):,} décimales extraites en {(t1-t0)/60:.1f} minutes.\n")
"""
"""
Patch pour remplacer le calcul mpmath par lecture depuis fichier.
Colle ce bloc APRÈS les imports et AVANT l'analyse dans 06_nuit.py
"""

import os
import time

NB_DECIMALES = 1_000_000_000

# ── CHARGEMENT DEPUIS FICHIER (au lieu de mpmath) ──
FICHIER_PI = "pi_decimales.txt"

print(f"⏳ Chargement de {NB_DECIMALES:,} décimales...")
print(f"   Heure de début : {time.strftime('%H:%M:%S')}")
t0 = time.time()

if not os.path.exists(FICHIER_PI):
    print(f"❌ Fichier {FICHIER_PI} introuvable !")
    print(f"   Lance d'abord : python telecharger_pi.py")
    exit(1)

with open(FICHIER_PI, 'r') as f:
    decimales = f.read().strip()

decimales = ''.join(c for c in decimales if c.isdigit())
decimales = decimales[:NB_DECIMALES]

print(f"✅ {len(decimales):,} décimales chargées en {(time.time()-t0):.1f} sec.\n")

# ──────────────────────────────────────────────
# FONCTION ANALYSE GÉNÉRIQUE
# ──────────────────────────────────────────────
def analyser_niveau(decimales, longueur, nom, nb_sequences):
    print(f"\n{'='*60}")
    print(f"🔍 Analyse {nom} (longueur {longueur}) — fenêtre glissante")
    print(f"{'='*60}")
    t = time.time()

    sequences = [decimales[i:i+longueur] for i in range(len(decimales) - longueur + 1)]
    compteur = Counter(sequences)
    total = len(sequences)
    attendu = total / nb_sequences
    theorique = 100 / nb_sequences

    toutes = [f"{i:0{longueur}d}" for i in range(nb_sequences)]
    freqs = [(compteur.get(s, 0) / total) * 100 for s in toutes]
    absents = [s for s in toutes if compteur.get(s, 0) == 0]

    print(f"   Total analysés  : {total:,}")
    print(f"   Attendu         : {attendu:,.1f}")
    print(f"   Théorique       : {theorique:.6f}%")
    print(f"   Min             : {min(freqs):.6f}%")
    print(f"   Max             : {max(freqs):.6f}%")
    print(f"   Écart min/max   : {max(freqs)-min(freqs):.6f}%")
    print(f"   Absents         : {len(absents)}")
    if absents:
        print(f"   Exemples        : {absents[:5]}")
    print(f"   Temps           : {(time.time()-t)/60:.1f} min")

    df = pd.DataFrame({
        "sequence": toutes,
        "occurrences": [compteur.get(s, 0) for s in toutes],
        "freq%": freqs,
        "ecart": [compteur.get(s, 0) - attendu for s in toutes]
    })

    # Top/Bottom 20
    print(f"\n🔻 Top 20 MOINS fréquents :")
    print(df.nsmallest(20, "freq%")[["sequence","occurrences","freq%","ecart"]].to_string(index=False))
    print(f"\n🔺 Top 20 PLUS fréquents :")
    print(df.nlargest(20, "freq%")[["sequence","occurrences","freq%","ecart"]].to_string(index=False))

    return df, compteur, total, theorique

# ──────────────────────────────────────────────
# FONCTION SUIVI HIÉRARCHIQUE
# ──────────────────────────────────────────────
def suivi_hierarchique(df, resistants_dict, direction, longueur):
    print(f"\n{'='*60}")
    print(f"🔍 HIÉRARCHIE — Résistants {direction.upper()} au niveau {longueur}")
    print(f"{'='*60}")

    theorique = df["freq%"].mean()
    resultats = []

    for niveau, sequences in resistants_dict.items():
        print(f"\n   Niveau d'origine : {niveau}")
        for seq in sequences:
            matches = df[df["sequence"].str.contains(seq)]
            if len(matches) == 0:
                continue
            moy = matches["freq%"].mean()
            ecart = moy - theorique
            if direction == "bas":
                extreme = matches.nsmallest(1, "freq%").iloc[0]
                persiste = moy < theorique
            else:
                extreme = matches.nlargest(1, "freq%").iloc[0]
                persiste = moy > theorique

            status = "✅ PERSISTE" if persiste else "❌ S'EFFACE"
            print(f"   {seq:>8} → {len(matches):>5} séquences | moy: {moy:.6f}% | écart: {ecart:+.6f}% | {status}")
            print(f"            → Extrême: {extreme['sequence']} ({int(extreme['occurrences']):,} fois, {extreme['freq%']:.6f}%)")

            resultats.append({
                "origine_niveau": niveau,
                "sequence": seq,
                "direction": direction,
                "nb_matches": len(matches),
                "freq_moy": moy,
                "ecart": ecart,
                "persiste": persiste,
                "extreme_seq": extreme["sequence"],
                "extreme_freq": extreme["freq%"]
            })

    return pd.DataFrame(resultats)

# ──────────────────────────────────────────────
# ANALYSE QUINTUPLETS (longueur 5)
# ──────────────────────────────────────────────
df5, cpt5, tot5, th5 = analyser_niveau(decimales, 5, "Quintuplets", 100_000)
df5.to_csv("ocean_pi_06_quintuplets_1B.csv", index=False)
print("\n📄 Sauvegardé : ocean_pi_06_quintuplets_1B.csv")

res5_bas  = suivi_hierarchique(df5, RESISTANTS_BAS,  "bas",  5)
res5_haut = suivi_hierarchique(df5, RESISTANTS_HAUT, "haut", 5)

# ──────────────────────────────────────────────
# ANALYSE SEXTUPLETS (longueur 6)
# ──────────────────────────────────────────────
df6, cpt6, tot6, th6 = analyser_niveau(decimales, 6, "Sextuplets", 1_000_000)
df6.to_csv("ocean_pi_06_sextuplets_1B.csv", index=False)
print("\n📄 Sauvegardé : ocean_pi_06_sextuplets_1B.csv")

res6_bas  = suivi_hierarchique(df6, RESISTANTS_BAS,  "bas",  6)
res6_haut = suivi_hierarchique(df6, RESISTANTS_HAUT, "haut", 6)

# ──────────────────────────────────────────────
# TABLEAU DE SYNTHÈSE HIÉRARCHIQUE
# ──────────────────────────────────────────────
print(f"\n{'='*60}")
print("📊 SYNTHÈSE — Taux de persistance par niveau")
print(f"{'='*60}")

for direction, dfs in [("bas", [res5_bas, res6_bas]), ("haut", [res5_haut, res6_haut])]:
    print(f"\n Direction {direction.upper()} :")
    for niveau in [3, 4, 5]:
        for df_res in dfs:
            if len(df_res) == 0:
                continue
            sous = df_res[df_res["origine_niveau"] == niveau]
            if len(sous) == 0:
                continue
            taux = sous["persiste"].mean() * 100
            ecart_moy = sous["ecart"].mean()
            print(f"   Résistants de niveau {niveau} : {taux:.0f}% persistent | écart moyen: {ecart_moy:+.6f}%")

# ──────────────────────────────────────────────
# VISUALISATION SYNTHÈSE
# ──────────────────────────────────────────────
print("\n📊 Génération des graphiques de synthèse...")

fig, axes = plt.subplots(2, 2, figsize=(18, 12))
fig.suptitle(f"Ocean Pi — Synthese hierarchique des resistants\n({NB_DECIMALES:,} decimales)",
             fontsize=13, fontweight='bold')

# Graphe 1 : Distribution quintuplets
ax = axes[0, 0]
df5_sorted = df5.sort_values("freq%").reset_index(drop=True)
ax.plot(df5_sorted.index, df5_sorted["freq%"], color='steelblue', linewidth=0.2, alpha=0.8)
ax.axhline(y=th5/100, color='red', linestyle='--', linewidth=1.5, label=f'Theorique ({th5/100:.4f}%)')
ax.fill_between(df5_sorted.index, df5_sorted["freq%"], th5/100,
                where=df5_sorted["freq%"] < th5/100, color='tomato', alpha=0.3)
ax.fill_between(df5_sorted.index, df5_sorted["freq%"], th5/100,
                where=df5_sorted["freq%"] > th5/100, color='seagreen', alpha=0.3)
ax.set_title("Distribution quintuplets (1B decimales)")
ax.set_xlabel("Rang")
ax.set_ylabel("Frequence (%)")
ax.legend(fontsize=8)

# Graphe 2 : Distribution sextuplets
ax = axes[0, 1]
df6_sorted = df6.sort_values("freq%").reset_index(drop=True)
ax.plot(df6_sorted.index, df6_sorted["freq%"], color='steelblue', linewidth=0.1, alpha=0.8)
ax.axhline(y=th6/100, color='red', linestyle='--', linewidth=1.5, label=f'Theorique ({th6/100:.5f}%)')
ax.fill_between(df6_sorted.index, df6_sorted["freq%"], th6/100,
                where=df6_sorted["freq%"] < th6/100, color='tomato', alpha=0.3)
ax.fill_between(df6_sorted.index, df6_sorted["freq%"], th6/100,
                where=df6_sorted["freq%"] > th6/100, color='seagreen', alpha=0.3)
ax.set_title("Distribution sextuplets (1B decimales)")
ax.set_xlabel("Rang")
ax.set_ylabel("Frequence (%)")
ax.legend(fontsize=8)

# Graphe 3 : Évolution de l'écart moyen des résistants par niveau
ax = axes[1, 0]
niveaux = [3, 4, 5, 6]
couleurs_bas  = ['tomato', 'red', 'darkred', 'maroon']
couleurs_haut = ['lightgreen', 'seagreen', 'darkgreen', 'forestgreen']

for i, (seq, label) in enumerate([("478", "478 (bas)"), ("941", "941 (haut)")]):
    ecarts = []
    for n in niveaux:
        if n == 3:
            ecarts.append(-0.00099 if seq == "478" else +0.00092)
        elif n == 4:
            ecarts.append(-0.00010 if seq == "478" else +0.00009)
        elif n == 5:
            r = res5_bas if seq == "478" else res5_haut
            sous = r[r["sequence"] == seq] if len(r) > 0 else pd.DataFrame()
            ecarts.append(sous["ecart"].values[0] if len(sous) > 0 else 0)
        elif n == 6:
            r = res6_bas if seq == "478" else res6_haut
            sous = r[r["sequence"] == seq] if len(r) > 0 else pd.DataFrame()
            ecarts.append(sous["ecart"].values[0] if len(sous) > 0 else 0)
    color = 'tomato' if seq == "478" else 'seagreen'
    ax.plot(niveaux, ecarts, marker='o', color=color, label=label, linewidth=2)

ax.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
ax.set_title("Evolution de l'ecart des resistants 478 vs 941")
ax.set_xlabel("Niveau (longueur de sequence)")
ax.set_ylabel("Ecart a la theorique (%)")
ax.set_xticks(niveaux)
ax.legend()

# Graphe 4 : Histogrammes superposés
ax = axes[1, 1]
ax.hist(df5["freq%"], bins=60, alpha=0.5, color='steelblue', label='Quintuplets', density=True)
ax.hist(df6["freq%"], bins=60, alpha=0.5, color='tomato', label='Sextuplets', density=True)
ax.axvline(x=th5/100, color='blue', linestyle='--', linewidth=1, label=f'Theorique Q5')
ax.axvline(x=th6/100, color='red', linestyle='--', linewidth=1, label=f'Theorique Q6')
ax.set_title("Histogrammes des frequences — Q5 vs Q6")
ax.set_xlabel("Frequence (%)")
ax.set_ylabel("Densite")
ax.legend(fontsize=8)

plt.tight_layout()
plt.savefig("ocean_pi_06_synthese.png", dpi=150, bbox_inches='tight')
plt.show()
print("Graphique sauvegarde : ocean_pi_06_synthese.png")
print(f"\nTermine a {time.strftime('%H:%M:%S')} — Duree totale : {(time.time()-t0)/3600:.1f} heures")
