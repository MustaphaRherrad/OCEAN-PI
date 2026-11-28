"""
🌊 OCEAN PI - Étape 06 V3 : Résistance par 4 blocs indépendants
=================================================================
Auteur      : Mustapha Rherrad
Date        : 2026
Objectif : vérifier si les résistants BAS/HAUT repérés sur 1 milliard
persistent dans 4 blocs séparés et égaux de 250 millions de décimales.

Important : les fenêtres glissantes NE traversent PAS les frontières de blocs.
Chaque bloc est analysé indépendamment :
  Bloc 1 : 0M      → 250M
  Bloc 2 : 250M    → 500M
  Bloc 3 : 500M    → 750M
  Bloc 4 : 750M    → 1000M
"""

from collections import defaultdict
import gc
import os
import time

import matplotlib.pyplot as plt
import pandas as pd

# ──────────────────────────────────────────────
# PARAMÈTRES
# ──────────────────────────────────────────────
NB_DECIMALES = 1_000_000_000
FICHIER_PI   = "pi_decimales.txt"

NB_BLOCS = 4
TAILLE_BLOC_ANALYSE = NB_DECIMALES // NB_BLOCS      # 250,000,000
TAILLE_BLOC_COMPTAGE = 10_000_000                  # sous-blocs internes pour le compteur

DOSSIER_DATA = "data"
DOSSIER_RESULTS = "results"
os.makedirs(DOSSIER_DATA, exist_ok=True)
os.makedirs(DOSSIER_RESULTS, exist_ok=True)

# Les résistants détectés lors des étapes précédentes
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

NIVEAUX_ANALYSES = [
    (5, "Quintuplets", 100_000),
    (6, "Sextuplets", 1_000_000),
]

# ──────────────────────────────────────────────
# CHARGEMENT
# ──────────────────────────────────────────────
print(f"⏳ Chargement de {NB_DECIMALES:,} décimales...")
t0 = time.time()

with open(FICHIER_PI, "r", encoding="utf-8", errors="ignore") as f:
    decimales = f.read().strip()

decimales = "".join(c for c in decimales if c.isdigit())[:NB_DECIMALES]

if len(decimales) < NB_DECIMALES:
    raise ValueError(
        f"Le fichier ne contient que {len(decimales):,} décimales, "
        f"alors que NB_DECIMALES={NB_DECIMALES:,}."
    )

print(f"✅ {len(decimales):,} décimales chargées en {time.time() - t0:.1f}s\n")

# ──────────────────────────────────────────────
# OUTILS
# ──────────────────────────────────────────────
def get_bloc(decimales: str, bloc_id: int) -> tuple[str, int, int]:
    """Retourne le segment du bloc demandé, sans chevauchement inter-blocs."""
    debut = bloc_id * TAILLE_BLOC_ANALYSE
    fin = debut + TAILLE_BLOC_ANALYSE
    return decimales[debut:fin], debut, fin


def compter_sequences(segment: str, longueur: int, taille_bloc: int = TAILLE_BLOC_COMPTAGE) -> defaultdict:
    """
    Compte les séquences dans un segment indépendant.
    Les fenêtres glissantes restent strictement à l'intérieur du segment.
    """
    compteur = defaultdict(int)
    n = len(segment)
    nb_sous_blocs = (n - longueur) // taille_bloc + 1

    print(f"   Comptage par sous-blocs de {taille_bloc:,}...")

    for sous_bloc in range(nb_sous_blocs):
        debut = sous_bloc * taille_bloc
        fin = min(debut + taille_bloc + longueur - 1, n)
        morceau = segment[debut:fin]

        limite = min(taille_bloc, len(morceau) - longueur + 1)
        for i in range(limite):
            compteur[morceau[i:i + longueur]] += 1

        if sous_bloc % 5 == 0:
            pct = min(debut / n * 100, 100)
            print(
                f"\r   {pct:5.1f}% ({debut // 1_000_000}M/{n // 1_000_000}M) "
                f"sous-blocs: {sous_bloc}/{nb_sous_blocs}",
                end="",
                flush=True,
            )

    print(f"\r   100.0% — {nb_sous_blocs} sous-blocs traités.                    ")
    return compteur


