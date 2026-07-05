import numpy as np


def compare_images(img1, img2):

    if img1.shape != img2.shape:
        print("Different dimensions")
        return

    diff = np.abs(img1 - img2)

    print()

    print("=" * 50)

    print("Validation")

    print("=" * 50)

    print(f"Maximum Error : {diff.max():.10f}")

    print(f"Mean Error    : {diff.mean():.10f}")

    print(f"Different Pixels : {np.count_nonzero(diff)}")
    