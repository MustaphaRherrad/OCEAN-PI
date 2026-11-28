# scripts/test_medalists_second_billion.py

from pathlib import Path
from collections import defaultdict
import pandas as pd

FICHIER = Path("data/pi_decimales_1B_2B_from_archive.txt")

RACINES = [
    {"racine": "63738", "direction": "bas",  "medaille": "or_bas_interne"},
    {"racine": "16816", "direction": "haut", "medaille": "or_haut_interne"},
    {"racine": "2146689", "direction": "bas", "medaille": "bronze_bas_7"},
]

LONGUEURS = [5, 6, 7]

OUT_CSV = Path("data/pi_second_billion_medalists_5_6_7.csv")


def compter_racines(decimales: str, longueur: int, racines):
    n = len(decimales)
    total_fenetres = n - longueur + 1

    compteurs = {r["racine"]: defaultdict(int) for r in racines}

    for i in range(total_fenetres):
        seq = decimales[i:i + longueur]

        for r in racines:
            racine = r["racine"]

            if len(racine) > longueur:
                continue

            if longueur == len(racine):
                if seq == racine:
                    compteurs[racine][seq] += 1
            else:
                if racine in seq:
                    compteurs[racine][seq] += 1

        if i % 10_000_000 == 0 and i > 0:
            print(
                f"\r   niveau {longueur} : {i:,}/{total_fenetres:,}",
                end="",
                flush=True,
            )

    print(f"\r   niveau {longueur} : {total_fenetres:,}/{total_fenetres:,}")
    return compteurs, total_fenetres


def nb_extensions_theorique(racine: str, longueur: int) -> int:
    """
    Nombre théorique de séquences de longueur cible contenant la racine.
    Pour racine longueur 5 :
      niveau 5 -> 1
      niveau 6 -> 20
      niveau 7 -> 300
    Pour racine longueur 7 :
      niveau 7 -> 1
    """
    r = len(racine)

    if longueur < r:
        return 0

    if longueur == r:
        return 1

    if r == 5 and longueur == 6:
        return 20

    if r == 5 and longueur == 7:
        return 300

    return None


def main():
    print("🌊 Test hors-échantillon — second milliard complet")
    print("=" * 72)

    if not FICHIER.exists():
        raise FileNotFoundError(FICHIER)

    decimales = FICHIER.read_text(encoding="ascii").strip()
    decimales = "".join(c for c in decimales if c.isdigit())

    print(f"Fichier : {FICHIER}")
    print(f"Décimales chargées : {len(decimales):,}")

    if len(decimales) != 1_000_000_000:
        raise ValueError("Le fichier ne contient pas exactement 1 milliard de décimales.")

    rows = []

    for longueur in LONGUEURS:
        print(f"\n🔍 Analyse niveau {longueur}")

        racines_valides = [r for r in RACINES if len(r["racine"]) <= longueur]

        compteurs, total_fenetres = compter_racines(
            decimales,
            longueur,
            racines_valides,
        )

        nb_sequences_total = 10 ** longueur
        attendu_par_sequence = total_fenetres / nb_sequences_total

        for r in racines_valides:
            racine = r["racine"]
            direction = r["direction"]

            nb_ext = nb_extensions_theorique(racine, longueur)

            if nb_ext is None:
                continue

            compteur = compteurs[racine]
            total_occ = sum(compteur.values())

            attendu = attendu_par_sequence * nb_ext
            ecart = total_occ - attendu

            freq_observee = total_occ / total_fenetres * 100
            freq_attendue = nb_ext / nb_sequences_total * 100

            persiste = (
                direction == "bas" and total_occ < attendu
            ) or (
                direction == "haut" and total_occ > attendu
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
                f"{status} {racine:>8} {direction.upper()} | "
                f"niveau {longueur} | "
                f"occ={total_occ:,} | attendu={attendu:,.2f} | "
                f"écart={ecart:+,.2f} | "
                f"freq={freq_observee:.8f}% | attendu%={freq_attendue:.8f}%"
            )

            if longueur > len(racine):
                print(f"      extrême extension : {extreme_seq} ({extreme_occ})")

            rows.append({
                "bloc": "1B_2B",
                "longueur": longueur,
                "racine": racine,
                "direction_attendue": direction,
                "total_fenetres": total_fenetres,
                "nb_extensions": nb_ext,
                "occurrences_observees": total_occ,
                "occurrences_attendues": attendu,
                "ecart_occurrences": ecart,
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
    print("📊 Synthèse second milliard")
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