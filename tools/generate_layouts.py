"""Render the ANSI typing layers of the two Proper Typography layouts."""

import argparse
import json
import re
from html import escape
from pathlib import Path
from unicodedata import category
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "ProperTypographyLayout.bundle" / "Contents" / "Resources"


def row(*keys):
    """A macOS key code occupies one unit. Pairs give (code, width), with None for blank keys."""
    return [key if isinstance(key, tuple) else (key, 1) for key in keys]


SPACE = 49
ROWS = [
    row(50, 18, 19, 20, 21, 23, 22, 26, 28, 25, 29, 27, 24, (None, 2)),
    row((None, 1.5), 12, 13, 14, 15, 17, 16, 32, 34, 31, 35, 33, 30, (42, 1.5)),
    row((None, 1.75), 0, 1, 2, 3, 5, 4, 38, 40, 37, 41, 39, (None, 2.25)),
    row((None, 2.25), 6, 7, 8, 9, 11, 45, 46, 43, 47, 44, (None, 2.75)),
    row((None, 1.25), (None, 1.25), (None, 1.25), (SPACE, 7.25),
        (None, 1.25), (None, 1.25), (None, 1.5)),
]
KEY_CODES = [code for keys in ROWS for code, _ in keys if code is not None]
UNIT = 85
ROW_HEIGHT = 92
GAP = 10
HEADER = 80
SIDE_PADDING = 45  # Total across both sides.
CANVAS_WIDTH = SIDE_PADDING + round(UNIT * max(sum(w for _, w in keys) for keys in ROWS))
CANVAS_HEIGHT = HEADER + len(ROWS) * ROW_HEIGHT + 30

SPECIAL = {" ": "Space", "\u00a0": "NBSP", "\uf8ff": "Apple"}
LABEL_OFFSETS = {"en": -17, "shared": 0, "ru": 17}
# Outlines and advances in 2048 units per em. See tools/fonts/README.md.
GLYPHS = {
    weight: json.loads((ROOT / "tools/fonts" / filename).read_text(encoding="utf-8"))
    for weight, filename in [(500, "medium.json"), (600, "semibold.json")]
}


def parse_layout(path):
    """Normalize XML 1.1 control references for ElementTree's XML 1.0 parser."""
    # C0 controls need at most two digits in either base, ignoring leading zeros.
    short_reference = r"&#(?:x0*([0-9a-fA-F]{1,2})|0*([0-9]{1,2}));"

    def normalize_reference(match):
        hexadecimal, decimal = match.groups()
        code = int(hexadecimal, 16) if hexadecimal else int(decimal)
        if 0 < code < 32 and code not in (9, 10, 13):
            # XML 1.0 allows DEL, which read_layout still rejects on visible keys.
            return "&#127;"
        return match[0]

    source = path.read_text(encoding="utf-8")
    return ET.fromstring(re.sub(short_reference, normalize_reference, source))


def read_layout(language):
    path = RESOURCES / f"{language} – Proper Typography.keylayout"
    root = parse_layout(path)
    layout = root.find("layouts/layout[@first='0']")
    maps = root.find(f"keyMapSet[@id='{layout.attrib['mapSet']}']")
    modifiers = root.find(f"modifierMap[@id='{layout.attrib['modifiers']}']")
    actions = {a.attrib["id"]: a.find("when[@state='none']") for a in root.find("actions")}
    accents = {w.attrib["state"]: w.attrib["output"] for w in root.find("terminators")}

    layers = {}
    for select in modifiers:
        for modifier in select:
            # Optional modifiers are released. Only draw normal typing layers.
            required = {k for k in modifier.attrib["keys"].split() if not k.endswith("?")}
            if required - {"anyOption", "anyShift"}:
                continue
            layer = ("anyOption" in required, "anyShift" in required)
            keymap = maps.find(f"keyMap[@index='{select.attrib['mapIndex']}']")
            keys = {int(k.attrib["code"]): k for k in keymap}
            outputs = {}
            for code in KEY_CODES:
                key = keys[code]
                # The breve action has an empty string as its ID.
                if "action" in key.attrib:
                    key = actions[key.attrib["action"]]
                state = key.get("next")
                value = accents[state] if state else key.attrib["output"]
                if any(category(char) == "Cc" for char in value):
                    keys_pressed = modifier.attrib["keys"] or "unmodified"
                    raise ValueError(
                        f"{language} key {code} ({keys_pressed}) outputs a control character"
                    )
                outputs[code] = (value, bool(state))
            layers[layer] = outputs
    return layers


def text(used, x, y, value, size, *, style="", weight=600, centered=True):
    """Position the outlines in font units, keeping the original label accessible."""
    font = GLYPHS[weight]
    try:
        glyphs = [font[char] for char in value]
    except KeyError as error:
        char = error.args[0]
        raise ValueError(
            f"Missing glyph {char!r} (U+{ord(char):04X}, weight {weight}). "
            "See tools/fonts/README.md."
        ) from None
    cursor = -sum(advance for advance, _ in glyphs) / 2 if centered else 0
    scale = size / 2048
    parts = [f'<g aria-label="{escape(value)}" class="{style}" '
             f'transform="translate({x} {y}) scale({scale} -{scale})">']
    for char, (advance, path) in zip(value, glyphs):
        if path:
            glyph_id = f"w{weight}-u{ord(char):04x}"
            used[glyph_id] = path
            parts.append(f'<use xlink:href="#{glyph_id}" x="{cursor}"/>')
        cursor += advance
    parts.append("</g>")
    return "".join(parts)


