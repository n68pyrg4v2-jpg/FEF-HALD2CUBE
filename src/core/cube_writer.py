from pathlib import Path
import numpy as np


def write_cube(cube, filename, title="FEF HALD2CUBE"):
    """
    Write a 3D LUT Cube.

    Parameters
    ----------
    cube : numpy.ndarray
        Shape:
            (LUT_SIZE, LUT_SIZE, LUT_SIZE, 3)

    filename : str
        Output .cube filename

    title : str
        LUT title written into the cube file.
    """

    cube = np.asarray(cube)

    # -----------------------------
    # Validate cube
    # -----------------------------

    if cube.ndim != 4:
        raise ValueError(
            "Cube must have 4 dimensions "
            "(size, size, size, 3)"
        )

    if cube.shape[3] != 3:
        raise ValueError(
            "Last dimension must contain RGB values."
        )

    lut_size = cube.shape[0]

    if (
        cube.shape[1] != lut_size
        or cube.shape[2] != lut_size
    ):
        raise ValueError(
            "Cube dimensions are not equal."
        )

    out = Path(filename)

    with open(out, "w") as f:

        # -----------------------------
        # Header
        # -----------------------------

        f.write(f'TITLE "{title}"\n')
        f.write("DOMAIN_MIN 0.0 0.0 0.0\n")
        f.write("DOMAIN_MAX 1.0 1.0 1.0\n")
        f.write(f"LUT_3D_SIZE {lut_size}\n\n")

        # -----------------------------
        # LUT Values
        # -----------------------------

        for b in range(lut_size):
            for g in range(lut_size):
                for r in range(lut_size):

                    rgb = cube[b, g, r]

                    f.write(
                        f"{rgb[0]:.10f} "
                        f"{rgb[1]:.10f} "
                        f"{rgb[2]:.10f}\n"
                    )

    print(f"Saved Cube : {out}")