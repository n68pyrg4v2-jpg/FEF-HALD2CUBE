from image_reader import read_image
from hald_decoder import flatten_hald, reconstruct_cube, cube_to_hald
from image_writer import write_image
from validator import compare_images
from cube_writer import write_cube


# Read the identity HALD
image = read_image("../input/HALD_64.png")

# Decode
pixels = flatten_hald(image)

# Reconstruct the cube
cube = reconstruct_cube(pixels)

# Encode back to HALD
hald = cube_to_hald(cube)

# Save rebuilt HALD
write_image(hald, "../output/HALD_REBUILT.png")

# Validate
compare_images(image, hald)

#cube writer
write_cube(
    cube,
    "../output/Identity64.cube"
)