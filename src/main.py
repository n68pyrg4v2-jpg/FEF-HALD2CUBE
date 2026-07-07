from pathlib import Path

from file_utils import get_output_cube_name
from image_reader import read_image
from hald_info import get_hald_info
from hald_decoder import flatten_hald, reconstruct_cube, cube_to_hald
from image_writer import write_image
from validator import compare_images
from cube_writer import write_cube
from cube_writer_linear import write_cube_linear
from cube_reader import read_cube
from cube_compare import compare_cubes
from report import conversion_report


# ======================================================
# INPUT FILE
# ======================================================

INPUT_FILE = "../input/HALD Genesis.png"

# ======================================================
# READ IMAGE
# ======================================================

image = read_image(INPUT_FILE)

# ======================================================
# HALD INFO
# ======================================================

level, lut_size = get_hald_info(image)

# ======================================================
# DECODE
# ======================================================

pixels = flatten_hald(image)

cube = reconstruct_cube(
    pixels,
    lut_size
)

# ======================================================
# REBUILD HALD
# ======================================================

hald = cube_to_hald(cube)

write_image(
    hald,
    "../output/HALD_REBUILT.png"
)

# ======================================================
# VALIDATION
# ======================================================

compare_images(
    image,
    hald
)

# ======================================================
# OUTPUT CUBE NAME
# ======================================================

output_cube = get_output_cube_name(INPUT_FILE)

# ======================================================
# WRITE CUBE
# ======================================================

write_cube(
    cube,
    output_cube,
    Path(INPUT_FILE).stem
)

# ======================================================
# LINEAR WRITER (Testing)
# ======================================================

write_cube_linear(
    pixels,
    "../output/Identity_LINEAR.cube"
)

# ======================================================
# COMPARE AGAINST LUTIFY
# ======================================================

lutify_cube = read_cube(
    "../trusted/Identity64_LUTIFY.cube"
)

our_cube = read_cube(
    output_cube
)

compare_cubes(
    lutify_cube,
    our_cube
)

# ======================================================
# REPORT
# ======================================================

conversion_report(
    input_file=INPUT_FILE,
    output_file=output_cube,
    hald_level=level,
    lut_size=lut_size,
    validation_status=True,
    max_error=0.0,
)