def keycap(x, y, width, style):
    return (f'<rect class="{style}" x="{x + GAP // 2}" y="{y + GAP // 2}" '
            f'width="{width - GAP}" height="{ROW_HEIGHT - GAP}" rx="10"/>')


def key_labels(code, option, english, russian):
    """Yield each row's outputs, merging identical English and Russian labels."""
    for shift in (False, True):
        layer = (option, shift)
        left, right = english[layer][code], russian[layer][code]
        if option and left != right:
            raise ValueError(f"Shared Option diagram differs at key {code}, Shift={shift}")
        if code == SPACE and shift:
            if any(m[layer][code] != m[option, False][code] for m in (english, russian)):
                raise ValueError("Space needs separate Shift labels")
            continue

        if left == right:
            yield shift, "shared", left
        else:
            yield shift, "en", left
            yield shift, "ru", right


def label_size(label):
    if len(label) > 3:
        return 18
    if label == "№":
        return 23
    if len(label) > 1:
        return 24
    return 27


def legends(used, code, x, y, option, english, russian):
    for shift, language, (value, dead) in key_labels(code, option, english, russian):
        if not value:
            continue
        label = SPECIAL.get(value, value)
        cx = x + LABEL_OFFSETS[language]
        if code == SPACE:
            baseline = y + 54
        else:
            baseline = y + (39 if shift else 74)

        if dead:
            style = "dead"
            top = y + (10 if shift else 45)
            yield (f'<rect x="{cx - 18}" y="{top}" width="36" height="32" '
                   'class="dead-frame" fill="none" rx="6"/>')
            # Cedilla sits below the baseline. Other accents sit above it.
            baseline += -8 if label == "¸" else 9
        elif shift:
            style = "shift"
        else:
            style = "ru" if language == "ru" else ""
        yield text(used, cx, baseline, label, label_size(label), style=style, weight=500)


# Preserve the dark palette for renderers without media query support.
STYLES = """svg { fill: #f7f9fb; }
.background { fill: #121519; }
.key, .mod { stroke-width: 2; }
.key { fill: #20242a; stroke: #3a4047; }
.mod { fill: #191d22; stroke: #292e35; }
.ru { fill: #39efc2; }
.shift { fill: #c1fa55; }
.dead { fill: #ffad65; }
.dead-frame { stroke: #ffad65; }

@media (prefers-color-scheme: light) {
  svg { fill: #182039; }
  .background { fill: #f5f8ff; }
  .key { fill: #ffffff; stroke: #c2cde1; }
  .mod { fill: #e9edf1; stroke: #d7dee5; }
  .ru { fill: #0964e8; }
  .shift { fill: #d41470; }
  .dead { fill: #b84b00; }
  .dead-frame { stroke: #b84b00; }
}"""


def render(option, english, russian):
    if option:
        title = "Option · Both layouts"
        legend = [(700, "", "Option"), (927, "shift", "Shift + Option"), (1170, "dead", "Dead key")]
    else:
        title = "English & Russian"
        legend = [(625, "", "English · left"), (883, "ru", "Russian · right"), (1150, "shift", "Shift · top")]

    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{CANVAS_WIDTH}" height="{CANVAS_HEIGHT}" viewBox="0 0 {CANVAS_WIDTH} {CANVAS_HEIGHT}" xmlns:xlink="http://www.w3.org/1999/xlink">
<title>{escape(title)}</title>
<style>
{STYLES}
</style>
<rect width="{CANVAS_WIDTH}" height="{CANVAS_HEIGHT}" class="background"/>''']
    used = {}
    out.append(text(used, 34, 53, title, size=29, centered=False))
    for x, style, label in legend:
        out.append(text(used, x, 52, label, size=22, style=style))

    for index, keys in enumerate(ROWS):
        x = SIDE_PADDING // 2
        y = HEADER + index * ROW_HEIGHT
        for code, units in keys:
            width = UNIT * units
            if code is None:
                out.append(keycap(x, y, width, "mod"))
            else:
                out.append(f'<g id="key-{code}">')
                out.append(keycap(x, y, width, "key"))
                out.extend(legends(used, code, x + width / 2, y, option, english, russian))
                out.append("</g>")
            x += width

    # Include each used glyph only once per standalone SVG.
    definitions = ["<defs>"]
    for glyph_id, path in sorted(used.items()):
        definitions.append(f'<path id="{glyph_id}" d="{path}"/>')
    definitions.append("</defs>")
    out[1:1] = definitions
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the SVGs are missing or stale")
    args = parser.parse_args()
    english = read_layout("English")
    russian = read_layout("Russian")
    images = ROOT / "images"
    diagrams = {
        images / "base.svg": render(False, english, russian),
        images / "option.svg": render(True, english, russian),
    }
    stale = []
    for path, svg in diagrams.items():
        data = svg.encode("utf-8")
        if args.check:
            if not path.is_file() or path.read_bytes() != data:
                stale.append(path.name)
        else:
            images.mkdir(exist_ok=True)
            path.write_bytes(data)
    if stale:
        raise SystemExit("Regenerate " + ", ".join(stale) + " with python3 tools/generate_layouts.py")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, ET.ParseError) as error:
        raise SystemExit(str(error)) from None
