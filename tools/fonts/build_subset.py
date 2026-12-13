"""Optional maintenance tool. Extract Inter SemiBold outlines with fontTools."""

import json
from pathlib import Path
import sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

# Printable ASCII, Russian, plus the other characters in the diagrams.
CHARS = (
    "".join(map(chr, range(32, 127)))
    + "".join(map(chr, range(0x410, 0x450))) + "Ёё"
    + "¡¢£§¨©«®°±²³´·¸¹»¿×ßˆˇ˘˚˜˝ІіѢѣѲѳѴѵẞ–—‘’“”„•…‰′″‹›⁄₂₃₄€₽№™←↑→↓⇧−∞≈≠⌃⌘⌥✓"
)


def main():
    font = instantiateVariableFont(TTFont(sys.argv[1]), {"opsz": 14, "wght": 600})
    if font["head"].unitsPerEm != 2048:
        raise ValueError("Expected 2048 units per em")
    cmap = font.getBestCmap()
    glyphs = font.getGlyphSet()
    subset = {}
    for char in sorted(set(CHARS)):
        glyph = glyphs[cmap[ord(char)]]
        pen = SVGPathPen(glyphs, ntos=lambda n: str(round(n)))
        glyph.draw(pen)
        subset[char] = [round(glyph.width), pen.getCommands()]

    # Inter lacks U+2300. Draw a circle and a diagonal in the same coordinate system.
    subset["⌀"] = [1760, "M880 92a650 650 0 1 0 0 1300a650 650 0 1 0 0 -1300"
                   "M880 260a482 482 0 1 1 0 964a482 482 0 1 1 0 -964"
                   "M102 74L1548 1520L1658 1410L212 -36Z"]
    lines = [json.dumps(c, ensure_ascii=False) + ": " + json.dumps(v) for c, v in subset.items()]
    Path(__file__).with_name("semibold.json").write_text(
        "{\n" + ",\n".join(lines) + "\n}\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
