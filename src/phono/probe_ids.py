"""Read-only probe of the three local IDS CSV files (ticket #9).

    python src/phono/probe_ids.py data/external/ids

Prints the same JSON as probe_wold.py, for forms.csv, languages.csv and parameters.csv: each file's headers in file order, its number of
data rows, and the number of nonempty cells in each column. Rules for empty cells and errors are those of probe_wold.probe_file.
It says nothing about what a column means. Uses the Python standard library only.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # find probe_wold.py from any working folder
from probe_wold import ProbeError, probe_file  # noqa: E402

FILES = ("forms.csv", "languages.csv", "parameters.csv")


def probe_directory(directory):
    """Probe all three files. Raises before returning anything if one of them is invalid."""
    directory = Path(directory)
    if not directory.is_dir():
        raise ProbeError(f"{directory}: not a directory")
    return {"files": {name: probe_file(directory / name) for name in FILES}}


def main(arguments=None):
    arguments = sys.argv[1:] if arguments is None else arguments
    if len(arguments) != 1:
        print("usage: probe_ids.py DIRECTORY", file=sys.stderr)
        return 2
    try:
        result = probe_directory(arguments[0])
    except ProbeError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, ensure_ascii=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
