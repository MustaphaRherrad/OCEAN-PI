# scripts/download_pi_external_10M.py

from pathlib import Path
import time
import requests

API_URL = "https://api.pi.delivery/v1/pi"

OUT_FILE = Path("data/pi_external_1B_1B10M.txt")
STATE_FILE = Path("data/pi_external_1B_1B10M.state.txt")

# On veut les décimales après le premier milliard.
# API start=0 -> chiffre 3
# API start=1 -> première décimale après la virgule
API_START_FIRST_EXTERNAL_DECIMAL = 1_000_000_001

TOTAL_DIGITS = 10_000_000
REQUEST_SIZE = 1000

MAX_RETRIES = 8
TIMEOUT = 60
SLEEP = 0.03


def only_digits(s: str) -> str:
    return "".join(c for c in s if c.isdigit())


def fetch_digits(start: int, n: int) -> str:
    params = {"start": start, "numberOfDigits": n}

    last_error = None

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            r = requests.get(API_URL, params=params, timeout=TIMEOUT)

            if r.status_code != 200:
                raise RuntimeError(f"{r.status_code} — {r.text[:100]}")

            data = r.json()
            digits = only_digits(data.get("content", ""))

            if len(digits) != n:
                raise ValueError(f"Demandé {n}, reçu {len(digits)}")

            return digits

        except Exception as e:
            last_error = e
            wait = min(60, 2 ** attempt)
            print(f"\n⚠️ Erreur start={start:,}, tentative {attempt}/{MAX_RETRIES}: {e}")
            print(f"   Pause {wait}s...")
            time.sleep(wait)

    raise RuntimeError(f"Échec définitif start={start:,}") from last_error


def read_done() -> int:
    if STATE_FILE.exists():
        txt = STATE_FILE.read_text(encoding="utf-8").strip()
        if txt:
            return int(txt)

    if OUT_FILE.exists():
        return OUT_FILE.stat().st_size

    return 0


def write_done(done: int):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(str(done), encoding="utf-8")


def main():
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    done = read_done()

    print("🌊 Téléchargement bloc externe π")
    print("=" * 70)
    print(f"Sortie       : {OUT_FILE}")
    print(f"Départ API   : {API_START_FIRST_EXTERNAL_DECIMAL:,}")
    print(f"Objectif     : {TOTAL_DIGITS:,} décimales")
    print(f"Requête      : {REQUEST_SIZE} chiffres/appel")
    print(f"Reprise      : {done:,} chiffres déjà écrits")
    print("=" * 70)

    if done > TOTAL_DIGITS:
        raise ValueError("Le fichier est plus grand que l'objectif.")

    if done == TOTAL_DIGITS:
        print("✅ Bloc déjà complet.")
        return

    t0 = time.time()

    with open(OUT_FILE, "ab") as f:
        while done < TOTAL_DIGITS:
            n = min(REQUEST_SIZE, TOTAL_DIGITS - done)
            api_start = API_START_FIRST_EXTERNAL_DECIMAL + done

            digits = fetch_digits(api_start, n)

            f.write(digits.encode("ascii"))
            f.flush()

            done += n
            write_done(done)

            elapsed = time.time() - t0
            speed = done / elapsed if elapsed > 0 else 0
            remain = (TOTAL_DIGITS - done) / speed if speed > 0 else 0

            print(
                f"\r📥 {done:,}/{TOTAL_DIGITS:,} "
                f"({done / TOTAL_DIGITS * 100:6.2f}%) | "
                f"vitesse {speed:,.0f} chiffres/s | "
                f"reste {remain/60:.1f} min",
                end="",
                flush=True,
            )

            time.sleep(SLEEP)

    print("\n✅ Téléchargement terminé.")
    print(f"Fichier : {OUT_FILE}")
    print(f"Taille  : {OUT_FILE.stat().st_size:,} octets")


if __name__ == "__main__":
    main()