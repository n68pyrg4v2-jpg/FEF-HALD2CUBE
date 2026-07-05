from PIL import Image
import numpy as np


def write_image(image, filename):
    """
    Save a float32 RGB image to PNG.
    """

    image = np.clip(image, 0.0, 1.0)

    image = (image * 255.0).round().astype(np.uint8)

    Image.fromarray(image, mode="RGB").save(filename)

    print(f"Saved: {filename}")