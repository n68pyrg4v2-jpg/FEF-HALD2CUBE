from image_reader import read_image
import numpy as np


img1 = read_image("../input/HALD_64.png")
img2 = read_image("../input/HALD_LUTIFY.png")

print()

print("=" * 60)
print("HALD Comparison")
print("=" * 60)

print("Image 1:", img1.shape)
print("Image 2:", img2.shape)

if img1.shape != img2.shape:
    raise ValueError("Images have different sizes.")

diff = np.abs(img1 - img2)

print()

print(f"Maximum Error : {diff.max():.10f}")
print(f"Mean Error    : {diff.mean():.10f}")

different = np.count_nonzero(diff)

print(f"Different Values : {different}")

if different == 0:
    print("\nIDENTICAL")
else:
    index = np.unravel_index(np.argmax(diff), diff.shape)

    print("\nLargest Difference")
    print(index)

    print("3D LUT Creator :", img1[index])
    print("LUTify         :", img2[index])