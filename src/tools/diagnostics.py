from pathlib import Path
import numpy as np


APP_NAME = "FEF HALD2CUBE"
VERSION = "v1.1.0-dev"


def run_diagnostics(
    input_file,
    output_file,
    hald_level,
    lut_size,
    image,
    validation_status,
    max_error,
    mean_error,
):
    """
    Developer Diagnostics Report

    Used for internal testing and validation.

    This report is NOT shown to normal users.
    """

    input_file = Path(input_file)
    output_file = Path(output_file)

    print()
    print("=" * 60)
    print(f"{APP_NAME} Developer Diagnostics")
    print("=" * 60)

    # ---------------------------------------------------------
    # IMAGE
    # ---------------------------------------------------------

    print()
    print("IMAGE")
    print("-" * 60)

    print(f"File          : {input_file.name}")
    print(f"Resolution    : {image.shape[1]} x {image.shape[0]}")
    print(f"Channels      : {image.shape[2]}")
    print(f"Data Type     : {image.dtype}")

    print(f"Minimum Value : {image.min()}")
    print(f"Maximum Value : {image.max()}")

    # ---------------------------------------------------------
    # HALD
    # ---------------------------------------------------------

    print()
    print("HALD")
    print("-" * 60)

    print(f"Level         : {hald_level}")
    print(f"LUT Size      : {lut_size}³")

    # ---------------------------------------------------------
    # VALIDATION
    # ---------------------------------------------------------

    print()
    print("VALIDATION")
    print("-" * 60)

    print(f"Status        : {validation_status}")
    print(f"Maximum Error : {max_error:.10f}")
    print(f"Mean Error    : {mean_error:.10f}")

    # ---------------------------------------------------------
    # OUTPUT
    # ---------------------------------------------------------

    print()
    print("OUTPUT")
    print("-" * 60)

    print(f"Cube File     : {output_file.name}")
    print(f"Saved To      : {output_file.resolve()}")

    # ---------------------------------------------------------
    # ENGINE
    # ---------------------------------------------------------

    print()
    print("ENGINE")
    print("-" * 60)

    print(f"Precision     : {np.float64.__name__}")
    print(f"Version       : {VERSION}")

    print()
    print("=" * 60)

if __name__ == "__main__":

    from pathlib import Path

    from src.core.image_reader import read_image
    from src.core.hald_info import get_hald_info

    PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

    INPUT_FILE = PROJECT_ROOT / "input" / "HALD Genesis.png"
    OUTPUT_FILE = PROJECT_ROOT / "output" / "HALD Genesis.cube"

    image = read_image(INPUT_FILE)

    level, lut_size = get_hald_info(image)

    run_diagnostics(
        input_file=INPUT_FILE,
        output_file=OUTPUT_FILE,
        hald_level=level,
        lut_size=lut_size,
        image=image,
        validation_status="PASS",
        max_error=0.0,
        mean_error=0.0,
    )
