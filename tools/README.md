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
