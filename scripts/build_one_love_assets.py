#!/usr/bin/env python3
"""Build lightweight previews and pixel-exact inspection tiles for the One Love demo.

Run from any directory:
    python scripts/build_one_love_assets.py

Requires Pillow:
    python -m pip install Pillow

The six PNG files in imagenes/one love/originales are treated as immutable masters.
Previews are resized WebP files. Inspection tiles are lossless PNG crops from the
full-resolution masters; no resampling is applied to tile pixels.
"""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSET_DIR = ROOT / "imagenes" / "one love"
SOURCE_DIR = ASSET_DIR / "originales"
PREVIEW_DIR = ASSET_DIR / "preview"
TILES_DIR = ASSET_DIR / "tiles"

PLATES = (
    "1_base",
    "2_cian",
    "3_magenta",
    "4_amarillo",
    "5_negro",
    "6-_white",
)
PREVIEW_MAX_SIDE = 1400
TILE_SIZE = 1024


def build_preview(source: Path, destination: Path) -> tuple[int, int]:
    with Image.open(source) as original:
        image = original.convert("L")
        original_size = image.size
        scale = min(1.0, PREVIEW_MAX_SIDE / max(image.size))
        if scale < 1.0:
            size = (
                max(1, round(image.width * scale)),
                max(1, round(image.height * scale)),
            )
            image = image.resize(size, Image.Resampling.LANCZOS)
        destination.parent.mkdir(parents=True, exist_ok=True)
        image.save(
            destination,
            "WEBP",
            quality=82,
            method=6,
        )
    return original_size


def build_tiles(source: Path, plate_dir: Path) -> dict:
    with Image.open(source) as original:
        image = original.convert("L")
        width, height = image.size
        tiles_x = (width + TILE_SIZE - 1) // TILE_SIZE
        tiles_y = (height + TILE_SIZE - 1) // TILE_SIZE
        plate_dir.mkdir(parents=True, exist_ok=True)

        for tile_y in range(tiles_y):
            for tile_x in range(tiles_x):
                left = tile_x * TILE_SIZE
                top = tile_y * TILE_SIZE
                right = min(left + TILE_SIZE, width)
                bottom = min(top + TILE_SIZE, height)
                tile = image.crop((left, top, right, bottom))
                tile.save(
                    plate_dir / f"{tile_x}_{tile_y}.png",
                    "PNG",
                    optimize=True,
                )

    return {
        "width": width,
        "height": height,
        "tile_size": TILE_SIZE,
        "tiles_x": tiles_x,
        "tiles_y": tiles_y,
        "format": "png",
        "pixel_preserving": True,
    }


def main() -> None:
    PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
    TILES_DIR.mkdir(parents=True, exist_ok=True)

    manifest = {
        "version": 1,
        "tile_size": TILE_SIZE,
        "preview_max_side": PREVIEW_MAX_SIDE,
        "plates": {},
    }
    reference_size = None

    for plate in PLATES:
        source = SOURCE_DIR / f"{plate}.png"
        if not source.is_file():
            raise FileNotFoundError(f"Missing master PNG: {source}")

        preview = PREVIEW_DIR / f"{plate}.webp"
        source_size = build_preview(source, preview)
        if reference_size is None:
            reference_size = source_size
        elif source_size != reference_size:
            raise ValueError(
                f"Plate dimensions do not match: {plate} is {source_size}, "
                f"expected {reference_size}. Align the plates before building assets."
            )

        tile_info = build_tiles(source, TILES_DIR / plate)
        manifest["plates"][plate] = {
            "source": f"originales/{plate}.png",
            "preview": f"preview/{plate}.webp",
            "tiles": f"tiles/{plate}/{{x}}_{{y}}.png",
            **tile_info,
        }

        print(
            f"{plate}: {source_size[0]}x{source_size[1]} | "
            f"{preview.stat().st_size:,} bytes preview | "
            f"{tile_info['tiles_x'] * tile_info['tiles_y']} tiles"
        )

    manifest_path = TILES_DIR / "manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Manifest written: {manifest_path}")


if __name__ == "__main__":
    main()
