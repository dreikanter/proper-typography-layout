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

Both layouts come in one bundle. Install it for your account using **Finder**
or **Terminal**, then enable the layouts you want.
Neither method requires Git or administrator privileges.

If you already have `ProperTypographyLayout.bundle` in `~/Library/Keyboard Layouts/`
or `/Library/Keyboard Layouts/`, skip straight to [enabling the layouts](#enable-the-layouts).

### Manual installation in Finder

1. [Download the ZIP](https://github.com/dreikanter/proper-typography-layout/archive/refs/heads/main.zip)
   and open it. If you already have a clone of the repository, use that folder instead.
2. Copy `ProperTypographyLayout.bundle` from the folder.
3. In Finder, press **Shift–Command–G**, enter `~/Library/Keyboard Layouts/`,
   and press Return. If the folder is missing, create `Keyboard Layouts` inside `~/Library/`.
4. Paste the bundle. If Finder asks to replace an existing copy, click **Stop**.

### Automated installation in Terminal

You can [inspect the installer](install.sh) before running it. This command
runs the latest version from `main` and leaves existing layouts untouched.

```sh
curl -fsSL https://raw.githubusercontent.com/dreikanter/proper-typography-layout/main/install.sh | sh
```

### Enable the layouts

1. Log out of macOS and log back in.
2. Go to System Settings → Keyboard → Text Input → Edit and click **+**.
3. Add **English – Proper Typography**, **Russian – Proper Typography**, or both.
4. Select a new layout from the input menu and test the grave/tilde key.

## Regenerating the diagrams

After editing either `.keylayout` file, run `python3 tools/generate_layouts.py`
from the repository root to update both SVGs in `images/`. The script uses
only the Python 3 standard library and leaves the keyboard bundle unchanged.

Run `python3 tools/generate_layouts.py --check` to check for missing or
outdated diagrams without writing files.

The diagrams use [Inter outlines](tools/fonts/) and render without
installing a font or connecting to a font service.
