# scripts/extract_second_billion_from_zip.py

from pathlib import Path
import zipfile

ZIP_PATH = Path("./data/pi_dec_1t_01.zip")
INNER_NAME = "pi_dec_1t_01.txt"

OUT_FILE = Path("data/pi_decimales_1B_2B_from_archive.txt")

# Rang décimal 1-based après la virgule :
# 1 = première décimale après la virgule
START_DECIMAL = 1_000_000_001
N_DECIMALS = 1_000_000_000

CHUNK_SIZE = 32 * 1024 * 1024


def iter_decimals_from_zip(z: zipfile.ZipFile, member_name: str):
    """
    Lit le fichier interne du ZIP et renvoie uniquement les décimales après le point.
    Compatible avec un fichier qui commence par 3.14159...
    """
    decimal_started = False

    with z.open(member_name, "r") as f:
        while True:
            raw = f.read(CHUNK_SIZE)
            if not raw:
                break

            text = raw.decode("ascii", errors="ignore")
            out = []

            for c in text:
                if not decimal_started:
                    if c == ".":
                        decimal_started = True
                    continue

                if c.isdigit():
                    out.append(c)

            if out:
                yield "".join(out)


def main():
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    print("🌊 Extraction du second milliard de décimales de π")
    print("=" * 72)
    print(f"ZIP interne : {ZIP_PATH}")
    print(f"Fichier ZIP : {INNER_NAME}")
    print(f"Sortie      : {OUT_FILE}")
    print(f"Départ      : décimale {START_DECIMAL:,}")
    print(f"Longueur    : {N_DECIMALS:,}")
    print("=" * 72)

    target_start_zero_based = START_DECIMAL - 1
    target_end = target_start_zero_based + N_DECIMALS

    seen_decimals = 0
    written = 0

    with zipfile.ZipFile(ZIP_PATH, "r") as z:
        with open(OUT_FILE, "w", encoding="ascii", newline="") as out:
            for digits in iter_decimals_from_zip(z, INNER_NAME):
                chunk_start = seen_decimals
                chunk_end = seen_decimals + len(digits)

                if chunk_end <= target_start_zero_based:
                    seen_decimals = chunk_end
                    continue

                if chunk_start >= target_end:
                    break

                local_start = max(0, target_start_zero_based - chunk_start)
                local_end = min(len(digits), target_end - chunk_start)

                piece = digits[local_start:local_end]
                out.write(piece)

                written += len(piece)
                seen_decimals = chunk_end

                print(
                    f"\r✂️ écrit {written:,}/{N_DECIMALS:,} "
                    f"({written / N_DECIMALS * 100:6.2f}%)",
                    end="",
                    flush=True,
                )

                if written >= N_DECIMALS:
                    break

    print()

    size = OUT_FILE.stat().st_size

    print(f"✅ Extraction terminée : {OUT_FILE}")
    print(f"Taille obtenue : {size:,} octets")

    if size != N_DECIMALS:
        raise ValueError(
            f"Taille incorrecte : attendu {N_DECIMALS:,}, obtenu {size:,}"
        )

    print("🏁 Second milliard prêt.")


if __name__ == "__main__":
    main()