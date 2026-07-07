# FEF HALD2CUBE

A lightweight Python utility that converts **HALD CLUT PNG images** into **DaVinci Resolve compatible `.cube` LUTs**.

The project was developed to provide a simple, reliable and transparent alternative for converting HALD images exported from DaVinci Resolve or other applications into industry-standard 3D LUTs.

---
## Why FEF HALD2CUBE?

Many existing HALD conversion tools are difficult to understand, rely on undocumented implementations, or are no longer actively maintained.

FEF HALD2CUBE was developed with three goals:

- Correctness
- Transparency
- Simplicity

Every stage of the conversion pipeline was implemented, verified against reference tools, and tested with real HALDs exported from DaVinci Resolve.

## Features

- Convert HALD PNG images to `.cube` LUTs
- Automatic HALD level detection
- Supports standard HALD resolutions
- Automatic output filename generation
- Clean command-line interface
- Optional verbose mode for debugging
- Lossless decoding pipeline
- Generic implementation (no hardcoded LUT sizes)

---

## Requirements

- Python 3.9 or later
- NumPy
- Pillow

Install the required packages:

```bash
pip install numpy pillow
```

---

## Project Structure

```text
FEF HALD2CUBE/

input/
output/
trusted/
src/
venv/

README.md
```

---

## Usage

Navigate to the `src` folder:

```bash
cd src
```

Run:

```bash
python hald2cube.py "../input/HALD Genesis.png"
```

The generated LUT will automatically be saved as:

```text
output/
HALD Genesis.cube
```

---

## Verbose Mode

To display detailed conversion information:

```bash
python hald2cube.py "../input/HALD Genesis.png" --verbose
```

Verbose mode displays:

- Image information
- HALD information
- Decoder information
- Cube writing information
- Final conversion report

---

## Help

Display the built-in help:

```bash
python hald2cube.py --help
```

---

## Example Output

```text
============================================================
FEF HALD2CUBE v1.0.0
============================================================

INPUT
------------------------------------------------------------
Image      : HALD Genesis.png

HALD
------------------------------------------------------------
Level      : 8
LUT Size   : 64³

OUTPUT
------------------------------------------------------------
Cube File  : HALD Genesis.cube

STATUS
------------------------------------------------------------
✓ HALD converted successfully.

SAVED TO
------------------------------------------------------------
/Users/username/Documents/FEF HALD2CUBE/output/HALD Genesis.cube

============================================================
```

---

## Tested With

The converter has been tested with:

- Identity HALD
- DaVinci Resolve exported HALDs
- Genesis PowerGrade HALD
- LUTify Identity LUT

---

## Current Version

**v1.0.0**

---

## Roadmap

### Version 1.1

- Cube → HALD conversion
- Improved CLI options
- Better error reporting

### Future Versions

- LUT Analyzer
- LUT Resizer
- 3D LUT Visualizer
- macOS GUI
- DaVinci Resolve integration

---

## License

MIT License

---

## Author

Developed by **Rohith Teja**

Project: **FEF HALD2CUBE**