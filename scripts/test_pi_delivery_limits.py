# scripts/test_pi_delivery_limits.py

import requests

API_URL = "https://api.pi.delivery/v1/pi"

for n in [100, 500, 1000, 5000, 10000, 25000, 50000, 100000]:
    url = f"{API_URL}?start=1&numberOfDigits={n}"
    try:
        r = requests.get(url, timeout=60)
        print(f"n={n:>8} | status={r.status_code} | taille réponse={len(r.text):,}")

        if r.status_code == 200:
            data = r.json()
            content = data.get("content", "")
            print(f"          content digits={len(content)} | début={content[:20]}")
        else:
            print(f"          réponse={r.text[:300]}")

    except Exception as e:
        print(f"n={n:>8} | ERREUR : {e}")