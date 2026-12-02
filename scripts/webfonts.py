"""Make WOFF and WOFF2 files from the generated TTFs, then check every output.

    python scripts/webfonts.py <dist_dir>
"""

import shutil
import sys
from pathlib import Path

from fontTools.ttLib import TTFont

FONTS = ["Minecraft", "Minecraft-Bold"]
# Glyphs every build must contain (space, letters, digits, Latin-1 and the smiley).
REQUIRED = [ord(c) for c in " AZaz09!?ÀýéÑß€☺"]


def check(path: Path) -> None:
    font = TTFont(path)
    cmap = font.getBestCmap()
    missing = [hex(cp) for cp in REQUIRED if cp not in cmap]
    if missing:
        raise SystemExit(f"{path}: missing glyphs {missing}")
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
