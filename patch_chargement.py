"""
Patch pour remplacer le calcul mpmath par lecture depuis fichier.
Colle ce bloc APRÈS les imports et AVANT l'analyse dans 06_nuit.py
"""

import os
import time

NB_DECIMALES = 1_000_000_000

# ── CHARGEMENT DEPUIS FICHIER (au lieu de mpmath) ──
FICHIER_PI = "pi_decimales.txt"

print(f"⏳ Chargement de {NB_DECIMALES:,} décimales...")
print(f"   Heure de début : {time.strftime('%H:%M:%S')}")
t0 = time.time()

if not os.path.exists(FICHIER_PI):
    print(f"❌ Fichier {FICHIER_PI} introuvable !")
    print(f"   Lance d'abord : python scripts/telecharger_pi.py")
    exit(1)

with open(FICHIER_PI, 'r') as f:
    decimales = f.read().strip()

decimales = ''.join(c for c in decimales if c.isdigit())
decimales = decimales[:NB_DECIMALES]

print(f"✅ {len(decimales):,} décimales chargées en {(time.time()-t0):.1f} sec.\n")
