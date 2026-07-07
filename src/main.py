from pathlib import Path

from src.core.image_reader import read_image
from src.core.hald_info import get_hald_info
from src.core.hald_decoder import (
    flatten_hald,
    reconstruct_cube,
    cube_to_hald,
)

from src.core.image_writer import write_image
from src.core.validator import compare_images

from src.core.cube_writer import write_cube
from src.core.lut_resizer import resize_lut

from src.tools.diagnostics import run_diagnostics


# ============================================================
# Project Paths
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "input" / "HALD_64.png"

OUTPUT_DIR = PROJECT_ROOT / "output"


# ============================================================
# Read Image
# ============================================================

image = read_image(INPUT_FILE)


# ============================================================
# HALD Information
# ============================================================

level, lut_size = get_hald_info(image)


# ============================================================
# Decode HALD
# ============================================================

pixels = flatten_hald(image)

cube = reconstruct_cube(
    pixels,
    lut_size
)


# ============================================================
# Resize LUT Tests
# ============================================================

sizes = [17, 33, 65]

for size in sizes:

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


# ============================================================
# Rebuild HALD
# ============================================================

hald = cube_to_hald(cube)

write_image(
    hald,
    OUTPUT_DIR / "HALD_REBUILT.png"
)


# ============================================================
# Validation
# ============================================================

validation = compare_images(
    image,
    hald
)


# ============================================================
# Developer Diagnostics
# ============================================================

run_diagnostics(
    input_file=INPUT_FILE,
    output_file=OUTPUT_DIR / "Identity33.cube",
    hald_level=level,
    lut_size=lut_size,
    image=image,
    validation_status="PASS" if validation else "FAIL",
    max_error=0.0,
    mean_error=0.0,
)