def analyser_bloc(segment: str, bloc_label: str, longueur: int, nom: str, nb_sequences: int) -> tuple[pd.DataFrame, float]:
    """Analyse complète d'un niveau pour un bloc."""
    print(f"\n{'=' * 72}")
    print(f"🔍 {bloc_label} — {nom} longueur {longueur} — {len(segment):,} décimales")
    print(f"{'=' * 72}")

    t = time.time()
    compteur = compter_sequences(segment, longueur)
    total = sum(compteur.values())
    attendu = total / nb_sequences
    theorique_pct = 100 / nb_sequences

    toutes = [f"{i:0{longueur}d}" for i in range(nb_sequences)]
    occurrences = [compteur.get(s, 0) for s in toutes]
    freqs = [(x / total) * 100 for x in occurrences]

    df = pd.DataFrame({
        "bloc": bloc_label,
        "longueur": longueur,
        "sequence": toutes,
        "occurrences": occurrences,
        "freq%": freqs,
        "ecart_occ": [x - attendu for x in occurrences],
        "ecart_freq%": [f - theorique_pct for f in freqs],
    })

    absents = (df["occurrences"] == 0).sum()

    print(f"   Total fenêtres : {total:,}")
    print(f"   Attendu/séq.   : {attendu:,.3f}")
    print(f"   Théorique      : {theorique_pct:.6f}%")
    print(f"   Min            : {df['freq%'].min():.6f}%")
    print(f"   Max            : {df['freq%'].max():.6f}%")
    print(f"   Écart min/max  : {(df['freq%'].max() - df['freq%'].min()):.6f}%")
    print(f"   Absents        : {absents:,}")
    print(f"   Temps          : {(time.time() - t) / 60:.1f} min")

    print("\n🔻 Top 10 MOINS fréquents :")
    print(df.nsmallest(10, "freq%")[["sequence", "occurrences", "freq%", "ecart_occ"]].to_string(index=False))

    print("\n🔺 Top 10 PLUS fréquents :")
    print(df.nlargest(10, "freq%")[["sequence", "occurrences", "freq%", "ecart_occ"]].to_string(index=False))

    return df, theorique_pct


def suivi_hierarchique_bloc(df: pd.DataFrame, resistants_dict: dict, direction: str, longueur: int, bloc_label: str) -> pd.DataFrame:
    """Suit la persistance BAS/HAUT dans un bloc donné."""
    print(f"\n{'-' * 72}")
    print(f"🧬 {bloc_label} — Persistance {direction.upper()} → niveau {longueur}")
    print(f"{'-' * 72}")

    theorique = df["freq%"].mean()
    resultats = []

    for niveau_origine, sequences in resistants_dict.items():
        print(f"\n   Origine niveau {niveau_origine} :")

        for racine in sequences:
            # On conserve la logique de ton script V2 : la racine peut apparaître n'importe où.
            matches = df[df["sequence"].str.contains(racine, regex=False)]
            if matches.empty:
                continue

            moy = matches["freq%"].mean()
            ecart = moy - theorique
            persiste = (direction == "bas" and moy < theorique) or (direction == "haut" and moy > theorique)

            if direction == "bas":
                extreme = matches.nsmallest(1, "freq%").iloc[0]
            else:
                extreme = matches.nlargest(1, "freq%").iloc[0]

            status = "✅" if persiste else "❌"
            print(
                f"   {status} {racine:>8} | {len(matches):>5} séq | "
                f"moy: {moy:.6f}% | écart: {ecart:+.6f}% | "
                f"extrême: {extreme['sequence']} ({int(extreme['occurrences']):,})"
            )

            resultats.append({
                "bloc": bloc_label,
                "longueur_cible": longueur,
                "niveau_origine": niveau_origine,
                "racine": racine,
                "direction": direction,
                "nb_matches": len(matches),
                "freq_moy%": moy,
                "ecart_freq%": ecart,
                "persiste": bool(persiste),
                "extreme_sequence": extreme["sequence"],
                "extreme_occurrences": int(extreme["occurrences"]),
                "extreme_freq%": float(extreme["freq%"]),
            })

    return pd.DataFrame(resultats)


