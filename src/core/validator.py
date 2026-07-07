import numpy as np


def compare_images(original, rebuilt):
    """
    Compare two images.
    """

    if original.shape != rebuilt.shape:
        raise ValueError("Image sizes do not match.")

    diff = np.abs(original - rebuilt)

    max_error = diff.max()
    mean_error = diff.mean()

    print()
    print("=" * 50)
    print("Validation")
    print("=" * 50)

    print(f"Maximum Error : {max_error:.10f}")
    print(f"Mean Error    : {mean_error:.10f}")

    different = np.count_nonzero(diff)

    print(f"Different Pixels : {different}")

    if different == 0:
        print("Validation Status : PASS")
        return True

    else:
        print("Validation Status : FAIL")

        first = np.argwhere(diff > 0)[0]

        print("\nFirst Difference")

        print(f"Index : {tuple(first)}")

        print(f"Original : {original[tuple(first)]}")
        print(f"Rebuilt  : {rebuilt[tuple(first)]}")

        return False