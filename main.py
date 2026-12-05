#!/usr/bin/env python3
"""Copy the broadsheet image next to this file into /output."""
# The image is the whole front page; this script only delivers it unchanged.
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"entry.png not found next to main.py: {source}", file=sys.stderr)
        return 1
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        destination = os.path.join(output_dir, "entry.png")
        shutil.copyfile(source, destination)
    except OSError as exc:
        print(f"could not write to {output_dir}: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
