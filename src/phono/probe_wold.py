"""Read-only probe of the three local WOLD CSV files (ticket #7).

    python src/phono/probe_wold.py data/external/wold

Prints JSON with each file's headers in file order, its number of data rows, and the number of nonempty cells in each column.
A cell counts as nonempty if it holds any character at all, so "0" and a single space both count. No row is dropped or changed.

Any problem ends the program with exit code 1, a message on stderr and nothing on stdout: a missing or unreadable file, an empty file,
an empty or repeated header, a row whose width differs from the header (a blank line included), broken quoting, or text that is not UTF-8.
Uses the Python standard library only.
"""
import csv
import json
import sys
from pathlib import Path

FILES = ("borrowings.csv", "forms.csv", "parameters.csv")


class ProbeError(Exception):
    """The input is not a well-formed WOLD table."""


def probe_file(path):
    """Return the headers, data row count and nonempty count per column of one CSV file."""
    path = Path(path)
    try:
        # newline="" leaves line breaks inside quoted cells to the csv module; utf-8-sig drops a byte order mark if there is one
        with path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.reader(handle, strict=True)
            headers = next(reader, None)
            if not headers:
                raise ProbeError(f"{path}: no header row")
            blank = [i + 1 for i, name in enumerate(headers) if not name.strip()]
            if blank:
                raise ProbeError(f"{path}: empty header in column {blank[0]}")
            repeated = sorted({name for name in headers if headers.count(name) > 1})
            if repeated:
                raise ProbeError(f"{path}: duplicate header {', '.join(map(repr, repeated))}")
            rows, filled = 0, [0] * len(headers)
            for row in reader:
                if len(row) != len(headers):
                    raise ProbeError(f"{path}: row ending on line {reader.line_num} has {len(row)} cells, expected {len(headers)}")
                rows += 1
                for i, cell in enumerate(row):
                    if cell != "":
                        filled[i] += 1
    except OSError as error:
        raise ProbeError(f"{path}: cannot read file ({error.strerror or error})") from error
    except UnicodeDecodeError as error:
        raise ProbeError(f"{path}: not valid UTF-8 ({error.reason} at byte {error.start})") from error
    except csv.Error as error:
        raise ProbeError(f"{path}: malformed CSV near line {reader.line_num} ({error})") from error
    # a list keeps the columns in file order whatever reads the JSON
    return {"headers": headers, "rows": rows, "nonempty": [{"column": name, "count": n} for name, n in zip(headers, filled)]}


def probe_directory(directory):
    """Probe all three files. Raises before returning anything if one of them is invalid."""
    directory = Path(directory)
    if not directory.is_dir():
        raise ProbeError(f"{directory}: not a directory")
    return {"files": {name: probe_file(directory / name) for name in FILES}}


def main(arguments=None):
    arguments = sys.argv[1:] if arguments is None else arguments
    if len(arguments) != 1:
        print("usage: probe_wold.py DIRECTORY", file=sys.stderr)
        return 2
    try:
        result = probe_directory(arguments[0])
    except ProbeError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    # ASCII output is the same whatever the terminal's encoding
    print(json.dumps(result, indent=2, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
