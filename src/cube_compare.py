import numpy as np


def compare_cubes(cube1, cube2):
    """
    Compare two LUT cubes.

    Parameters
    ----------
    cube1 : numpy.ndarray
    cube2 : numpy.ndarray
    """

    if cube1.shape != cube2.shape:
        raise ValueError("Cube sizes do not match.")

    diff = np.abs(cube1 - cube2)

    max_error = diff.max()
    mean_error = diff.mean()

    print("=" * 50)
    print("Cube Comparison")
    print("=" * 50)

    print(f"Maximum Error : {max_error:.15f}")
    print(f"Mean Error    : {mean_error:.15f}")

    count = np.count_nonzero(diff)

    print(f"Different Values : {count}")

    if count == 0:
        print("\nIDENTICAL")
        return

    first = np.argwhere(diff > 0)[0]

    print("\nFirst Difference")
    print("------------------------------")
    print(f"Index : {tuple(first)}")

    print(f"Cube 1 : {cube1[tuple(first)]}")
    print(f"Cube 2 : {cube2[tuple(first)]}")

    last = np.argwhere(diff > 0)[-1]

    print("\nLast Difference")
    print("------------------------------")
    print(f"Index : {tuple(last)}")

    print(f"Cube 1 : {cube1[tuple(last)]}")
    print(f"Cube 2 : {cube2[tuple(last)]}")

    print("\nComparison Complete")