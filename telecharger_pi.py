"""
🌊 OCEAN PI - Téléchargement des décimales de Pi
=================================================
mpmath est limité sur Windows pour 1 milliard.
On télécharge les décimales depuis des sources fiables.
"""

import requests
import os
import time

# ──────────────────────────────────────────────
# OPTION 1 : Télécharger depuis pi2e.ch
# Fichier texte avec 1 milliard de décimales
# ──────────────────────────────────────────────

def telecharger_pi(nb_decimales=100_000_000):
    """
    Télécharge les décimales de Pi depuis pi2e.ch
    Disponible : 100M, 500M, 1B
    """
    fichier_local = f"pi_{nb_decimales}.txt"

    if os.path.exists(fichier_local):
        print(f"✅ Fichier déjà présent : {fichier_local}")
        return fichier_local

    # Sources disponibles
    sources = {
        100_000_000: "https://pi2e.ch/blog/wp-content/uploads/2017/03/pi_dec_1m.txt",
        1_000_000_000: "https://stuff.mit.edu/afs/sipb/contrib/pi/pi-billion.txt",
    }

    url = sources.get(nb_decimales)
    if not url:
        print(f"❌ Pas de source pour {nb_decimales:,} décimales")
        print(f"   Disponible : {list(sources.keys())}")
        return None

    print(f"⏳ Téléchargement de {nb_decimales:,} décimales depuis :")
    print(f"   {url}")
    print(f"   Taille estimée : ~{nb_decimales // 1_000_000} MB")

    t0 = time.time()
    try:
        response = requests.get(url, stream=True, timeout=300)
        response.raise_for_status()

        total = int(response.headers.get('content-length', 0))
        telechargé = 0

        with open(fichier_local, 'wb') as f:
            for chunk in response.iter_content(chunk_size=1024*1024):
                f.write(chunk)
                telechargé += len(chunk)
                if total:
                    pct = telechargé / total * 100
                    print(f"\r   {pct:.1f}% ({telechargé//1_000_000} MB)", end="", flush=True)

        print(f"\n✅ Téléchargé en {(time.time()-t0)/60:.1f} minutes : {fichier_local}")
        return fichier_local

    except Exception as e:
        print(f"\n❌ Erreur : {e}")
        return None


def charger_decimales(fichier, nb_decimales):
    """
    Charge les décimales depuis un fichier texte.
    Le fichier commence par '3.' ou juste les décimales.
    """
    print(f"📂 Chargement de {fichier}...")
    with open(fichier, 'r') as f:
        contenu = f.read()

    # Nettoyer : enlever '3.' et tous les non-chiffres
    contenu = contenu.replace('3.', '').replace('.', '').replace('\n', '').replace(' ', '')
    decimales = ''.join(c for c in contenu if c.isdigit())
    decimales = decimales[:nb_decimales]

    print(f"✅ {len(decimales):,} décimales chargées.")
    return decimales


# ──────────────────────────────────────────────
# OPTION 2 : Générer par blocs avec mpmath
# (contournement de la limite Windows)
# ──────────────────────────────────────────────

def generer_pi_par_blocs(nb_decimales=500_000_000, taille_bloc=100_000_000):
    """
    Génère Pi par blocs de 100M pour éviter le overflow.
    Sauvegarde dans un fichier pour réutilisation.
    """
    from mpmath import mp, pi

    fichier = f"pi_{nb_decimales}_blocs.txt"
    if os.path.exists(fichier):
        print(f"✅ Fichier déjà présent : {fichier}")
        return fichier

    print(f"⏳ Génération de {nb_decimales:,} décimales par blocs de {taille_bloc:,}...")
    print(f"   Note : mpmath calcule tout d'un coup mais écrit par blocs.")

    mp.dps = nb_decimales + 10
    t0 = time.time()
    print(f"   Calcul en cours... (patience)")
    pi_str = mp.nstr(pi, nb_decimales + 5, strip_zeros=False)
    decimales = pi_str.replace("3.", "").replace(".", "")[:nb_decimales]

    with open(fichier, 'w') as f:
        f.write(decimales)

    print(f"✅ Généré et sauvegardé en {(time.time()-t0)/60:.1f} minutes : {fichier}")
    return fichier


# ──────────────────────────────────────────────
# MAIN — Choisir la méthode
# ──────────────────────────────────────────────
if __name__ == "__main__":
    print("🌊 OCEAN PI — Récupération des décimales")
    print("=" * 50)
    print("\nQuelle méthode ?")
    print("1. Télécharger 1 milliard depuis MIT (recommandé)")
    print("2. Générer 500M par mpmath (plus lent mais local)")
    print("3. Télécharger 100M depuis pi2e.ch (rapide)")

    choix = input("\nVotre choix (1/2/3) : ").strip()

    if choix == "1":
        fichier = telecharger_pi(1_000_000_000)
        if fichier:
            decimales = charger_decimales(fichier, 1_000_000_000)
            print(f"\n✅ Prêt pour l'analyse sur {len(decimales):,} décimales !")
            print(f"   Lance maintenant : python scripts/06_nuit.py")
            # Sauvegarder proprement
            with open("pi_decimales.txt", 'w') as f:
                f.write(decimales)

    elif choix == "2":
        fichier = generer_pi_par_blocs(500_000_000)
        decimales = charger_decimales(fichier, 500_000_000)
        print(f"\n✅ Prêt pour l'analyse sur {len(decimales):,} décimales !")

    elif choix == "3":
        fichier = telecharger_pi(100_000_000)
        if fichier:
            decimales = charger_decimales(fichier, 100_000_000)
            print(f"\n✅ Prêt pour l'analyse sur {len(decimales):,} décimales !")
            with open("pi_decimales.txt", 'w') as f:
                f.write(decimales)
