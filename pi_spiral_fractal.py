#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pi_spiral_fractal.py

Dessine une "fractale" / carte spiralaire des chiffres de π.
Chaque chiffre est placé sur une spirale carrée horaire et coloré selon une palette 0..9.

Convention géométrique :
- premier point : (0, 0)
- puis montée, droite, descente, gauche, etc.
- suite des coordonnées :
  (0,0), (0,1), (1,1), (1,0), (1,-1), ...

Usage rapide :
    python pi_spiral_fractal.py --input pi_decimales.txt --digits 1000000 --output pi_1M.png

Si votre fichier contient uniquement les décimales après la virgule, et que vous voulez placer le 3 au centre :
    python pi_spiral_fractal.py --input pi_decimales.txt --digits 1000000 --prepend3 --output pi_1M_avec_3.png

Dépendances :
    pip install pillow
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path
from typing import Dict, Generator, Iterable, Tuple

from PIL import Image, ImageFilter


# ============================================================
# 1) PALETTES MODIFIABLES
# ============================================================
# Chaque entrée associe les chiffres 0..9 à une couleur RGB.
# Tu peux modifier directement ces valeurs pour comparer les rendus.
PALETTES: Dict[str, Tuple[Tuple[int, int, int], ...]] = {
    "spectrum": (
        (255,  50,  50),   # 0 rouge
        (255, 120,   0),   # 1 orange
        (255, 210,   0),   # 2 jaune
        (180, 230,  30),   # 3 jaune-vert
        ( 60, 190,  80),   # 4 vert
        (  0, 190, 190),   # 5 cyan
        ( 40, 140, 255),   # 6 bleu clair
        ( 50,  70, 210),   # 7 bleu profond
        (150,  60, 220),   # 8 violet
        (230,  40, 150),   # 9 magenta
    ),
    "fire": (
        ( 30,  10,  10),   # 0
        ( 80,  15,  10),   # 1
        (130,  30,  10),   # 2
        (180,  55,  10),   # 3
        (220,  90,  10),   # 4
        (245, 130,  20),   # 5
        (255, 170,  40),   # 6
        (255, 205,  80),   # 7
        (255, 235, 140),   # 8
        (255, 255, 210),   # 9
    ),
    "ice": (
        (  5,  10,  30),   # 0
        ( 10,  30,  70),   # 1
        ( 20,  60, 110),   # 2
        ( 25,  90, 150),   # 3
        ( 30, 120, 180),   # 4
        ( 45, 155, 205),   # 5
        ( 70, 190, 225),   # 6
        (120, 220, 240),   # 7
        (180, 245, 250),   # 8
        (235, 255, 255),   # 9
    ),
    "black_white": (
        (  0,   0,   0),
        ( 28,  28,  28),
        ( 56,  56,  56),
        ( 85,  85,  85),
        (113, 113, 113),
        (141, 141, 141),
        (170, 170, 170),
        (198, 198, 198),
        (226, 226, 226),
        (255, 255, 255),
    ),
}


# ============================================================
# 2) LECTURE DES CHIFFRES
# ============================================================
def iter_digits_from_file(
    path: Path,
    max_digits: int | None = None,
    skip_digits: int = 0,
    prepend3: bool = False,
    chunk_size: int = 1024 * 1024,
) -> Generator[int, None, None]:
    """
    Lit un fichier contenant les décimales de π.
    Le fichier peut contenir uniquement des chiffres, ou bien des points/espaces/retours ligne.
    Tout caractère non numérique est ignoré.

    skip_digits saute les premiers chiffres numériques lus dans le fichier.
    prepend3 ajoute le chiffre 3 avant les chiffres du fichier.
    """
    emitted = 0
    skipped = 0

    if prepend3:
        if skip_digits <= 0:
            yield 3
            emitted += 1
        else:
            skipped += 1

    with path.open("r", encoding="utf-8", errors="ignore") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break

            for ch in chunk:
                if not ch.isdigit():
                    continue

                if skipped < skip_digits:
                    skipped += 1
                    continue

                yield ord(ch) - 48
                emitted += 1

                if max_digits is not None and emitted >= max_digits:
                    return


# ============================================================
# 3) GÉNÉRATEUR DE SPIRALE CARRÉE
# ============================================================
def square_spiral_positions() -> Generator[Tuple[int, int], None, None]:
    """
    Coordonnées de la spirale carrée horaire :
    (0,0), (0,1), (1,1), (1,0), (1,-1), ...

    Directions :
    haut, droite, bas, gauche
    avec longueurs 1,1,2,2,3,3,4,4...
    """
    x, y = 0, 0
    yield x, y

    directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
    step_len = 1
    direction_index = 0

    while True:
        for _ in range(2):  # même longueur pour deux directions successives
            dx, dy = directions[direction_index % 4]
            for _ in range(step_len):
                x += dx
                y += dy
                yield x, y
            direction_index += 1
        step_len += 1


def safe_canvas_side(n_points: int, margin: int = 3) -> int:
    """
    Calcule une taille de canevas suffisante pour contenir les n_points de la spirale.
    Pour n_points=1_000_000, on obtient environ 1006 px avant agrandissement.
    """
    if n_points <= 1:
        return 1 + 2 * margin
    side = math.ceil(math.sqrt(n_points)) + 2 * margin + 4
    # On force une dimension impaire pour avoir un centre propre.
    if side % 2 == 0:
        side += 1
    return side


