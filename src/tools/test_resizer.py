from pathlib import Path

from src.core.image_reader import read_image
from src.core.hald_info import get_hald_info
from src.core.hald_decoder import (
    flatten_hald,
    reconstruct_cube,
)

from src.core.cube_writer import write_cube
from src.core.lut_resizer import resize_lut


PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

INPUT_FILE = PROJECT_ROOT / "input" / "HALD_64.png"

OUTPUT_DIR = PROJECT_ROOT / "output"


image = read_image(INPUT_FILE)

level, lut_size = get_hald_info(image)

pixels = flatten_hald(image)

cube = reconstruct_cube(
    pixels,
    lut_size
)

cube33 = resize_lut(
    cube,
    33
)

write_cube(
    cube33,
    OUTPUT_DIR / "Identity33_Nearest.cube",
    "Identity33_Nearest"
)

print()
print("=" * 60)
print("Nearest Neighbour Resize Complete")
print("=" * 60)
print(f"Input LUT  : {lut_size}")
print("Output LUT : 33")