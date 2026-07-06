from pathlib import Path
import numpy as np


def write_cube_linear(pixels, filename, title="FEF Linear Writer"):
    """
    Write a .cube file directly from a flattened pixel array.

    pixels shape must be:
        (262144, 3)
    """

    pixels = np.asarray(pixels)

    if pixels.shape != (64 * 64 * 64, 3):
        raise ValueError("Expected pixel array of shape (262144,3)")

    out = Path(filename)

    with open(out, "w") as f:

        f.write(f'TITLE "{title}"\n')
        f.write("DOMAIN_MIN 0 0 0\n")
        f.write("DOMAIN_MAX 1 1 1\n")
        f.write("LUT_3D_SIZE 64\n\n")

        for rgb in pixels:

            f.write(
                f"{rgb[0]:.10f} "
                f"{rgb[1]:.10f} "
                f"{rgb[2]:.10f}\n"
            )

    print(f"Saved Linear Cube : {out}")