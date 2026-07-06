# cd ~/Documents/FEF\ HALD2CUBE/src
# source ../venv/bin/activate

from image_reader import read_image
from hald_info import get_hald_info
from hald_decoder import flatten_hald, reconstruct_cube, cube_to_hald
from image_writer import write_image
from validator import compare_images
from cube_writer import write_cube
from cube_writer_linear import write_cube_linear
from cube_reader import read_cube
from cube_compare import compare_cubes


# Read the identity HALD
image = read_image("../input/HALD_64.png")

# Get HALD info
image = read_image("../input/HALD_64.png")

level, lut_size = get_hald_info(image)

# Decode
pixels = flatten_hald(image)

# Reconstruct the cube
cube = reconstruct_cube(
    pixels,
    lut_size
)

# Encode back to HALD
hald = cube_to_hald(cube)

# Save rebuilt HALD
write_image(hald, "../output/HALD_REBUILT.png")

# Validate
compare_images(image, hald)

#cube writer
write_cube(
    cube,
    "../output/Identity_RGB.cube",
    "RGB"
)


#cube writer linear
write_cube_linear(
    pixels,
    "../output/Identity_LINEAR.cube"
)

# cube reader and compare
lutify_cube = read_cube("../trusted/Identity64_LUTIFY.cube")
our_cube = read_cube("../output/Identity_RGB.cube")

compare_cubes(lutify_cube, our_cube)
