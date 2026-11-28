# scripts/07_septuplets.py

"""
🌊 OCEAN PI — Étape 07 : Septuplets dans le premier milliard

Objectifs :
- compter toutes les suites de 7 chiffres ;
- sortir les top BAS / HAUT ;
- tester la persistance des médaillés 63738 BAS et 16816 HAUT au niveau 7 ;
- sauvegarder les résultats en CSV.

Le fichier pi_decimales.txt peut commencer par :
    3.141592...
Le script enlève automatiquement le "3." et analyse seulement les décimales.
"""

from pathlib import Path
import time
import numpy as np
import pandas as pd

FICHIER_PI = Path("./pi_decimales.txt")

NB_DECIMALES = 1_000_000_000
LONGUEUR = 7
NB_SEQUENCES = 10 ** LONGUEUR

OUT_DIR = Path("./data")
RESULTS_DIR = Path("results")

TOP_N = 50

RACINES_TEST = [
    {"racine": "63738", "direction": "bas", "label": "or_bas_5"},
    {"racine": "16816", "direction": "haut", "label": "or_haut_5"},
    {"racine": "2146689", "direction": "bas", "label": "candidate_bas_7"},
]


def lire_decimales(path: Path, nb_decimales: int) -> str:
    print(f"⏳ Chargement de {nb_decimales:,} décimales depuis {path}...")

    t0 = time.time()

    txt = path.read_text(encoding="utf-8", errors="ignore")
    digits = "".join(c for c in txt if c.isdigit())

    # Si le fichier commence par le 3 initial de π, on l’enlève.
    if digits.startswith("3"):
        digits = digits[1:]

    digits = digits[:nb_decimales]

    if len(digits) < nb_decimales:
        raise ValueError(
            f"Pas assez de décimales : {len(digits):,} trouvées, "
            f"{nb_decimales:,} attendues."
        )

    print(f"✅ {len(digits):,} décimales chargées en {time.time() - t0:.1f}s")
    return digits


def compter_septuplets(decimales: str) -> np.ndarray:
    """
    Compte les septuplets avec un rolling integer.

    Exemple :
        1234567 -> index 1234567
        0000123 -> index 123

    Le formatage avec zfill(7) sera fait uniquement à la sortie.
    """
    print("\n🔍 Comptage des septuplets...")
    t0 = time.time()

    counts = np.zeros(NB_SEQUENCES, dtype=np.uint32)

    n = len(decimales)
    total_fenetres = n - LONGUEUR + 1

    # Initialisation des 7 premiers chiffres
    val = 0
    for c in decimales[:LONGUEUR]:
        val = val * 10 + (ord(c) - 48)

    counts[val] += 1

    modulo = 10 ** (LONGUEUR - 1)

    for i in range(LONGUEUR, n):
        digit = ord(decimales[i]) - 48

        # retire le premier chiffre, décale, ajoute le nouveau
        val = (val % modulo) * 10 + digit
        counts[val] += 1

        if i % 10_000_000 == 0:
            pct = i / n * 100
            print(f"\r   {pct:6.2f}% — position {i:,}/{n:,}", end="", flush=True)

    print(f"\r   100.00% — {total_fenetres:,} fenêtres traitées.")
    print(f"✅ Comptage terminé en {(time.time() - t0) / 60:.1f} min")

    return counts


def sequence_str(i: int) -> str:
    return f"{i:0{LONGUEUR}d}"