def synthese_multi_blocs(df_resistance: pd.DataFrame) -> pd.DataFrame:
    """Produit une synthèse 4 blocs par racine/direction/niveau cible."""
    group_cols = ["direction", "niveau_origine", "racine", "longueur_cible"]

    synth = (
        df_resistance
        .groupby(group_cols, as_index=False)
        .agg(
            blocs_testes=("bloc", "nunique"),
            blocs_persistants=("persiste", "sum"),
            ecart_moyen_freq_pct=("ecart_freq%", "mean"),
            ecart_median_freq_pct=("ecart_freq%", "median"),
            nb_matches_moyen=("nb_matches", "mean"),
        )
    )

    synth["taux_persistance%"] = synth["blocs_persistants"] / synth["blocs_testes"] * 100

    # Score simple et lisible : priorité au nombre de blocs, puis à l'intensité absolue moyenne.
    synth["score_resistance"] = synth["blocs_persistants"] + synth["ecart_moyen_freq_pct"].abs() * 1_000_000

    synth = synth.sort_values(
        ["direction", "longueur_cible", "taux_persistance%", "score_resistance"],
        ascending=[True, True, False, False]
    )

    return synth


def afficher_synthese(synth: pd.DataFrame) -> None:
    """Affiche les survivants les plus solides."""
    print(f"\n{'=' * 72}")
    print("📊 SYNTHÈSE 4 BLOCS — Résistance réelle ou miracle pipique ?")
    print(f"{'=' * 72}")

    for longueur in [5, 6]:
        for direction in ["bas", "haut"]:
            sous = synth[(synth["longueur_cible"] == longueur) & (synth["direction"] == direction)]
            if sous.empty:
                continue

            print(f"\n🧪 Niveau cible {longueur} — Direction {direction.upper()}")
            cols = [
                "niveau_origine", "racine", "blocs_persistants", "blocs_testes",
                "taux_persistance%", "ecart_moyen_freq_pct", "score_resistance"
            ]
            print(sous[cols].to_string(index=False, formatters={
                "taux_persistance%": "{:.0f}".format,
                "ecart_moyen_freq_pct": "{:+.8f}".format,
                "score_resistance": "{:.3f}".format,
            }))

            survivants = sous[sous["blocs_persistants"] >= 3]
            if len(survivants) > 0:
                print("\n   🏆 Survivants sérieux, au moins 3 blocs sur 4 :")
                print(survivants[["niveau_origine", "racine", "blocs_persistants", "ecart_moyen_freq_pct"]].to_string(
                    index=False,
                    formatters={"ecart_moyen_freq_pct": "{:+.8f}".format}
                ))
            else:
                print("\n   Aucun survivant à 3/4 blocs dans cette catégorie.")


def graphique_synthese(synth: pd.DataFrame) -> None:
    """Génère un graphique simple : nombre de blocs persistants par racine."""
    print("\n📊 Génération du graphique de stabilité 4 blocs...")

    for longueur in [5, 6]:
        fig, axes = plt.subplots(2, 1, figsize=(16, 10), sharex=False)
        fig.suptitle(
            f"Ocean Pi — Résistance sur 4 blocs indépendants — niveau cible {longueur}",
            fontsize=14,
            fontweight="bold"
        )

        for ax, direction in zip(axes, ["bas", "haut"]):
            sous = synth[(synth["longueur_cible"] == longueur) & (synth["direction"] == direction)].copy()
            sous["label"] = sous["niveau_origine"].astype(str) + ":" + sous["racine"]
            sous = sous.sort_values(["blocs_persistants", "ecart_moyen_freq_pct"], ascending=[False, True])

            ax.bar(sous["label"], sous["blocs_persistants"])
            ax.axhline(3, linestyle="--", linewidth=1)
            ax.set_ylim(0, 4.3)
            ax.set_ylabel("Blocs persistants / 4")
            ax.set_title(f"Direction {direction.upper()}")
            ax.tick_params(axis="x", rotation=60)

        plt.tight_layout()
        chemin = os.path.join(DOSSIER_RESULTS, f"ocean_pi_06_resistance_4_blocs_niveau_{longueur}.png")
        plt.savefig(chemin, dpi=150, bbox_inches="tight")
        print(f"   ✅ Graphique sauvegardé : {chemin}")
        plt.close(fig)


