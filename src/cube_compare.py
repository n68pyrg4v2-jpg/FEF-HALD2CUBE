import numpy as np


def compare_cubes(cube1, cube2):

    diff = np.abs(cube1 - cube2)

    print()
    print("=" * 50)
    print("Cube Comparison")
    print("=" * 50)

    print("Maximum Error :", diff.max())
    print("Mean Error    :", diff.mean())

    if diff.max() == 0:
        print()
        print("IDENTICAL")
    else:

        index = np.unravel_index(
            np.argmax(diff),
            diff.shape
        )

        print()
        print("Largest Difference")

        print(index)

        print("Cube1 :", cube1[index])
        print("Cube2 :", cube2[index])