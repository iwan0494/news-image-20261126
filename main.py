"""Entry program: write the front page image to /output/entry.png.

Standard library only. The image itself is drawn by render_poster.py and
shipped in this repository as poster.png; this program only copies it to
the output directory the harness provides. The copy is deterministic:
running this program twice writes byte-identical output.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "poster.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
