import sys
from pathlib import Path

from src.core.cube_reader import read_cube
from src.core.cube_writer import write_cube
from src.core.lut_resizer import resize_lut

from src.utils.report import resize_report


APP_NAME = "FEF LUT Resizer"
VERSION = "v1.1.0-dev"


# ============================================================
# Project Paths
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

DOCUMENTS_DIR = PROJECT_ROOT.parent

OUTPUT_DIR = DOCUMENTS_DIR / "Resized LUT Outputs"


# ============================================================
# Help
# ============================================================

def print_help():

    print()
    print(f"{APP_NAME} {VERSION}")
    print()

    print("Resize a 3D LUT using Trilinear Interpolation.")
    print()

    print("Usage:")
    print("    python -m src.cli.lutresize <cube file> <output size>")
    print()

    print("Examples:")
    print('    python -m src.cli.lutresize "input/Identity64.cube" 33')
    print('    python -m src.cli.lutresize "input/Identity64.cube" 65')
    print()


# ============================================================
# Error
# ============================================================

def print_error(message):

    print()
    print("ERROR")
    print("-" * 60)
    print(message)
    print()


# ============================================================
# Main
# ============================================================

def main():

    args = sys.argv[1:]

    if not args or "--help" in args:

        print_help()
        return

    if len(args) != 2:

        print_error(
            "Usage:\n"
            "python -m src.cli.lutresize <cube file> <output size>"
        )
        return

    input_file = Path(args[0])

    if not input_file.exists():

        print_error(
            f"Input file not found:\n{input_file}"
        )
        return

    if input_file.suffix.lower() != ".cube":

        print_error(
            "Only .cube files are supported."
        )
        return

    try:

        output_size = int(args[1])

    except ValueError:

        print_error(
            "Output size must be an integer."
        )
        return

    try:

        # ----------------------------------------------------
        # Read Cube
        # ----------------------------------------------------

        cube = read_cube(input_file)

        input_size = cube.shape[0]

        # ----------------------------------------------------
        # Resize LUT
        # ----------------------------------------------------

        resized_cube = resize_lut(
            cube,
            output_size
        )

        # ----------------------------------------------------
        # Create Output Folder
        # ----------------------------------------------------

        OUTPUT_DIR.mkdir(
            exist_ok=True
        )

        # ----------------------------------------------------
        # Output File
        # ----------------------------------------------------

        output_file = (
            OUTPUT_DIR
            / f"{input_file.stem}_{output_size}.cube"
        )

        # ----------------------------------------------------
        # Write Cube
        # ----------------------------------------------------

        write_cube(
            resized_cube,
            output_file,
            input_file.stem
        )

        # ----------------------------------------------------
        # Report
        # ----------------------------------------------------

        resize_report(
            input_file=input_file,
            output_file=output_file,
            input_size=input_size,
            output_size=output_size,
            interpolation="Trilinear",
        )

    except Exception as e:

        print_error(str(e))


if __name__ == "__main__":
    main()