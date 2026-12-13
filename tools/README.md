# Regenerating the keyboard diagrams

After editing either `.keylayout` file, run this command from the repository
root to update both SVGs in [images](../images/).

```sh
python3 tools/generate_layouts.py
```

To check for missing or outdated diagrams without writing files, run
`python3 tools/generate_layouts.py --check`.

The generator uses only the Python 3 standard library and leaves the keyboard
bundle unchanged. The SVGs include [Inter outlines](fonts/) so they render
offline without an installed font.

# Menu bar icons

The [English](icons/English.svg) and [Russian](icons/Russian.svg) sources use
black paths on transparent backgrounds. Keep `TISIconIsTemplate` enabled for
both layouts so macOS can tint the icons.

To rebuild an icon on macOS, export the SVG into an `.iconset` folder at
16, 32, 128, 256 and 512 points, each at 1× and 2× (for example,
`icon_16x16.png` and `icon_16x16@2x.png`). Run `iconutil -c icns` on the
folder and replace the matching `.icns` file in the bundle’s `Contents/Resources/`.
