from pathlib import Path
import numpy as np


def write_cube(cube: np.ndarray,
               filename: str,
               order: str = "RGB"):
    """
    Write a .cube LUT with any RGB traversal order.

    Supported:
        RGB
        RBG
        GRB
        GBR
        BRG
        BGR
    """

    size = cube.shape[0]

    axis = {
        "R": 0,
        "G": 1,
        "B": 2
    }

    out = Path(filename)
    out.parent.mkdir(parents=True, exist_ok=True)

    with open(out, "w") as f:

        f.write(f'TITLE "{order}"\n')
        f.write(f"LUT_3D_SIZE {size}\n\n")

        loops = [
            range(size),
            range(size),
            range(size)
        ]

        for a in loops[0]:
            for b in loops[1]:
                for c in loops[2]:

                    coords = {
                        order[0]: a,
                        order[1]: b,
                        order[2]: c
                    }

                    r = coords["R"]
                    g = coords["G"]
                    b_ = coords["B"]

                    colour = cube[r, g, b_]

                    f.write(
                        f"{colour[0]:.10f} "
                        f"{colour[1]:.10f} "
                        f"{colour[2]:.10f}\n"
                    )

    print(f"Saved Cube : {out}")