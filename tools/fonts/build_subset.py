"""Optional maintenance tool. Extract Inter outlines with fontTools."""

import argparse
import json
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

# Printable ASCII, Russian, plus the other characters in the diagrams.
CHARS = (
    "".join(map(chr, range(32, 127)))
    + "".join(map(chr, range(0x410, 0x450))) + "Ёё"
    + "¡¢£§¨©«®°±²³´·¸¹»¿×ßˆˇ˘˚˜˝ІіѢѣѲѳѴѵẞ–—‘’“”„•…‰′″‹›⁄₂₃₄€₽№™←↑→↓⇧−∞≈≠⌃⌘⌥✓"
)


def build(font_path, name, weight, chars):
    font = instantiateVariableFont(TTFont(font_path), {"opsz": 14, "wght": weight})
    if font["head"].unitsPerEm != 2048:
        raise ValueError("Expected 2048 units per em")
    cmap = font.getBestCmap()
    glyphs = font.getGlyphSet()
    subset = {}
    for char in sorted(set(chars)):
        glyph_name = cmap.get(ord(char))
        if glyph_name and char in "‘’“”„":
            # Use Inter's round quotes so they stand apart from primes.
            glyph_name += ".ss03"
        if glyph_name not in glyphs:
            raise ValueError(
                f"{font_path} has no glyph for {char!r} (U+{ord(char):04X}). "
                "Check the font source or supply a custom outline before rebuilding."
            )
        glyph = glyphs[glyph_name]
        pen = SVGPathPen(glyphs, ntos=lambda n: str(round(n)))
        glyph.draw(pen)
        subset[char] = [round(glyph.width), pen.getCommands()]

    # Inter lacks U+2300. Draw a circle and a diagonal in the same coordinate system.
    if weight == 500:
        subset["⌀"] = [1760, "M880 92a650 650 0 1 0 0 1300a650 650 0 1 0 0 -1300"
                   "M880 232a510 510 0 1 1 0 1020a510 510 0 1 1 0 -1020"
                   "M112 64L1558 1510L1648 1420L202 -26Z"]
    lines = [json.dumps(c, ensure_ascii=False) + ": " + json.dumps(v) for c, v in subset.items()]
    Path(__file__).with_name(f"{name}.json").write_text(
        "{\n" + ",\n".join(lines) + "\n}\n", encoding="utf-8"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("font", type=Path, help="path to the Inter variable font")
    args = parser.parse_args()
    try:
        build(args.font, "medium", 500, CHARS)
        build(args.font, "semibold", 600, "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz &·+")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
