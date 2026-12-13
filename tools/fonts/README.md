# Diagram lettering

The generator reads `medium.json` and `semibold.json` offline. Each character has an advance
width and an SVG outline in 2,048 units per em. The SVGs include only the
outlines they use, so viewers need no installed fonts or network access.

The outlines come from [Inter](https://github.com/google/fonts/tree/main/ofl/inter)
at optical size 14 with Medium (500) for keys and SemiBold (600) for headings
and legends, distributed under the [SIL Open Font License](OFL.txt).
The five quotation marks ‘ ’ “ ” „ use Inter’s round forms (`ss03`) to
distinguish opening and closing quotes from each other and from primes (′ ″).
The diameter sign (⌀) is drawn separately because Inter lacks that glyph.

## Updating the subset

Only this step requires [fontTools](https://github.com/fonttools/fonttools).
If a layout introduces an unsupported character, add it to `CHARS` in
`build_subset.py` and confirm the font contains it.

Use the Google Fonts file `ofl/inter/Inter[opsz,wght].ttf` (Git blob
`047c92f6e2212473dc436020afed689527076d44`). From the repository root,
run the following commands with Python 3 and fontTools 4.61.1.

```sh
python3 tools/fonts/build_subset.py '/path/to/Inter[opsz,wght].ttf'
python3 tools/generate_layouts.py
```
