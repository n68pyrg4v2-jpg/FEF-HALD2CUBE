import numpy as np


def read_cube(path):

    title = ""
    size = None
    values = []

    with open(path, "r") as f:

        for line in f:

            line = line.strip()

            if line == "":
                continue

            if line.startswith("#"):
                continue

            if line.startswith("TITLE"):

                title = line.replace("TITLE", "").strip().replace('"', "")
                continue

            if line.startswith("LUT_3D_SIZE"):

                size = int(line.split()[1])
                continue

            if line.startswith("DOMAIN_MIN"):
                continue

            if line.startswith("DOMAIN_MAX"):
                continue

            rgb = list(map(float, line.split()))

            values.append(rgb)

    if size is None:
        raise ValueError("LUT size not found.")

    values = np.array(values, dtype=np.float64)

    cube = values.reshape(size, size, size, 3)

    print("=" * 50)
    print("Cube Reader")
    print("=" * 50)

    print("Title :", title)
    print("Size  :", size)
    print("Entries :", len(values))

    return cube