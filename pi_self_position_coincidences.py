#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
pi_self_position_coincidences.py

Cherche les "coïncidences positionnelles" dans les décimales de π.

Définition utilisée :
    Une position p est une coïncidence si les chiffres de π à partir du rang p
    commencent exactement par l'écriture décimale de p.

Exemples :
    p = 1      -> on teste si le chiffre au rang 1 est "1"
    p = 19     -> on teste si les chiffres aux rangs 19-20 sont "19"
    p = 123456 -> on teste si les chiffres aux rangs 123456-123461 sont "123456"

Convention :
    rang 1 = première décimale après la virgule.
    π = 3,141592...
        rang 1 = 1
        rang 2 = 4
        rang 3 = 1

Par défaut, le script teste toutes les positions p de 1 à 999999,
c'est-à-dire toutes les séquences naturelles de 1 à 6 chiffres.

Usage :
    python pi_self_position_coincidences.py --input pi_decimales.txt

Avec CSV de sortie :
    python pi_self_position_coincidences.py --input pi_decimales.txt --output coincidences.csv

Limiter à 5 chiffres :
    python pi_self_position_coincidences.py --input pi_decimales.txt --max-length 5

Si le fichier contient "3.141592..." au lieu de seulement "141592..." :
    python pi_self_position_coincidences.py --input pi_complet.txt --pi-format full

Dépendances :
    aucune dépendance externe
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Dict, List


def detect_full_pi_format(path: Path) -> bool:
    """
    Détection simple :
    - si le début du fichier ressemble à 3.1415 ou 3,1415, on considère
      qu'il contient la partie entière 3.
    """
    with path.open("r", encoding="utf-8", errors="ignore") as f:
        head = f.read(128).lstrip()
    return head.startswith("3.") or head.startswith("3,")


def read_decimal_digits(path: Path, needed: int, pi_format: str = "auto") -> str:
    """
    Lit les chiffres décimaux nécessaires.

    pi_format :
      - "decimals" : le fichier contient seulement les décimales après la virgule
      - "full"     : le fichier contient 3.141592... ; on saute le premier 3
      - "auto"     : essaie de détecter le format automatiquement
    """
    if needed <= 0:
        return ""

    if pi_format == "auto":
        skip_first_numeric = detect_full_pi_format(path)
    elif pi_format == "full":
        skip_first_numeric = True
    elif pi_format == "decimals":
        skip_first_numeric = False
    else:
        raise ValueError("pi_format doit être 'auto', 'decimals' ou 'full'.")

    digits: List[str] = []
    skipped_integer_part = not skip_first_numeric

    with path.open("r", encoding="utf-8", errors="ignore") as f:
        while len(digits) < needed:
            chunk = f.read(1024 * 1024)
            if not chunk:
                break

            for ch in chunk:
                if not ch.isdigit():
                    continue

                if not skipped_integer_part:
                    # On saute le 3 de "3.1415..."
                    skipped_integer_part = True
                    continue

                digits.append(ch)

                if len(digits) >= needed:
                    break

    return "".join(digits)


def find_self_position_coincidences(
    digits: str,
    max_length: int = 6,
    context: int = 12,
) -> List[Dict[str, str | int]]:
    """
    Cherche les positions p telles que :
        digits[p-1 : p-1+len(str(p))] == str(p)
    """
    max_position = 10**max_length - 1
    results: List[Dict[str, str | int]] = []

    for p in range(1, max_position + 1):
        seq = str(p)
        L = len(seq)

        start = p - 1
        end = start + L

        if end > len(digits):
            break

        found = digits[start:end]

        if found == seq:
            before_start = max(0, start - context)
            after_end = min(len(digits), end + context)

            before = digits[before_start:start]
            after = digits[end:after_end]
            window = digits[before_start:after_end]

            results.append(
                {
                    "position": p,
                    "sequence": seq,
                    "length": L,
                    "context_before": before,
                    "match": found,
                    "context_after": after,
                    "window": window,
                }
            )

    return results


def write_csv(results: List[Dict[str, str | int]], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "position",
        "sequence",
        "length",
        "context_before",
        "match",
        "context_after",
        "window",
    ]

    with output_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=";")
        writer.writeheader()
        writer.writerows(results)


def print_summary(results: List[Dict[str, str | int]], max_length: int, display_limit: int) -> None:
    print("\n🔎 Résumé des coïncidences positionnelles")
    print("=" * 72)

    total = len(results)
    print(f"Longueurs testées : 1 à {max_length} chiffres")
    print(f"Total trouvé      : {total}")

    print("\n📊 Répartition par longueur")
    print("-" * 72)

    for L in range(1, max_length + 1):
        count = sum(1 for r in results if r["length"] == L)
        tested = 9 * (10 ** (L - 1))
        print(f"{L} chiffre(s) : {count:>6} trouvé(s) sur {tested:,} positions testées".replace(",", " "))

    print("\n📍 Premières coïncidences")
    print("-" * 72)

    if not results:
        print("Aucune coïncidence trouvée.")
        return

    shown = results if display_limit <= 0 else results[:display_limit]

    for r in shown:
        line = (
            f"position {int(r['position']):,} | "
            f"suite {r['sequence']} | "
            f"...{r['context_before']}[{r['match']}]{r['context_after']}..."
        )
        print(line.replace(",", " "))

    if display_limit > 0 and len(results) > display_limit:
        print(f"\n... {len(results) - display_limit} autre(s) résultat(s) non affiché(s).")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Cherche les coïncidences entre une position p et la suite de chiffres située à cette position dans π."
    )

    parser.add_argument("--input", "-i", required=True, type=Path, help="Fichier contenant les décimales de π.")
    parser.add_argument("--output", "-o", type=Path, default=Path("pi_self_position_coincidences.csv"), help="CSV de sortie.")
    parser.add_argument("--max-length", "-m", type=int, default=6, help="Longueur maximale des positions/suites à tester.")
    parser.add_argument("--context", "-c", type=int, default=12, help="Nombre de chiffres de contexte avant/après la coïncidence.")
    parser.add_argument(
        "--pi-format",
        choices=["auto", "decimals", "full"],
        default="auto",
        help="Format du fichier : decimals=141592..., full=3.141592..., auto=détection simple.",
    )
    parser.add_argument(
        "--display-limit",
        type=int,
        default=80,
        help="Nombre de résultats affichés dans la console. 0 = tout afficher.",
    )

    args = parser.parse_args()

    if args.max_length <= 0:
        raise ValueError("--max-length doit être supérieur à 0.")

    max_position = 10**args.max_length - 1
    needed_digits = max_position + args.max_length - 1 + args.context

    print("🌊 Recherche de coïncidences positionnelles dans π")
    print("=" * 72)
    print("Fichier :", args.input)
    print("Longueurs testées :", f"1 à {args.max_length}")
    print("Position maximale testée :", f"{max_position:,}".replace(",", " "))
    print("Chiffres nécessaires :", f"{needed_digits:,}".replace(",", " "))

    digits = read_decimal_digits(args.input, needed=needed_digits, pi_format=args.pi_format)

    print("Chiffres décimaux chargés :", f"{len(digits):,}".replace(",", " "))

    if len(digits) < args.max_length:
        raise RuntimeError("Pas assez de chiffres décimaux lus pour effectuer la recherche.")

    results = find_self_position_coincidences(
        digits=digits,
        max_length=args.max_length,
        context=args.context,
    )

    write_csv(results, args.output)

    print_summary(results, args.max_length, args.display_limit)

    print("\n✅ CSV généré :", args.output)
    print("Convention : rang 1 = première décimale après la virgule.")


if __name__ == "__main__":
    main()
