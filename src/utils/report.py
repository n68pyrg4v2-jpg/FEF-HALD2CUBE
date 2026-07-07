from pathlib import Path


APP_NAME = "FEF HALD2CUBE"
VERSION = "v1.1.0-dev"


# ============================================================
# HALD → CUBE Report
# ============================================================

def conversion_report(
    input_file,
    output_file,
    hald_level,
    lut_size,
    validation_status,
    max_error,
):

    input_file = Path(input_file)
    output_file = Path(output_file)

    print()
    print("=" * 60)
    print(APP_NAME)
    print("=" * 60)

    print()
    print("INPUT")
    print("-" * 60)
    print(f"Image       : {input_file.name}")

    print()
    print("HALD")
    print("-" * 60)
    print(f"Level       : {hald_level}")
    print(f"LUT Size    : {lut_size}³")

    print()
    print("OUTPUT")
    print("-" * 60)
    print(f"Cube File   : {output_file.name}")

    print()
    print("VALIDATION")
    print("-" * 60)
    print(f"Status      : {validation_status}")
    print(f"Max Error   : {max_error:.10f}")

    print()
    print("STATUS")
    print("-" * 60)
    print("✓ HALD converted successfully.")

    print()
    print("SAVED TO")
    print("-" * 60)
    print(output_file.resolve())

    print()


# ============================================================
# LUT Resize Report
# ============================================================

def resize_report(
    input_file,
    output_file,
    input_size,
    output_size,
    interpolation="Trilinear",
):

    input_file = Path(input_file)
    output_file = Path(output_file)

    print()
    print("=" * 60)
    print("FEF LUT Resizer")
    print("=" * 60)

    print()
    print("INPUT")
    print("-" * 60)
    print(f"Cube File       : {input_file.name}")
    print(f"Input LUT Size  : {input_size}³")

    print()
    print("OUTPUT")
    print("-" * 60)
    print(f"Cube File       : {output_file.name}")
    print(f"Output LUT Size : {output_size}³")

    print()
    print("INTERPOLATION")
    print("-" * 60)
    print(f"Method          : {interpolation}")

    print()
    print("STATUS")
    print("-" * 60)
    print("✓ LUT resized successfully.")

    print()
    print("SAVED TO")
    print("-" * 60)
    print(output_file.resolve())

    print()