# scripts/search_pi_sequences.py
"""
Recherche de suites numériques dans les décimales de π.

Exemple :
    python scripts/search_pi_sequences.py 63738 16816 123456789012

Options :
    --all              affiche toutes les occurrences
    --max-results 20   nombre maximum de rangs affichés par suite
    --file pi_decimales.txt

Exemples d’utilisation :
    python scripts/search_pi_sequences.py 123456 987654321
    python scripts/search_pi_sequences.py 314159 271828 --max-results 10 (affiche les 10 premières occurrences)
    python scripts/search_pi_sequences.py 314159 --all (affiche toutes les occurrences trouvées)

"""

from pathlib import Path
import argparse
import re
from collections import defaultdict


DEFAULT_FILE = Path("./pi_decimales.txt")
MIN_LEN = 5
MAX_LEN = 19


def clean_sequence(seq: str) -> str:
    return "".join(c for c in seq if c.isdigit())


def validate_sequences(raw_sequences):
    sequences = []

    for raw in raw_sequences:
        seq = clean_sequence(raw)

        if not seq:
            continue

        if not (MIN_LEN <= len(seq) <= MAX_LEN):
            raise ValueError(
                f"Suite invalide : {raw!r}. "
                f"Longueur autorisée : {MIN_LEN} à {MAX_LEN} chiffres."
            )

        sequences.append(seq)

    if not sequences:
        raise ValueError("Aucune suite valide fournie.")

    # Suppression des doublons en conservant l'ordre
    seen = set()
    unique = []

    for seq in sequences:
        if seq not in seen:
            unique.append(seq)
            seen.add(seq)

    return unique


def stream_decimal_digits(file_path: Path, chunk_size: int = 8 * 1024 * 1024):
    """
    Lit le fichier en streaming et renvoie uniquement les chiffres après la virgule.

    Compatible avec :
        3.1415...
        31415...
        fichier contenant espaces/retours ligne
    """
    decimal_started = False

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break

            out = []

            for c in chunk:
                if not decimal_started:
                    if c == ".":
                        decimal_started = True
                        continue

                    # Cas fichier sans point : 314159...
                    # On saute le premier 3 initial, puis on garde les décimales.
                    if c.isdigit():
                        if c == "3":
                            decimal_started = True
                            continue
                        else:
                            # Cas rare : fichier déjà décimal sans 3 initial.
                            decimal_started = True
                            out.append(c)
                            continue

                    continue

                if c.isdigit():
                    out.append(c)

            if out:
                yield "".join(out)


def find_occurrences(file_path: Path, sequences, max_results: int = 20, show_all: bool = False):
    """
    Recherche les occurrences des suites dans les décimales de π.

    Retourne des rangs 1-based dans les décimales :
        rang 1 = première décimale après la virgule.
    """
    max_seq_len = max(len(s) for s in sequences)
    overlap = max_seq_len - 1

    counts = defaultdict(int)
    positions = defaultdict(list)

    previous_tail = ""
    decimal_offset = 0  # nombre de décimales déjà consommées avant le chunk courant

    for chunk_index, digits in enumerate(stream_decimal_digits(file_path), start=1):
        search_area = previous_tail + digits
        base_decimal_rank = decimal_offset - len(previous_tail) + 1
        # base_decimal_rank est le rang 1-based correspondant à search_area[0]

        for seq in sequences:
            start = 0

            while True:
                idx = search_area.find(seq, start)

                if idx == -1:
                    break

                decimal_rank = base_decimal_rank + idx

                # Évite les doublons causés par la zone de chevauchement :
                # on ne compte que les occurrences qui commencent dans la nouvelle zone utile.
                if decimal_rank > decimal_offset:
                    counts[seq] += 1

                    if show_all or len(positions[seq]) < max_results:
                        positions[seq].append(decimal_rank)

                start = idx + 1  # +1 pour autoriser les occurrences chevauchantes

        decimal_offset += len(digits)
        previous_tail = search_area[-overlap:] if overlap > 0 else ""

        if chunk_index % 10 == 0:
            print(
                f"\r🔎 Décimales parcourues : {decimal_offset:,}",
                end="",
                flush=True,
            )

    print(f"\r🔎 Décimales parcourues : {decimal_offset:,}")
    return counts, positions, decimal_offset


def main():
    parser = argparse.ArgumentParser(
        description="Recherche de suites de 5 à 19 chiffres dans les décimales de π."
    )

    parser.add_argument(
        "sequences",
        nargs="+",
        help="Suites de chiffres à chercher. Longueur : 5 à 19 chiffres.",
    )

    parser.add_argument(
        "--file",
        default=str(DEFAULT_FILE),
        help="Chemin du fichier π. Défaut : pi_decimales.txt",
    )

    parser.add_argument(
        "--max-results",
        type=int,
        default=20,
        help="Nombre maximum de positions affichées par suite. Défaut : 20",
    )

    parser.add_argument(
        "--all",
        action="store_true",
        help="Afficher toutes les positions trouvées.",
    )

    args = parser.parse_args()

    file_path = Path(args.file)

    if not file_path.exists():
        raise FileNotFoundError(f"Fichier introuvable : {file_path}")

    sequences = validate_sequences(args.sequences)

    print("🌊 Recherche de suites dans π")
    print("=" * 72)
    print(f"Fichier : {file_path}")
    print(f"Suites  : {', '.join(sequences)}")
    print("=" * 72)

    counts, positions, total_decimals = find_occurrences(
        file_path=file_path,
        sequences=sequences,
        max_results=args.max_results,
        show_all=args.all,
    )

    print("\n📊 Résultats")
    print("=" * 72)

    for seq in sequences:
        count = counts[seq]
        pos = positions[seq]

        print(f"\nSuite : {seq}")
        print(f"Longueur : {len(seq)}")
        print(f"Occurrences : {count:,}")

        if count == 0:
            print("Première occurrence : absente")
        else:
            print(f"Première occurrence : rang décimal {pos[0]:,}")

            if args.all:
                print("Toutes les positions :")
            else:
                print(f"Premières positions affichées : {len(pos)} max")

            print(", ".join(f"{p:,}" for p in pos))

    print("\n" + "=" * 72)
    print(f"Décimales analysées : {total_decimals:,}")
    print("Rappel : rang 1 = première décimale après la virgule.")


if __name__ == "__main__":
    main()
