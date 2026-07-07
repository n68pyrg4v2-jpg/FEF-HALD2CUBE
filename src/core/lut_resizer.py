import numpy as np


def sample_trilinear(cube, x, y, z):
    """
    Sample a 3D LUT using trilinear interpolation.

    Parameters
    ----------
    cube : ndarray
        Shape (N, N, N, 3)

    x, y, z : float
        Floating-point coordinates inside the LUT.

    Returns
    -------
    ndarray
        RGB value (3,)
    """

    size = cube.shape[0]

    # ---------------------------------------------------------
    # Clamp coordinates
    # ---------------------------------------------------------

    x = np.clip(x, 0.0, size - 1)
    y = np.clip(y, 0.0, size - 1)
    z = np.clip(z, 0.0, size - 1)

    # ---------------------------------------------------------
    # Integer coordinates
    # ---------------------------------------------------------

    x0 = int(np.floor(x))
    y0 = int(np.floor(y))
    z0 = int(np.floor(z))

    x1 = min(x0 + 1, size - 1)
    y1 = min(y0 + 1, size - 1)
    z1 = min(z0 + 1, size - 1)

    # ---------------------------------------------------------
    # Fractional distances
    # ---------------------------------------------------------

    dx = x - x0
    dy = y - y0
    dz = z - z0

    # ---------------------------------------------------------
    # Eight surrounding cube vertices
    # ---------------------------------------------------------

    c000 = cube[x0, y0, z0]
    c100 = cube[x1, y0, z0]
    c010 = cube[x0, y1, z0]
    c110 = cube[x1, y1, z0]

    c001 = cube[x0, y0, z1]
    c101 = cube[x1, y0, z1]
    c011 = cube[x0, y1, z1]
    c111 = cube[x1, y1, z1]

    # ---------------------------------------------------------
    # Interpolate along X
    # ---------------------------------------------------------

    c00 = c000 * (1.0 - dx) + c100 * dx
    c10 = c010 * (1.0 - dx) + c110 * dx
    c01 = c001 * (1.0 - dx) + c101 * dx
    c11 = c011 * (1.0 - dx) + c111 * dx

    # ---------------------------------------------------------
    # Interpolate along Y
    # ---------------------------------------------------------

    c0 = c00 * (1.0 - dy) + c10 * dy
    c1 = c01 * (1.0 - dy) + c11 * dy

    # ---------------------------------------------------------
    # Interpolate along Z
    # ---------------------------------------------------------

    c = c0 * (1.0 - dz) + c1 * dz

    return c


def resize_lut(cube, output_size):
    """
    Resize a LUT using trilinear interpolation.

    Parameters
    ----------
    cube : ndarray
        Shape (N, N, N, 3)

    output_size : int
        Desired output LUT size.

    Returns
    -------
    ndarray
        Resized LUT.
    """

    # ---------------------------------------------------------
    # Validate output size
    # ---------------------------------------------------------

    if not isinstance(output_size, int):
        raise TypeError(
            "Output LUT size must be an integer."
        )

    if output_size < 2:
        raise ValueError(
            "Output LUT size must be at least 2."
        )

    # ---------------------------------------------------------
    # Validate cube
    # ---------------------------------------------------------

    if cube.ndim != 4:
        raise ValueError(
            "Cube must have shape (N, N, N, 3)."
        )

    if cube.shape[-1] != 3:
        raise ValueError(
            "Cube must contain RGB values."
        )

    if (
        cube.shape[0] != cube.shape[1]
        or cube.shape[0] != cube.shape[2]
    ):
        raise ValueError(
            "Cube must be cubic."
        )

    # ---------------------------------------------------------
    # Resize
    # ---------------------------------------------------------

    input_size = cube.shape[0]

    output_cube = np.zeros(
        (output_size, output_size, output_size, 3),
        dtype=np.float64
    )

    scale = (input_size - 1) / (output_size - 1)

    for r in range(output_size):

        x = r * scale

        for g in range(output_size):

            y = g * scale

            for b in range(output_size):

                z = b * scale

                output_cube[r, g, b] = sample_trilinear(
                    cube,
                    x,
                    y,
                    z
                )

    return output_cube