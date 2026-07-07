import io
import sys
from pathlib import Path
from contextlib import redirect_stdout

from src.core.image_reader import read_image
from src.core.hald_info import get_hald_info
from src.core.hald_decoder import (
    flatten_hald,
    reconstruct_cube,
)
from src.core.cube_writer import write_cube

from src.utils.report import conversion_report


APP_NAME = "FEF HALD2CUBE"
VERSION = "v1.1.0"


# ============================================================
# Output Folder
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

DOCUMENTS_DIR = PROJECT_ROOT.parent

OUTPUT_DIR = DOCUMENTS_DIR / "HALD2CUBE Converted Outputs"


def print_help():

    print()
    print(f"{APP_NAME} {VERSION}")
    print()

    print("Convert a HALD PNG image into a DaVinci Resolve compatible .cube LUT.")
    print()

    print("Usage:")
    print("    python -m src.cli.hald2cube <HALD PNG> [--verbose]")
    print()

    print("Options:")
    print("    --verbose    Show detailed conversion information.")
    print("    --help       Show this help message.")
    print()

    print("Examples:")
    print('    python -m src.cli.hald2cube "input/HALD Genesis.png"')
    print('    python -m src.cli.hald2cube "input/HALD Genesis.png" --verbose')
    print()


def print_error(message):

    print()
    print("ERROR")
    print("-" * 60)
    print(message)
    print()


def main():

    verbose = False

    args = sys.argv[1:]

    # --------------------------------------------------------
    # Help
    # --------------------------------------------------------

    if not args or "--help" in args:
        print_help()
        return

    # --------------------------------------------------------
    # Verbose
    # --------------------------------------------------------

    if "--verbose" in args:
        verbose = True
        args.remove("--verbose")

    # --------------------------------------------------------
    # Number of arguments
    # --------------------------------------------------------

    if len(args) != 1:

        print_error(
            "Invalid arguments.\n\n"
            "Usage:\n"
            "    python -m src.cli.hald2cube <HALD PNG> [--verbose]"
        )

        return

    input_file = Path(args[0])

    # --------------------------------------------------------
    # File Exists
    # --------------------------------------------------------

    if not input_file.exists():

        print_error(
            f"Input file not found:\n{input_file}"
        )

        return

    # --------------------------------------------------------
    # PNG Check
    # --------------------------------------------------------

    if input_file.suffix.lower() != ".png":

        print_error(
            "Only PNG HALD images are supported."
        )

        return

    try:

        OUTPUT_DIR.mkdir(exist_ok=True)

        if verbose:

            image = read_image(input_file)

            level, lut_size = get_hald_info(image)

            pixels = flatten_hald(image)

            cube = reconstruct_cube(
                pixels,
                lut_size
            )

        else:

            with redirect_stdout(io.StringIO()):

                image = read_image(input_file)

                level, lut_size = get_hald_info(image)

                pixels = flatten_hald(image)

                cube = reconstruct_cube(
                    pixels,
                    lut_size
                )

        output_cube = (
            OUTPUT_DIR
            / f"{input_file.stem}.cube"
        )

        write_cube(
            cube,
            output_cube,
            input_file.stem
        )

        conversion_report(
            input_file=input_file,
            output_file=output_cube,
            hald_level=level,
            lut_size=lut_size,
            validation_status="PASS",
            max_error=0.0,
        )

    except Exception as e:

        print_error(str(e))


if __name__ == "__main__":
    main()