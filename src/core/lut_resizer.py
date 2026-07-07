import numpy as np


def resize_lut(cube, output_size):
    """
    Resize a 3D LUT using Nearest Neighbour interpolation.

    Parameters
    ----------
    cube : ndarray
        Input LUT
        Shape: (N, N, N, 3)

    output_size : int
        Desired LUT size.

    Returns
    -------
    ndarray
        Resized LUT
        Shape: (output_size, output_size, output_size, 3)
    """

    input_size = cube.shape[0]

    output_cube = np.zeros(
        (output_size, output_size, output_size, 3),
        dtype=np.float64
    )

    scale = (input_size - 1) / (output_size - 1)

    for r in range(output_size):

        r_index = int(round(r * scale))

        for g in range(output_size):

            g_index = int(round(g * scale))

            for b in range(output_size):

                b_index = int(round(b * scale))

                output_cube[r, g, b] = cube[
                    r_index,
                    g_index,
                    b_index
                ]

    return output_cube