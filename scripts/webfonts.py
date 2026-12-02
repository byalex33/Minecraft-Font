"""Make WOFF and WOFF2 files from the generated TTFs, then check every output.

    python scripts/webfonts.py <dist_dir>
"""

import shutil
import sys
from pathlib import Path

from fontTools.pens.recordingPen import RecordingPen
from fontTools.ttLib import TTFont

FONTS = ["Minecraft", "Minecraft-Bold"]
# Glyphs every build must contain: all printable ASCII and Latin-1, plus the extras.
REQUIRED = [*range(0x20, 0x7F), *range(0xA0, 0x100), *(ord(c) for c in "€☺☻♥")]
# One font pixel is 2 units (the em is 18 units = 9 pixels).
PIXEL = 2
# Glyphs that are not pixel art and need not sit on the grid.
IGNORE_GRID = {".notdef", ".null", "nonmarkingreturn"}


def check_grid(path: Path, font: TTFont) -> None:
    """Every point and advance must sit on the pixel grid, or text renders blurry."""
    glyphs = font.getGlyphSet()
    bad = []
    for name in font.getGlyphOrder():
        if name in IGNORE_GRID:
            continue
        advance, _ = font["hmtx"][name]
        pen = RecordingPen()
        glyphs[name].draw(pen)
        points = [pt for _, pts in pen.value for pt in pts]
        if advance % PIXEL or any(x % PIXEL or y % PIXEL for x, y in points):
            bad.append(name)
    if bad:
        raise SystemExit(f"{path}: glyphs off the {PIXEL}-unit pixel grid: {bad}")


def check(path: Path) -> None:
    font = TTFont(path)
    cmap = font.getBestCmap()
    missing = [hex(cp) for cp in REQUIRED if cp not in cmap]
    if missing:
        raise SystemExit(f"{path}: missing glyphs {missing}")
    check_grid(path, font)
    family = font["name"].getDebugName(1)
    version = font["name"].getDebugName(5)
    print(f"ok  {path}  family={family!r}  {version}  glyphs={len(font.getGlyphOrder())}")


def main() -> None:
    dist = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
    web = dist / "web"
    web.mkdir(parents=True, exist_ok=True)

    for name in FONTS:
        src = dist / "ttf" / f"{name}.ttf"
        for flavor in ("woff", "woff2"):
            font = TTFont(src)
            font.flavor = flavor
            font.save(web / f"{name}.{flavor}")

    shutil.copy(Path(__file__).resolve().parent.parent / "web" / "minecraft.css", web)

    for path in sorted(dist.rglob("*")):
        if path.suffix in {".otf", ".ttf", ".woff", ".woff2"}:
            check(path)


if __name__ == "__main__":
    main()
