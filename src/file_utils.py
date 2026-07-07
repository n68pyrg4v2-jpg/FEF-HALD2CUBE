from pathlib import Path


def get_output_cube_name(input_path, output_folder="../output"):
    """
    Automatically generate an output .cube filename.

    Example
    -------
    Genesis_HALD.png
        ↓
    ../output/Genesis_HALD.cube
    """

    input_path = Path(input_path)

    output_folder = Path(output_folder)

    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / (input_path.stem + ".cube")

    return str(output_file)
    