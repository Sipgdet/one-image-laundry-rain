"""One Image: Rain Starts the Second the Laundry Goes Out.

The entry image (entry.png, drawn with PIL) lives in this repository.
This program copies it to the output directory byte for byte.
Deterministic, no network, no clock, no randomness.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUTPUT_DIR / "entry.png"


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)


if __name__ == "__main__":
    main()
