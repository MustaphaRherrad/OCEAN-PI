#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
pi_ulam_pairs_odds.py

Version "π-Ulam chromatique" par paires FIXES (non glissantes).

Principe :
- On lit les chiffres de π dans un fichier texte.
- On les découpe en paires fixes : 14, 15, 92, 65, 35, ...
- Chaque paire correspond à une case de la spirale carrée horaire.
- On ne colorie que les paires impaires (< 100), c.-à-d. 01, 03, 05, ..., 99.
- Les paires paires restent sur le fond.

Remarque importante :
- Mathématiquement, il y a 50 nombres impairs entre 0 et 99 inclus
  si l'on accepte 01, 03, ..., 99.
- Si tu veux vraiment n'en garder que 49, il faut exclure explicitement une valeur
  (par exemple 01). Une option est prévue pour cela.

Exemples :
    python pi_ulam_pairs_odds.py --input pi_decimales.txt --pairs 500000 --output pi_pairs_odds.png
    python pi_ulam_pairs_odds.py --input pi_decimales.txt --pairs 1000000 --exclude 1 --output pi_pairs_49_odds.png
    python pi_ulam_pairs_odds.py --input pi_decimales.txt --pairs 300000 --palette cyclic --cell-size 2 --glow

Dépendance :
    pip install pillow
