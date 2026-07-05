from pathlib import Path


def write_cube(cube, filename, title="FEF HALD2CUBE"):

    if cube.shape != (64, 64, 64, 3):
        raise ValueError("Cube must have shape (64,64,64,3)")

    filename = Path(filename)

    with open(filename, "w") as f:

        f.write(f'TITLE "{title}"\n')
        f.write("\n")

        f.write("LUT_3D_SIZE 64\n")
        f.write("\n")

        for b in range(64):
            for g in range(64):
                for r in range(64):

                    red, green, blue = cube[b, g, r]

                    f.write(
                        f"{red:.10f} "
                        f"{green:.10f} "
                        f"{blue:.10f}\n"
                    )

    print(f"Saved Cube: {filename}")