#!/usr/bin/env python3
"""Copies the shared files of this repo into the ToggleWear Mini samples.

This repo is the source of the `traffic` folder. Every sample has a copy
of it. Run this script after you change the folder here:

    python3 sync.py            copy the folder into every sample
    python3 sync.py --check    change nothing; say which samples differ

The samples must be folders next to this one, with names that start with
`ld-sample-app-`. The script copies files only. It does not commit.
"""

import argparse
import filecmp
import shutil
import sys
from pathlib import Path

SHARED_FOLDER = "traffic"
IGNORED = {".venv", "__pycache__", ".DS_Store"}

HERE = Path(__file__).resolve().parent


def shared_files(folder):
    """Returns the relative paths of the files in a copy of the folder."""
    if not folder.is_dir():
        return set()
    return {
        path.relative_to(folder)
        for path in folder.rglob("*")
        if path.is_file() and not IGNORED.intersection(path.relative_to(folder).parts)
    }


def differences(source, target):
    """Lists what must change to make the target the same as the source."""
    source_files, target_files = shared_files(source), shared_files(target)
    changes = [f"add {name}" for name in sorted(source_files - target_files)]
    changes += [f"delete {name}" for name in sorted(target_files - source_files)]
    changes += [
        f"update {name}"
        for name in sorted(source_files & target_files)
        if not filecmp.cmp(source / name, target / name, shallow=False)
    ]
    return changes


def copy(source, target):
    for name in shared_files(target) - shared_files(source):
        (target / name).unlink()
    for name in shared_files(source):
        (target / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / name, target / name)


def main():
    parser = argparse.ArgumentParser(description="Copies the shared files into the ToggleWear Mini samples.")
    parser.add_argument("--check", action="store_true", help="change nothing; say which samples differ")
    parser.add_argument("samples", nargs="*", help="sample folders to use (default: every ld-sample-app-* folder next to this one)")
    arguments = parser.parse_args()

    if arguments.samples:
        samples = [Path(sample).resolve() for sample in arguments.samples]
    else:
        samples = sorted(
            path for path in HERE.parent.glob("ld-sample-app-*") if path.is_dir() and path != HERE
        )
    if not samples:
        print("No sample folders found next to this one.", file=sys.stderr)
        return 1

    source = HERE / SHARED_FOLDER
    different = 0
    for sample in samples:
        changes = differences(source, sample / SHARED_FOLDER)
        if not changes:
            print(f"{sample.name}: up to date")
            continue
        different += 1
        if arguments.check:
            print(f"{sample.name}: differs ({', '.join(changes)})")
        else:
            copy(source, sample / SHARED_FOLDER)
            print(f"{sample.name}: copied ({', '.join(changes)})")

    if arguments.check and different:
        print(f"{different} of {len(samples)} samples differ. Run: python3 sync.py", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
