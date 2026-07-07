from pathlib import Path

from src.core.image_reader import read_image
from src.core.hald_info import get_hald_info
from src.core.hald_decoder import (
    flatten_hald,
    reconstruct_cube,
)

from src.core.cube_writer import write_cube
from src.core.lut_resizer import resize_lut


# ============================================================
# Project Paths
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

INPUT_FILE = PROJECT_ROOT / "input" / "HALD_64.png"

OUTPUT_DIR = PROJECT_ROOT / "output"


# ============================================================
# Read HALD Image
# ============================================================

image = read_image(INPUT_FILE)

level, lut_size = get_hald_info(image)

pixels = flatten_hald(image)

cube = reconstruct_cube(
    pixels,
    lut_size
)


# ============================================================
# Resize Tests
# ============================================================

sizes = [
    17,
    33,
    65,
]

print()
print("=" * 60)
print("FEF LUT Resizer Test")
print("=" * 60)

print(f"Input LUT : {lut_size}³")
print()

for size in sizes:

    print(f"Generating {size}³ LUT...")

    resized_cube = resize_lut(
        cube,
        size
    )

    output_file = OUTPUT_DIR / f"Identity{size}.cube"

    write_cube(
        resized_cube,
        output_file,
        f"Identity{size}"
    )

    print(f"✓ Saved : {output_file.name}")
    print()

print("=" * 60)
print("Resize Tests Completed Successfully")
print("=" * 60)