def analyser_distribution(counts: np.ndarray):
    print("\n📊 Analyse distribution niveau 7")

    total = int(counts.sum())
    attendu = total / NB_SEQUENCES
    theorique_pct = 100 / NB_SEQUENCES

    min_occ = int(counts.min())
    max_occ = int(counts.max())
    absents = int((counts == 0).sum())

    print(f"Total fenêtres : {total:,}")
    print(f"Attendu/séq.   : {attendu:.3f}")
    print(f"Théorique      : {theorique_pct:.8f}%")
    print(f"Min occurrences: {min_occ}")
    print(f"Max occurrences: {max_occ}")
    print(f"Absents        : {absents:,}")

    idx_bas = np.argsort(counts)[:TOP_N]
    idx_haut = np.argsort(counts)[-TOP_N:][::-1]

    df_bas = pd.DataFrame({
        "sequence": [sequence_str(int(i)) for i in idx_bas],
        "occurrences": [int(counts[i]) for i in idx_bas],
    })

    df_haut = pd.DataFrame({
        "sequence": [sequence_str(int(i)) for i in idx_haut],
        "occurrences": [int(counts[i]) for i in idx_haut],
    })

    df_bas["ecart_occ"] = df_bas["occurrences"] - attendu
    df_haut["ecart_occ"] = df_haut["occurrences"] - attendu
    df_bas["freq_pct"] = df_bas["occurrences"] / total * 100
    df_haut["freq_pct"] = df_haut["occurrences"] / total * 100

    print("\n🔻 Top BAS niveau 7")
    print(df_bas.head(20).to_string(index=False))

    print("\n🔺 Top HAUT niveau 7")
    print(df_haut.head(20).to_string(index=False))

    OUT_DIR.mkdir(exist_ok=True)
    df_bas.to_csv(OUT_DIR / "ocean_pi_07_septuplets_top_bas.csv", index=False)
    df_haut.to_csv(OUT_DIR / "ocean_pi_07_septuplets_top_haut.csv", index=False)

    resume = pd.DataFrame([{
        "longueur": LONGUEUR,
        "total_fenetres": total,
        "attendu": attendu,
        "theorique_pct": theorique_pct,
        "min_occurrences": min_occ,
        "max_occurrences": max_occ,
        "absents": absents,
    }])

    resume.to_csv(OUT_DIR / "ocean_pi_07_resume_distribution.csv", index=False)

    return total, attendu


def tester_racines(counts: np.ndarray, total_fenetres: int):
    print("\n🧬 Test des racines au niveau 7")

    rows = []

    for item in RACINES_TEST:
        racine = item["racine"]
        direction = item["direction"]
        label = item["label"]

        matches_idx = []

        # Parcours des 10M séquences possibles.
        # C’est acceptable car on ne le fait que pour quelques racines.
        for i in range(NB_SEQUENCES):
            s = f"{i:07d}"
            if racine in s:
                matches_idx.append(i)

        occ = int(counts[matches_idx].sum())
        nb_matches = len(matches_idx)

        attendu = total_fenetres * nb_matches / NB_SEQUENCES
        ecart = occ - attendu

        freq_pct = occ / total_fenetres * 100
        freq_attendue_pct = nb_matches / NB_SEQUENCES * 100

        persiste = (
            direction == "bas" and occ < attendu
        ) or (
            direction == "haut" and occ > attendu
        )

        if direction == "bas":
            extreme_i = min(matches_idx, key=lambda x: counts[x])
        else:
            extreme_i = max(matches_idx, key=lambda x: counts[x])

        status = "✅" if persiste else "❌"

        print(
            f"{status} {racine:>8} {direction.upper()} | "
            f"{nb_matches:>4} séq | "
            f"occ={occ:,} | attendu={attendu:,.2f} | "
            f"écart={ecart:+,.2f} | "
            f"extrême={sequence_str(extreme_i)} ({int(counts[extreme_i])})"
        )

        rows.append({
            "racine": racine,
            "label": label,
            "direction_attendue": direction,
            "longueur_cible": LONGUEUR,
            "nb_sequences_match": nb_matches,
            "occurrences_observees": occ,
            "occurrences_attendues": attendu,
            "ecart_occurrences": ecart,
            "freq_observee_pct": freq_pct,
            "freq_attendue_pct": freq_attendue_pct,
            "persiste": persiste,
            "extreme_sequence": sequence_str(extreme_i),
            "extreme_occurrences": int(counts[extreme_i]),
        })

    df = pd.DataFrame(rows)
    df.to_csv(OUT_DIR / "ocean_pi_07_test_racines.csv", index=False)

    print(f"\n💾 Résultats racines : {OUT_DIR / 'ocean_pi_07_test_racines.csv'}")


def main():
    t0 = time.time()

    OUT_DIR.mkdir(exist_ok=True)
    RESULTS_DIR.mkdir(exist_ok=True)

    decimales = lire_decimales(FICHIER_PI, NB_DECIMALES)
    counts = compter_septuplets(decimales)

    # Sauvegarde brute compacte : 10M entiers uint32 ≈ 40 Mo
    np.save(OUT_DIR / "ocean_pi_07_septuplets_counts.npy", counts)
    print(f"💾 Comptage brut sauvegardé : {OUT_DIR / 'ocean_pi_07_septuplets_counts.npy'}")

    total, attendu = analyser_distribution(counts)
    tester_racines(counts, total)

    print("\n🏁 Terminé.")
    print(f"Durée totale : {(time.time() - t0) / 60:.1f} min")


if __name__ == "__main__":
    main()