from pathlib import Path


def conversion_report(
    input_file,
    output_file,
    hald_level,
    lut_size,
):
    """
    Print the final conversion report.
    """

    input_name = Path(input_file).name
    output_name = Path(output_file).name
    output_path = Path(output_file).resolve()

    print()
    print("=" * 60)
    print("FEF HALD2CUBE v1.0.0")
    print("=" * 60)

    print()
    print("INPUT")
    print("-" * 60)
    print(f"Image      : {input_name}")

    print()
    print("HALD")
    print("-" * 60)
    print(f"Level      : {hald_level}")
    print(f"LUT Size   : {lut_size}³")

    print()
    print("OUTPUT")
    print("-" * 60)
    print(f"Cube File  : {output_name}")

    print()
    print("STATUS")
    print("-" * 60)
    print("✓ HALD converted successfully.")

    print()
    print("SAVED TO")
    print("-" * 60)
    print(output_path)

    print()
    print("=" * 60)