# Proper English and Russian Typography Layout for macOS

## Keyboard layouts

On an ANSI keyboard, read English on the left and Russian on the right.
Hold **Shift** for the upper row on each key. Centered characters are shared.

![English and Russian keys with and without Shift](images/base.svg)

Both layouts use the same **Option** symbols. Hold **Shift + Option** for
the upper row. Orange accents are dead keys. Press one, then type a supported
letter to combine them. Available combinations depend on the layout.

![Option and Shift + Option symbols for both layouts](images/option.svg)

**NBSP** is a nonbreaking space. **Apple** represents the Apple logo (U+F8FF).
A blank position produces no character.

## Installation

1. Switch to a built-in layout (such as ABC).
2. Remove unwanted layouts in System Settings → Keyboard → Text Input → Edit.
3. Manually delete their bundles from `/Library/Keyboard Layouts/` and
   `~/Library/Keyboard Layouts/`, if present:

   ```sh
   sudo rm -r '/Library/Keyboard Layouts/[Unwanted Layout].bundle'
   rm -r "$HOME/Library/Keyboard Layouts/[Unwanted Layout].bundle"
   ```

4. Clone the repository and install the bundle:

   ```sh
   git clone https://github.com/dreikanter/proper-typography-layout.git
   cd proper-typography-layout
   sudo cp -R ./ProperTypographyLayout.bundle '/Library/Keyboard Layouts/'
   ```

5. Log out and log back in.
6. Go to System Settings → Keyboard → Text Input → Edit, click + and add **English – Proper Typography** and/or **Russian – Proper Typography**.
7. Select the new layout and test the grave/tilde key.

## Regenerating the diagrams

After editing either `.keylayout` file, run `python3 tools/generate_layouts.py`
from the repository root to update both SVGs in `images/`. The script uses
only the Python 3 standard library and leaves the keyboard bundle unchanged.

Run `python3 tools/generate_layouts.py --check` to check for missing or
outdated diagrams without writing files.

The diagrams use [Inter outlines](tools/fonts/) and render without
installing a font or connecting to a font service.
