# scripts/get_pi_digits_at_position.py
"""
Cherche les 20 chiffres de π à partir d'une position p.

Convention :
    π = 3.1415926535...
    position 1  = 1
    position 2  = 4
    position 3  = 1
    position 10 = 5

Exemple :
    python scripts/get_pi_digits_at_position.py 1

Résultat attendu :
    14159265358979323846
"""

from pathlib import Path
import argparse

FICHIER_PI = Path("pi_decimales.txt")
NB_CHIFFRES = 20
CHUNK_SIZE = 8 * 1024 * 1024


def iter_decimales_apres_virgule(path: Path):
    """
    Lit le fichier en streaming et renvoie uniquement les décimales après la virgule.

    Compatible avec :
        3.1415926535...
        31415926535...
        fichier avec retours ligne / espaces
    """
    decimal_started = False

    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        while True:
            chunk = f.read(CHUNK_SIZE)

            if not chunk:
                break

            out = []

            for c in chunk:
                # Cas standard : fichier avec "3."
                if not decimal_started:
                    if c == ".":
                        decimal_started = True
                        continue

                    # Cas fichier sans point : "314159..."
                    # On saute seulement le premier 3 initial.
                    if c.isdigit():
                        if c == "3":
                            decimal_started = True
                            continue
                        else:
                            # Cas où le fichier contient déjà seulement les décimales
                            decimal_started = True
                            out.append(c)
                            continue

                    continue

                if c.isdigit():
                    out.append(c)

            if out:
                yield "".join(out)


def get_digits_at_position(path: Path, position: int, n_digits: int = 20) -> str:
    if position < 1:
        raise ValueError("La position doit être >= 1.")

    target_start = position
    target_end = position + n_digits - 1

    current_rank = 1
    result = []

    for digits in iter_decimales_apres_virgule(path):
        chunk_start = current_rank
        chunk_end = current_rank + len(digits) - 1

        # Le bloc est avant la position cherchée
        if chunk_end < target_start:
            current_rank += len(digits)
            continue

        # Le bloc est après la zone utile
        if chunk_start > target_end:
            break

        local_start = max(0, target_start - chunk_start)
        local_end = min(len(digits), target_end - chunk_start + 1)

        result.append(digits[local_start:local_end])

        if sum(len(x) for x in result) >= n_digits:
            break

        current_rank += len(digits)

    final = "".join(result)

    if len(final) < n_digits:
        raise ValueError(
            f"Impossible de lire {n_digits} chiffres à partir de la position {position:,}. "
            f"Seulement {len(final)} chiffre(s) trouvé(s)."
        )

    return final


def main():
    parser = argparse.ArgumentParser(
        description="Affiche les 20 chiffres de π à partir d'un rang décimal donné."
    )

    parser.add_argument(
        "position",
        type=int,
        help="Position p après la virgule. position 1 = première décimale.",
    )

    parser.add_argument(
        "--file",
        default=str(FICHIER_PI),
        help="Chemin du fichier π. Défaut : pi_decimales.txt",
    )

    parser.add_argument(
        "--n",
        type=int,
        default=NB_CHIFFRES,
        help="Nombre de chiffres à afficher. Défaut : 20.",
    )

    args = parser.parse_args()

    path = Path(args.file)

    if not path.exists():
        raise FileNotFoundError(f"Fichier introuvable : {path}")

    digits = get_digits_at_position(path, args.position, args.n)

    print("🌊 Lecture dans les décimales de π")
    print("=" * 60)
    print(f"Fichier       : {path}")
    print(f"Position p   : {args.position:,}")
    print(f"Nombre chiffres : {args.n}")
    print(f"Résultat     : {digits}")
    print("=" * 60)
    print("Rappel : position 1 = première décimale après la virgule.")


if __name__ == "__main__":
    main()
