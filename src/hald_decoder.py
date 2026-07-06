import numpy as np


def flatten_hald(image):
    """
    Convert a HALD image into a flat pixel array.

    Input:
        image -> (H, W, 3)

    Output:
        pixels -> (N, 3)
    """

    height, width = image.shape[:2]

    print("=" * 50)
    print("HALD Decoder")
    print(f"Height : {height}")
    print(f"Width  : {width}")
    print(f"Pixels : {height * width}")
    print("=" * 50)

    pixels = image.reshape(-1, 3)

    return pixels


def reconstruct_cube(pixels, lut_size):
    """
    Convert flattened pixels into a 3D LUT cube.

    Input:
        pixels   -> (N,3)
        lut_size -> 64, 16, 256 ...

    Output:
        cube -> (lut_size, lut_size, lut_size, 3)
    """

    cube = pixels.reshape(
        lut_size,
        lut_size,
        lut_size,
        3
    )

    return cube


def cube_to_hald(cube):
    """
    Convert a 3D LUT cube back into a HALD image.

    Automatically determines the HALD level from the cube size.
    """

    lut_size = cube.shape[0]

    # Example:
    # LUT 64 -> HALD Level 8
    # LUT 16 -> HALD Level 4
    # LUT 256 -> HALD Level 16

    level = int(round(np.sqrt(lut_size)))

    if level * level != lut_size:
        raise ValueError(
            f"LUT size {lut_size} cannot be represented as a standard HALD."
        )

    resolution = level ** 3

    hald = cube.reshape(
        resolution,
        resolution,
        3
    )

    return hald