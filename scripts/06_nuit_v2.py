"""
🌊 OCEAN PI - Étape 06 : Quintuplets + Sextuplets — 1 Milliard
===============================================================
Version optimisée mémoire : comptage à la volée sans liste.
"""

from collections import Counter, defaultdict
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os, time, csv

# ──────────────────────────────────────────────
# PARAMÈTRES
# ──────────────────────────────────────────────
NB_DECIMALES = 1_000_000_000
FICHIER_PI   = "pi_decimales.txt"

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

# ──────────────────────────────────────────────
# CHARGEMENT
# ──────────────────────────────────────────────
print(f"⏳ Chargement de {NB_DECIMALES:,} décimales...")
t0 = time.time()

with open(FICHIER_PI, 'r') as f:
    decimales = f.read().strip()
decimales = ''.join(c for c in decimales if c.isdigit())
decimales = decimales[:NB_DECIMALES]
print(f"✅ {len(decimales):,} décimales chargées en {time.time()-t0:.1f}s\n")

# ──────────────────────────────────────────────
# COMPTAGE OPTIMISÉ MÉMOIRE — pas de liste !
# ──────────────────────────────────────────────
def compter_sequences(decimales, longueur, taille_bloc=10_000_000):
    """
    Compte les séquences par blocs pour éviter MemoryError.
    Fenêtre glissante sans jamais créer la liste complète.
    """
    print(f"   Comptage par blocs de {taille_bloc:,}...")
    compteur = defaultdict(int)
    n = len(decimales)
    nb_blocs = (n - longueur) // taille_bloc + 1

    for bloc in range(nb_blocs):
        debut = bloc * taille_bloc
        fin   = min(debut + taille_bloc + longueur - 1, n)
        segment = decimales[debut:fin]

        for i in range(min(taille_bloc, len(segment) - longueur + 1)):
            compteur[segment[i:i+longueur]] += 1

        if bloc % 10 == 0:
            pct = min(debut / n * 100, 100)
            print(f"\r   {pct:.1f}% ({debut//1_000_000}M/{n//1_000_000}M)  blocs: {bloc}/{nb_blocs}", 
                  end="", flush=True)

    print(f"\r   100.0% — {nb_blocs} blocs traités.                    ")
    return compteur

# ──────────────────────────────────────────────
# ANALYSE GÉNÉRIQUE
# ──────────────────────────────────────────────
def analyser_niveau(decimales, longueur, nom, nb_sequences):
    print(f"\n{'='*60}")
    print(f"🔍 {nom} (longueur {longueur}) — {NB_DECIMALES:,} décimales")
    print(f"{'='*60}")
    t = time.time()

    compteur = compter_sequences(decimales, longueur)
    total    = sum(compteur.values())
    attendu  = total / nb_sequences
    theorique = 100 / nb_sequences

    toutes = [f"{i:0{longueur}d}" for i in range(nb_sequences)]
    freqs  = [(compteur.get(s, 0) / total) * 100 for s in toutes]
    absents = [s for s in toutes if compteur.get(s, 0) == 0]

    print(f"   Total    : {total:,}")
    print(f"   Attendu  : {attendu:,.1f}")
    print(f"   Min      : {min(freqs):.6f}%  (théorique: {theorique:.6f}%)")
    print(f"   Max      : {max(freqs):.6f}%")
    print(f"   Écart    : {max(freqs)-min(freqs):.6f}%")
    print(f"   Absents  : {len(absents)}")
    print(f"   Temps    : {(time.time()-t)/60:.1f} min")

    df = pd.DataFrame({
        "sequence":    toutes,
        "occurrences": [compteur.get(s, 0) for s in toutes],
        "freq%":       freqs,
        "ecart":       [compteur.get(s, 0) - attendu for s in toutes]
    })

    print(f"\n🔻 Top 20 MOINS fréquents :")
    print(df.nsmallest(20, "freq%")[["sequence","occurrences","freq%","ecart"]].to_string(index=False))
    print(f"\n🔺 Top 20 PLUS fréquents :")
    print(df.nlargest(20, "freq%")[["sequence","occurrences","freq%","ecart"]].to_string(index=False))

    return df, theorique

# ──────────────────────────────────────────────
# SUIVI HIÉRARCHIQUE
# ──────────────────────────────────────────────
def suivi_hierarchique(df, resistants_dict, direction, longueur):
    print(f"\n{'='*60}")
    print(f"🔍 Persistance résistants {direction.upper()} — niveau {longueur}")
    print(f"{'='*60}")

    theorique = df["freq%"].mean()
    resultats = []

    for niveau, sequences in resistants_dict.items():
        print(f"\n   Origine niveau {niveau} :")
        for seq in sequences:
            matches = df[df["sequence"].str.contains(seq)]
            if len(matches) == 0:
                continue
            moy   = matches["freq%"].mean()
            ecart = moy - theorique
            persiste = (direction == "bas" and moy < theorique) or \
                       (direction == "haut" and moy > theorique)

            if direction == "bas":
                extreme = matches.nsmallest(1, "freq%").iloc[0]
            else:
                extreme = matches.nlargest(1, "freq%").iloc[0]

            status = "✅" if persiste else "❌"
            print(f"   {status} {seq:>8} | {len(matches):>5} séq | moy: {moy:.6f}% | écart: {ecart:+.6f}%")
            print(f"            extrême: {extreme['sequence']} ({int(extreme['occurrences']):,} fois)")

            resultats.append({
                "niveau": niveau, "sequence": seq, "direction": direction,
                "nb_matches": len(matches), "freq_moy": moy,
                "ecart": ecart, "persiste": persiste,
                "extreme": extreme["sequence"], "extreme_freq": extreme["freq%"]
            })

    return pd.DataFrame(resultats)

