# Changelog

## 1.2.0 — 2026-12-02

### Added
- U+00AD soft hyphen, U+00FE þ and U+00FF ÿ in both weights. The font now covers every visible character from U+0020 to U+00FF.
- The build now fails if any printable ASCII or Latin-1 character is missing.

## 1.1.0 — 2026-12-02

### Fixed
- Blurry text (#3). Every glyph was half a font pixel off the grid and every advance was odd, so letters alternated on and off the pixel grid. Outlines now start at the origin and every advance is a whole number of pixels. Text is sharp at any font size that is a multiple of 9px.
- Letter spacing is now 1 pixel, as in the game (it was 1.5 pixels). Text is about 7% narrower than in v1.0.
- The no-break space (U+00A0) is now as wide as the space in both weights.

### Added
- Automated build from the FontForge sources (`build.sh`, GitHub Actions).
- TTF, WOFF and WOFF2 files and a ready-made `minecraft.css`.
- A build check that fails if a glyph leaves the pixel grid.

### Known gaps
- No glyphs yet for U+00AD (soft hyphen), U+00FE (þ) and U+00FF (ÿ).

## 1.0 — 2022-08-25
- First release by Idrees Hassan.
