"""Generate OTF and TTF files from the FontForge sources.

Run with FontForge's own Python:

    fontforge -lang=py -script scripts/generate.py <version> <out_dir>
"""

import os
import sys

import fontforge

FONTS = ["Minecraft", "Minecraft-Bold"]


def main():
    version = sys.argv[1] if len(sys.argv) > 1 else "1.0.0"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "dist"
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    for fmt in ("otf", "ttf"):
        os.makedirs(os.path.join(out_dir, fmt), exist_ok=True)

    for name in FONTS:
        font = fontforge.open(os.path.join(root, "fontforge", name + ".sfd"))
        font.version = version
        for fmt in ("otf", "ttf"):
            path = os.path.join(out_dir, fmt, name + "." + fmt)
            font.generate(path, flags=("opentype",))
            print("wrote", path)
        font.close()


main()
