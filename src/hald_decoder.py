import numpy as np


def flatten_hald(image):
    """
    Convert a HALD image into a flat list of RGB values.

    Parameters
    ----------
    image : numpy.ndarray
        Shape (H, W, 3)

    Returns
    -------
    numpy.ndarray
        Shape (N, 3)
    """

    h, w, c = image.shape

    if c != 3:
        raise ValueError("Expected RGB image.")

    pixels = image.reshape(-1, 3)

    print("=" * 50)
    print("HALD Decoder")
    print(f"Height : {h}")
    print(f"Width  : {w}")
    print(f"Pixels : {len(pixels)}")
    print("=" * 50)

    return pixels

def reconstruct_cube(pixels):
    """
    Reconstruct a 64×64×64 RGB cube.
    """

    if len(pixels) != 64 * 64 * 64:
        raise ValueError("Incorrect number of pixels.")

    cube = pixels.reshape((64, 64, 64, 3))

    return cube

def cube_to_hald(cube):
    """
    Convert a 64×64×64 RGB cube back into a 512×512 HALD image.
    """

    if cube.shape != (64, 64, 64, 3):
        raise ValueError("Expected cube shape (64,64,64,3)")

    pixels = cube.reshape(512 * 512, 3)

    hald = pixels.reshape(512, 512, 3)

    return hald