"""

from __future__ import annotations

import argparse
import colorsys
import math
from pathlib import Path
from typing import Generator, Optional, Tuple

from PIL import Image, ImageFilter


def iter_numeric_chars(path: Path, chunk_size: int = 1024 * 1024) -> Generator[int, None, None]:
    with path.open("r", encoding="utf-8", errors="ignore") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            for ch in chunk:
                if ch.isdigit():
                    yield ord(ch) - 48


def iter_fixed_pairs(
    path: Path,
    max_pairs: Optional[int] = None,
    skip_digits: int = 0,
    prepend3: bool = False,
) -> Generator[int, None, None]:
    def all_digits() -> Generator[int, None, None]:
        if prepend3:
            yield 3
        yield from iter_numeric_chars(path)

    it = all_digits()

    for _ in range(skip_digits):
        try:
            next(it)
        except StopIteration:
            return

    produced = 0
    while True:
        try:
            a = next(it)
            b = next(it)
        except StopIteration:
            return

        yield 10 * a + b
        produced += 1
        if max_pairs is not None and produced >= max_pairs:
            return


def square_spiral_positions() -> Generator[Tuple[int, int], None, None]:
    x, y = 0, 0
    yield x, y

    directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
    step_len = 1
    d = 0

    while True:
        for _ in range(2):
            dx, dy = directions[d % 4]
            for _ in range(step_len):
                x += dx
                y += dy
                yield x, y
            d += 1
        step_len += 1


def safe_canvas_side(n_points: int, margin: int = 3) -> int:
    if n_points <= 1:
        return 1 + 2 * margin
    side = math.ceil(math.sqrt(n_points)) + 2 * margin + 4
    if side % 2 == 0:
        side += 1
    return side


def make_cyclic_odd_palette() -> dict[int, Tuple[int, int, int]]:
    odds = list(range(1, 100, 2))
    palette = {}
    n = len(odds)
    for i, value in enumerate(odds):
        h = i / n
        s = 0.85
        v = 1.0
        r, g, b = colorsys.hsv_to_rgb(h, s, v)
        palette[value] = (int(255 * r), int(255 * g), int(255 * b))
    return palette


def make_decade_odd_palette() -> dict[int, Tuple[int, int, int]]:
    decade_colors = {
        0: (255, 80, 80),
        1: (255, 145, 60),
        2: (255, 210, 50),
        3: (180, 220, 60),
        4: (70, 190, 90),
        5: (40, 190, 180),
        6: (60, 150, 255),
        7: (90, 90, 220),
        8: (160, 80, 220),
        9: (230, 70, 170),
    }
    palette = {}
    for n in range(1, 100, 2):
        palette[n] = decade_colors[n // 10]
    return palette


def make_binary_odd_palette() -> dict[int, Tuple[int, int, int]]:
    return {n: (255, 220, 0) for n in range(1, 100, 2)}


PALETTES = {
    "cyclic": make_cyclic_odd_palette,
    "decade": make_decade_odd_palette,
    "binary": make_binary_odd_palette,
}


def parse_rgb(value: str) -> Tuple[int, int, int]:
    value = value.strip()
    if value.startswith("#"):
        value = value[1:]
        if len(value) != 6:
            raise argparse.ArgumentTypeError("Couleur hex invalide. Exemple : #000000")
        return tuple(int(value[i:i+2], 16) for i in (0, 2, 4))
    parts = value.split(",")
    if len(parts) != 3:
        raise argparse.ArgumentTypeError("Format RGB invalide. Exemple : 0,0,0")
    rgb = tuple(int(p) for p in parts)
    if any(c < 0 or c > 255 for c in rgb):
        raise argparse.ArgumentTypeError("Chaque composante RGB doit être entre 0 et 255.")
    return rgb


def render_pairs_odd_spiral(
    input_path: Path,
    output_path: Path,
    n_pairs: int,
    skip_digits: int = 0,
    prepend3: bool = False,
    palette_name: str = "cyclic",
    background: Tuple[int, int, int] = (0, 0, 0),
    cell_size: int = 1,
    glow: bool = False,
    glow_radius: float = 1.2,
    axes: bool = False,
    exclude_value: Optional[int] = None,
    even_gray: bool = False,
) -> None:
    if palette_name not in PALETTES:
        raise ValueError(f"Palette inconnue : {palette_name}. Choix : {', '.join(PALETTES)}")

    if exclude_value is not None and (exclude_value < 0 or exclude_value >= 100 or exclude_value % 2 == 0):
        raise ValueError("--exclude doit être un impair entre 1 et 99.")

    palette = PALETTES[palette_name]()
    side = safe_canvas_side(n_pairs)
    origin = side // 2

    img = Image.new("RGB", (side, side), background)
    pix = img.load()

    pair_stream = iter_fixed_pairs(
        input_path,
        max_pairs=n_pairs,
        skip_digits=skip_digits,
        prepend3=prepend3,
    )
    pos_stream = square_spiral_positions()

    total_pairs = 0
    colored_pairs = 0

    for pair_value, (x, y) in zip(pair_stream, pos_stream):
        px = origin + x
        py = origin - y

        if not (0 <= px < side and 0 <= py < side):
            continue

        total_pairs += 1

        if pair_value % 2 == 1 and pair_value != exclude_value:
            pix[px, py] = palette[pair_value]
            colored_pairs += 1
        elif even_gray:
            pix[px, py] = (35, 35, 35)

    if total_pairs == 0:
        raise RuntimeError("Aucune paire n'a été produite. Vérifie le fichier d'entrée.")

    if axes:
        axis_color = (70, 70, 70) if sum(background) < 60 else (40, 40, 40)
        for i in range(side):
            pix[origin, i] = axis_color
            pix[i, origin] = axis_color

    if cell_size > 1:
        img = img.resize((side * cell_size, side * cell_size), Image.Resampling.NEAREST)

    if glow:
        glow_img = img.filter(ImageFilter.GaussianBlur(radius=glow_radius * max(1, cell_size)))
        img = Image.blend(glow_img, img, alpha=0.72)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(output_path)

    ratio = colored_pairs / total_pairs if total_pairs else 0.0

    print("Image générée :", output_path)
    print("Nombre de paires traitées :", total_pairs)
    print("Nombre de paires impaires colorées :", colored_pairs)
    print("Proportion colorée :", f"{ratio:.4%}")
    print("Taille image :", img.size[0], "x", img.size[1])
    print("Palette :", palette_name)
    if exclude_value is not None:
        print("Valeur impaire exclue :", exclude_value)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="π-Ulam chromatique avec paires fixes et coloration des seules paires impaires."
    )
    parser.add_argument("--input", "-i", required=True, type=Path, help="Fichier contenant les chiffres de π.")
    parser.add_argument("--output", "-o", type=Path, default=Path("pi_pairs_odds.png"), help="Image PNG de sortie.")
    parser.add_argument("--pairs", "-p", type=int, default=500_000, help="Nombre de paires fixes à traiter.")
    parser.add_argument("--skip-digits", type=int, default=0, help="Nombre de chiffres à sauter avant la première paire.")
    parser.add_argument("--prepend3", action="store_true", help="Ajoute le 3 avant le contenu du fichier.")
    parser.add_argument("--palette", choices=sorted(PALETTES.keys()), default="cyclic", help="Palette des impairs.")
    parser.add_argument("--background", type=parse_rgb, default=(0, 0, 0), help="Fond : '#000000' ou '0,0,0'.")
    parser.add_argument("--cell-size", type=int, default=1, help="Agrandissement des cellules.")
    parser.add_argument("--glow", action="store_true", help="Ajoute un effet lumineux.")
    parser.add_argument("--glow-radius", type=float, default=1.2, help="Rayon de flou pour le glow.")
    parser.add_argument("--axes", action="store_true", help="Dessine les axes.")
    parser.add_argument("--exclude", type=int, default=None, help="Exclut un impair précis (ex: 1) pour passer de 50 à 49 valeurs.")
    parser.add_argument("--even-gray", action="store_true", help="Marque faiblement les paires paires en gris au lieu de les laisser sur le fond.")

    args = parser.parse_args()

    if args.pairs <= 0:
        raise ValueError("--pairs doit être > 0")
    if args.cell_size <= 0:
        raise ValueError("--cell-size doit être > 0")

    render_pairs_odd_spiral(
        input_path=args.input,
        output_path=args.output,
        n_pairs=args.pairs,
        skip_digits=args.skip_digits,
        prepend3=args.prepend3,
        palette_name=args.palette,
        background=args.background,
        cell_size=args.cell_size,
        glow=args.glow,
        glow_radius=args.glow_radius,
        axes=args.axes,
        exclude_value=args.exclude,
        even_gray=args.even_gray,
    )


if __name__ == "__main__":
    main()
