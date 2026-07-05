from pathlib import Path
from PIL import Image
import numpy as np


def read_image(path: str):
    """Read an image and print basic information."""

    img = Image.open(path)

    print("=" * 50)
    print(f"File      : {Path(path).name}")
    print(f"Mode      : {img.mode}")
    print(f"Size      : {img.size}")

    arr = np.array(img)

    print(f"Shape     : {arr.shape}")
    print(f"Dtype     : {arr.dtype}")
    print(f"Min Value : {arr.min()}")
    print(f"Max Value : {arr.max()}")

    if arr.ndim == 3 and arr.shape[2] == 4:
        print("Alpha channel detected -> removing")
        arr = arr[:, :, :3]

    if arr.dtype == np.uint8:
        arr = arr.astype(np.float32) / 255.0
    elif arr.dtype == np.uint16:
        arr = arr.astype(np.float32) / 65535.0

    print()
    print("Normalized")
    print(f"Min : {arr.min():.6f}")
    print(f"Max : {arr.max():.6f}")
    print("=" * 50)

    return arr