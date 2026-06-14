# scripts/test_external_medalists.py

from pathlib import Path
from collections import defaultdict
import pandas as pd

FICHIER = Path("data/pi_external_1B_1B10M.txt")

RACINES = [
    {"racine": "63738", "direction": "bas",  "medaille": "or_bas"},
    {"racine": "16816", "direction": "haut", "medaille": "or_haut"},
]

LONGUEURS = [5, 6]

OUT_CSV = Path("data/pi_external_1B_1B10M_medalists.csv")


def compter_sequences_ciblees(decimales: str, longueur: int, racines):
    """
    Compte uniquement :
    - la racine niveau 5 elle-même si longueur=5
    - les extensions contenant la racine si longueur=6
    """
    n = len(decimales)
    total_fenetres = n - longueur + 1

    compteurs = {r["racine"]: defaultdict(int) for r in racines}

    for i in range(total_fenetres):
        seq = decimales[i:i+longueur]

        for r in racines:
            racine = r["racine"]

            if longueur == len(racine):
                if seq == racine:
                    compteurs[racine][seq] += 1
            else:
                if racine in seq:
                    compteurs[racine][seq] += 1

        if i % 1_000_000 == 0 and i > 0:
            print(f"\r   niveau {longueur} : {i:,}/{total_fenetres:,}", end="", flush=True)

    print(f"\r   niveau {longueur} : {total_fenetres:,}/{total_fenetres:,}")

    return compteurs, total_fenetres


def main():
    print("🌊 Test hors-échantillon — médaillés pipiques")
    print("=" * 72)

    if not FICHIER.exists():
        raise FileNotFoundError(FICHIER)

    decimales = FICHIER.read_text(encoding="ascii").strip()
    decimales = "".join(c for c in decimales if c.isdigit())

    print(f"Décimales chargées : {len(decimales):,}")
    print(f"Fichier : {FICHIER}")
    print("=" * 72)

    rows = []

    for longueur in LONGUEURS:
        print(f"\n🔍 Analyse niveau {longueur}")

        compteurs, total_fenetres = compter_sequences_ciblees(
            decimales,
            longueur,
            RACINES
        )

        nb_sequences_total = 10 ** longueur
        attendu_global = total_fenetres / nb_sequences_total
        freq_theorique = 100 / nb_sequences_total

        for r in RACINES:
            racine = r["racine"]
            direction = r["direction"]

            compteur = compteurs[racine]
            total_occ = sum(compteur.values())

            if longueur == 5:
                # Une seule séquence : 63738 ou 16816
                nb_extensions = 1
                attendu_famille = attendu_global
            else:
                # Pour une racine de longueur 5 dans une fenêtre de longueur 6 :
                # x63738 ou 63738x = 20 extensions théoriques,
                # mais attention : si chevauchement impossible ici, c'est bien 20 cas.
                nb_extensions = 20
                attendu_famille = attendu_global * nb_extensions

            freq_observee = (total_occ / total_fenetres) * 100
            freq_attendue = freq_theorique * nb_extensions
            ecart_occ = total_occ - attendu_famille
            ecart_freq = freq_observee - freq_attendue

            persiste = (
                (direction == "bas" and total_occ < attendu_famille)
                or
                (direction == "haut" and total_occ > attendu_famille)
            )

            if compteur:
                if direction == "bas":
                    extreme_seq, extreme_occ = min(compteur.items(), key=lambda x: x[1])
                else:
                    extreme_seq, extreme_occ = max(compteur.items(), key=lambda x: x[1])
            else:
                extreme_seq, extreme_occ = "", 0

            status = "✅" if persiste else "❌"

            print(
                f"{status} {racine} {direction.upper()} | "
                f"niveau {longueur} | "
                f"occ={total_occ:,} | attendu={attendu_famille:,.2f} | "
                f"écart={ecart_occ:+,.2f} | "
                f"freq={freq_observee:.8f}% | attendu%={freq_attendue:.8f}%"
            )

            if longueur == 6:
                print(f"      extrême extension : {extreme_seq} ({extreme_occ})")

            rows.append({
                "bloc": "1B_1B10M",
                "longueur": longueur,
                "racine": racine,
                "direction_attendue": direction,
                "total_fenetres": total_fenetres,
                "occurrences_observees": total_occ,
                "occurrences_attendues": attendu_famille,
                "ecart_occurrences": ecart_occ,
                "freq_observee_pct": freq_observee,
                "freq_attendue_pct": freq_attendue,
                "persiste": persiste,
                "extreme_sequence": extreme_seq,
                "extreme_occurrences": extreme_occ,
            })

    df = pd.DataFrame(rows)
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_CSV, index=False)

    print("\n" + "=" * 72)
    print("📊 Synthèse")
    print("=" * 72)

    print(df[[
        "longueur",
        "racine",
        "direction_attendue",
        "occurrences_observees",
        "occurrences_attendues",
        "ecart_occurrences",
        "persiste",
    ]].to_string(index=False))

    print(f"\n💾 Résultats sauvegardés : {OUT_CSV}")


if __name__ == "__main__":
    main()