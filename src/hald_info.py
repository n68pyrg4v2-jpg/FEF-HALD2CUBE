import math


def get_hald_info(image):

    height, width = image.shape[:2]

    if width != height:
        raise ValueError("HALD image must be square.")

    level = round(width ** (1 / 3))

    if level ** 3 != width:
        raise ValueError(
            f"{width}x{height} is not a valid HALD resolution."
        )

    lut_size = level ** 2

    print("=" * 50)
    print("HALD Information")
    print("=" * 50)
    print(f"Resolution : {width} x {height}")
    print(f"HALD Level : {level}")
    print(f"LUT Size   : {lut_size}³")
    print("=" * 50)

    return level, lut_size