# ──────────────────────────────────────────────
# EXÉCUTION PRINCIPALE
# ──────────────────────────────────────────────
t_global = time.time()
resultats_resistance = []
resume_distribution = []

for bloc_id in range(NB_BLOCS):
    bloc_label = f"B{bloc_id + 1}_{bloc_id * 250}-{(bloc_id + 1) * 250}M"
    segment, debut, fin = get_bloc(decimales, bloc_id)

    print(f"\n\n{'#' * 72}")
    print(f"🧱 BLOC {bloc_id + 1}/4 : positions {debut:,} → {fin:,} ({len(segment):,} décimales)")
    print(f"{'#' * 72}")

    for longueur, nom, nb_sequences in NIVEAUX_ANALYSES:
        df, theorique = analyser_bloc(segment, bloc_label, longueur, nom, nb_sequences)

        # CSV lourd mais utile pour vérifier les extrêmes bloc par bloc.
        chemin_csv = os.path.join(DOSSIER_DATA, f"ocean_pi_06_{nom.lower()}_{bloc_label}.csv")
        df.to_csv(chemin_csv, index=False)
        print(f"   💾 CSV distribution sauvegardé : {chemin_csv}")

        resume_distribution.append({
            "bloc": bloc_label,
            "longueur": longueur,
            "nom": nom,
            "total_fenetres": int(df["occurrences"].sum()),
            "theorique_freq%": theorique,
            "min_freq%": float(df["freq%"].min()),
            "max_freq%": float(df["freq%"].max()),
            "ecart_min_max_freq%": float(df["freq%"].max() - df["freq%"].min()),
            "absents": int((df["occurrences"] == 0).sum()),
        })

        res_bas = suivi_hierarchique_bloc(df, RESISTANTS_BAS, "bas", longueur, bloc_label)
        res_haut = suivi_hierarchique_bloc(df, RESISTANTS_HAUT, "haut", longueur, bloc_label)

        resultats_resistance.extend([res_bas, res_haut])

        # Libération mémoire avant de passer au niveau/bloc suivant.
        del df, res_bas, res_haut
        gc.collect()

# ──────────────────────────────────────────────
# SORTIES FINALES
# ──────────────────────────────────────────────
df_distribution = pd.DataFrame(resume_distribution)
df_distribution.to_csv(os.path.join(DOSSIER_DATA, "ocean_pi_06_resume_distribution_4_blocs.csv"), index=False)

if resultats_resistance:
    df_resistance = pd.concat(resultats_resistance, ignore_index=True)
else:
    df_resistance = pd.DataFrame()

df_resistance.to_csv(os.path.join(DOSSIER_DATA, "ocean_pi_06_resistance_detail_4_blocs.csv"), index=False)

synth = synthese_multi_blocs(df_resistance)
synth.to_csv(os.path.join(DOSSIER_DATA, "ocean_pi_06_resistance_synthese_4_blocs.csv"), index=False)

afficher_synthese(synth)
graphique_synthese(synth)

print("\n💾 Fichiers générés :")
print(f"   - {DOSSIER_DATA}/ocean_pi_06_resume_distribution_4_blocs.csv")
print(f"   - {DOSSIER_DATA}/ocean_pi_06_resistance_detail_4_blocs.csv")
print(f"   - {DOSSIER_DATA}/ocean_pi_06_resistance_synthese_4_blocs.csv")
print(f"   - {DOSSIER_RESULTS}/ocean_pi_06_resistance_4_blocs_niveau_5.png")
print(f"   - {DOSSIER_RESULTS}/ocean_pi_06_resistance_4_blocs_niveau_6.png")

print(f"\n✅ Terminé à {time.strftime('%H:%M:%S')} — Durée totale : {(time.time() - t_global) / 3600:.2f} h")
