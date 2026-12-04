"""Ship the front page: copy the bundled entry.png to /output/entry.png.

The image is drawn by frontpage.py and stored beside this file, so the
program needs no network and writes the same bytes on every run.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    "/output/entry.png")


if __name__ == "__main__":
    main()
