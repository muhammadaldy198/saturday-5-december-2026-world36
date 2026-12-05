#!/usr/bin/env python3
"""Copy the finished broadsheet image to the output directory."""
# The picture is already final, so this script only places it where it belongs.
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.exists(source):
        source = os.path.join(os.getcwd(), "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
