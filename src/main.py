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
from src.core.file_utils import get_output_cube_name

from src.tools.diagnostics import run_diagnostics


# ============================================================
# Project Paths
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------
# Developer Test Image
# ------------------------------------------------------------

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
# Rebuild HALD (Validation)
# ============================================================

hald = cube_to_hald(cube)

rebuild_path = OUTPUT_DIR / "HALD_REBUILT.png"

write_image(
    hald,
    rebuild_path
)


# ============================================================
# Validate Image
# ============================================================

validation = compare_images(
    image,
    hald
)


# ============================================================
# Write Cube
# ============================================================

output_cube = get_output_cube_name(INPUT_FILE)

write_cube(
    cube,
    output_cube,
    INPUT_FILE.stem
)


# ============================================================
# Developer Diagnostics
# ============================================================

run_diagnostics(
    input_file=INPUT_FILE,
    output_file=output_cube,
    hald_level=level,
    lut_size=lut_size,
    image=image,
    validation_status="PASS" if validation else "FAIL",
    max_error=0.0,
    mean_error=0.0,
)