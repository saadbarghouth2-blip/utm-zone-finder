# UTM Zone Finder

Find WGS 84 UTM zone, hemisphere, latitude band and EPSG code, including Norway and Svalbard exceptions.

Category: GIS / coordinates. Original MIT-licensed Python utility, independently installable on Windows, Linux and macOS. Inputs stay local. No service account, API key, analytics or remote upload is used.

## Install

Requires Python 3.11 or later.

```sh
git clone https://github.com/saadbarghouth2-blip/utm-zone-finder.git
cd utm-zone-finder
python -m venv .venv
```

Windows: `.venv/Scripts/python.exe -m pip install -e .`

Linux/macOS: `.venv/bin/python -m pip install -e .`

Activate that environment or replace `python` below with its interpreter. A console command named `utm-zone-finder` is also installed. Each project has its own package namespace and can coexist with the other utilities.

## Example

The files in `examples/` are synthetic test fixtures. Copy them into a working directory and run:

```sh
python -m utm_zone_finder coordinates.json --output zones.json
```

Use `python -m utm_zone_finder --help` for every option. Outputs are not overwritten unless `--overwrite` is explicitly supplied. JSON and text tools accept `--output -` for standard output; CSV, directory and database outputs require a real path. Successful commands exit 0; malformed input or I/O errors exit 2. Validation commands additionally exit 1 when the report marks data invalid.

## Behavior and limits

Returns WGS 84 EPSG 326xx/327xx suggestions and the conventional zone exceptions. It does not project coordinates or select a local engineering CRS. Polar areas outside UTM coverage require a different system.

These tools are designed for ordinary files that fit in local memory unless otherwise documented. They do not replace a full GIS, database or enterprise ETL platform. See `utm_zone_finder/core.py` for the reusable Python API and its validations.

## Test

```sh
python -m unittest discover -s tests -v
```

Tests cover core behavior, edge cases and the documented CLI example. GitHub Actions runs on Windows and Linux. No private datasets or credentials are needed.

## License and data

[MIT License](LICENSE). Preserve the license notice when redistributing code. Dependencies retain their own licenses. The code license does not grant rights to third-party input data; examples here are original synthetic fixtures.