# ──────────────────────────────────────────────
# ANALYSES
# ──────────────────────────────────────────────
t_global = time.time()

# Quintuplets
print(f"\n⏰ Début quintuplets : {time.strftime('%H:%M:%S')}")
df5, th5 = analyser_niveau(decimales, 5, "Quintuplets", 100_000)
df5.to_csv("data/ocean_pi_06_quintuplets_1B.csv", index=False)
res5_bas  = suivi_hierarchique(df5, RESISTANTS_BAS,  "bas",  5)
res5_haut = suivi_hierarchique(df5, RESISTANTS_HAUT, "haut", 5)

# Sextuplets
print(f"\n⏰ Début sextuplets : {time.strftime('%H:%M:%S')}")
df6, th6 = analyser_niveau(decimales, 6, "Sextuplets", 1_000_000)
df6.to_csv("data/ocean_pi_06_sextuplets_1B.csv", index=False)
res6_bas  = suivi_hierarchique(df6, RESISTANTS_BAS,  "bas",  6)
res6_haut = suivi_hierarchique(df6, RESISTANTS_HAUT, "haut", 6)

# ──────────────────────────────────────────────
# SYNTHÈSE
# ──────────────────────────────────────────────
print(f"\n{'='*60}")
print("📊 SYNTHÈSE — Taux de persistance")
print(f"{'='*60}")

for direction, dfs in [("bas", [res5_bas, res6_bas]), ("haut", [res5_haut, res6_haut])]:
    print(f"\n  Direction {direction.upper()} :")
    for niveau in [3, 4, 5]:
        for df_res in dfs:
            if len(df_res) == 0: continue
            sous = df_res[df_res["niveau"] == niveau]
            if len(sous) == 0: continue
            taux = sous["persiste"].mean() * 100
            ecart_moy = sous["ecart"].mean()
            longueur = 5 if df_res is dfs[0] else 6
            print(f"   Résistants niv.{niveau} → niveau {longueur} : "
                  f"{taux:.0f}% persistent | écart moy: {ecart_moy:+.6f}%")

# ──────────────────────────────────────────────
# VISUALISATION
# ──────────────────────────────────────────────
print("\n📊 Génération des graphiques...")
fig, axes = plt.subplots(2, 2, figsize=(18, 12))
fig.suptitle(f"Ocean Pi — Synthese 1 Milliard de decimales\nQuintuplets & Sextuplets",
             fontsize=13, fontweight='bold')

for ax, df, th, nom in [
    (axes[0,0], df5, th5, "Quintuplets"),
    (axes[0,1], df6, th6, "Sextuplets")
]:
    df_s = df.sort_values("freq%").reset_index(drop=True)
    ax.plot(df_s.index, df_s["freq%"], color='steelblue', linewidth=0.2, alpha=0.8)
    ax.axhline(y=th/100, color='red', linestyle='--', linewidth=1.5)
    ax.fill_between(df_s.index, df_s["freq%"], th/100,
                    where=df_s["freq%"] < th/100, color='tomato', alpha=0.3)
    ax.fill_between(df_s.index, df_s["freq%"], th/100,
                    where=df_s["freq%"] > th/100, color='seagreen', alpha=0.3)
    ax.set_title(f"Distribution {nom} (1B)")
    ax.set_xlabel("Rang")
    ax.set_ylabel("Frequence (%)")

for ax, df, nom in [(axes[1,0], df5, "Quintuplets"), (axes[1,1], df6, "Sextuplets")]:
    ax.hist(df["freq%"], bins=60, color='steelblue', edgecolor='white', linewidth=0.3)
    ax.axvline(x=df["freq%"].mean(), color='red', linestyle='--', linewidth=1.5)
    ax.set_title(f"Histogramme {nom} (1B)")
    ax.set_xlabel("Frequence (%)")
    ax.set_ylabel("Nombre de sequences")

plt.tight_layout()
plt.savefig("results/ocean_pi_06_synthese_1B.png", dpi=150, bbox_inches='tight')
plt.show()

duree = (time.time() - t_global) / 3600
print(f"\n✅ Termine a {time.strftime('%H:%M:%S')} — Duree totale : {duree:.1f} heures")