# ============================================================
# 4) RENDU
# ============================================================
def render_pi_spiral(
    input_path: Path,
    output_path: Path,
    n_digits: int,
    skip_digits: int = 0,
    prepend3: bool = False,
    palette_name: str = "spectrum",
    background: Tuple[int, int, int] = (0, 0, 0),
    cell_size: int = 1,
    glow: bool = False,
    glow_radius: float = 1.2,
    draw_axes: bool = False,
) -> None:
    if palette_name not in PALETTES:
        raise ValueError(f"Palette inconnue : {palette_name}. Choix possibles : {', '.join(PALETTES)}")

    palette = PALETTES[palette_name]
    side = safe_canvas_side(n_digits)
    origin = side // 2

    img = Image.new("RGB", (side, side), background)
    pix = img.load()

    digits = iter_digits_from_file(
        input_path,
        max_digits=n_digits,
        skip_digits=skip_digits,
        prepend3=prepend3,
    )
    positions = square_spiral_positions()

    count = 0
    for digit, (x, y) in zip(digits, positions):
        px = origin + x
        py = origin - y  # inversion verticale pour avoir y positif vers le haut

        if 0 <= px < side and 0 <= py < side:
            pix[px, py] = palette[digit]
            count += 1

    if count == 0:
        raise RuntimeError("Aucun chiffre n'a été lu. Vérifiez le chemin du fichier.")

    # Axes optionnels, très utiles pour les petits tests.
    if draw_axes:
        axis_color = tuple(max(70, c) for c in background)
        for i in range(side):
            pix[origin, i] = axis_color
            pix[i, origin] = axis_color

    # Agrandissement propre des cellules.
    if cell_size > 1:
        img = img.resize((side * cell_size, side * cell_size), Image.Resampling.NEAREST)

    # Effet lumineux optionnel : on floute une copie et on la superpose.
    if glow:
        glow_img = img.filter(ImageFilter.GaussianBlur(radius=glow_radius * max(1, cell_size)))
        img = Image.blend(glow_img, img, alpha=0.70)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(output_path)

    print("Image générée :", output_path)
    print("Chiffres dessinés :", count)
    print("Taille image :", img.size[0], "x", img.size[1])
    print("Palette :", palette_name)


# ============================================================
# 5) INTERFACE LIGNE DE COMMANDE
# ============================================================
def parse_rgb(value: str) -> Tuple[int, int, int]:
    """
    Convertit '0,0,0' ou '#000000' en tuple RGB.
    """
    value = value.strip()
    if value.startswith("#"):
        value = value[1:]
        if len(value) != 6:
            raise argparse.ArgumentTypeError("Couleur hexadécimale invalide. Exemple : #000000")
        return tuple(int(value[i:i+2], 16) for i in (0, 2, 4))  # type: ignore[return-value]

    parts = value.split(",")
    if len(parts) != 3:
        raise argparse.ArgumentTypeError("Format RGB invalide. Exemple : 0,0,0")
    rgb = tuple(int(p) for p in parts)
    if any(c < 0 or c > 255 for c in rgb):
        raise argparse.ArgumentTypeError("Les valeurs RGB doivent être entre 0 et 255.")
    return rgb  # type: ignore[return-value]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Génère une carte/fractale spiralaire des chiffres de π."
    )
    parser.add_argument("--input", "-i", required=True, type=Path, help="Fichier contenant les décimales de π.")
    parser.add_argument("--output", "-o", default=Path("pi_spiral.png"), type=Path, help="Image PNG de sortie.")
    parser.add_argument("--digits", "-n", type=int, default=1_000_000, help="Nombre de chiffres à dessiner.")
    parser.add_argument("--skip", type=int, default=0, help="Nombre de chiffres à sauter dans le fichier.")
    parser.add_argument("--prepend3", action="store_true", help="Ajoute le chiffre 3 au centre avant les décimales du fichier.")
    parser.add_argument("--palette", choices=sorted(PALETTES.keys()), default="spectrum", help="Palette de couleurs.")
    parser.add_argument("--background", type=parse_rgb, default=(0, 0, 0), help="Fond : '#000000' ou '0,0,0'.")
    parser.add_argument("--cell-size", type=int, default=1, help="Agrandissement des cellules. Exemple : 2, 3, 4.")
    parser.add_argument("--glow", action="store_true", help="Ajoute un effet lumineux.")
    parser.add_argument("--glow-radius", type=float, default=1.2, help="Rayon du flou lumineux.")
    parser.add_argument("--axes", action="store_true", help="Dessine les axes x/y.")

    args = parser.parse_args()

    if args.digits <= 0:
        raise ValueError("--digits doit être strictement positif.")
    if args.cell_size <= 0:
        raise ValueError("--cell-size doit être strictement positif.")

    render_pi_spiral(
        input_path=args.input,
        output_path=args.output,
        n_digits=args.digits,
        skip_digits=args.skip,
        prepend3=args.prepend3,
        palette_name=args.palette,
        background=args.background,
        cell_size=args.cell_size,
        glow=args.glow,
        glow_radius=args.glow_radius,
        draw_axes=args.axes,
    )


if __name__ == "__main__":
    main()
