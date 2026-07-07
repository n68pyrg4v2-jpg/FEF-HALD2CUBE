import re
import numpy as np


def read_cube(path):
    """
    Read a .cube file.

    Parameters
    ----------
    path : str
        Path to the .cube file.

    Returns
    -------
    numpy.ndarray
        Cube with shape:
            (LUT_SIZE, LUT_SIZE, LUT_SIZE, 3)
    """

    title = "Untitled"
    lut_size = None
    values = []

    with open(path, "r") as f:

        for line in f:

            line = line.strip()

            # Ignore empty lines
            if not line:
                continue

            # Ignore comments
            if line.startswith("#"):
                continue

            # TITLE
            if line.startswith("TITLE"):
                match = re.search(r'"(.*)"', line)
                if match:
                    title = match.group(1)
                continue

            # LUT Size
            if line.startswith("LUT_3D_SIZE"):
                lut_size = int(line.split()[1])
                continue

            # Ignore DOMAIN lines
            if (
                line.startswith("DOMAIN_MIN")
                or line.startswith("DOMAIN_MAX")
            ):
                continue

            # RGB values
            parts = line.split()

            if len(parts) == 3:

                values.append([
                    float(parts[0]),
                    float(parts[1]),
                    float(parts[2])
                ])

    if lut_size is None:
        raise ValueError("LUT_3D_SIZE not found in cube.")

    values = np.array(values, dtype=np.float64)

    expected = lut_size ** 3

    if len(values) != expected:
        raise ValueError(
            f"Expected {expected} entries, found {len(values)}."
        )

    cube = values.reshape(
        lut_size,
        lut_size,
        lut_size,
        3
    )

    print("=" * 50)
    print("Cube Reader")
    print("=" * 50)
    print(f"Title   : {title}")
    print(f"Size    : {lut_size}")
    print(f"Entries : {expected}")
    print("=" * 50)

    return cube