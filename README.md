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

1. [Download the ZIP](https://github.com/dreikanter/proper-typography-layout/archive/a56bc2e19ce79ac35bcf2f4fe47fdf5efa60b34c.zip)
   and open it. If you already have a clone of the repository, use that folder instead.
2. Copy `ProperTypographyLayout.bundle` from the folder.
3. In Finder, press **Shift–Command–G**, enter `~/Library/Keyboard Layouts/`,
   and press Return. If the folder is missing, create `Keyboard Layouts` inside `~/Library/`.
4. Paste the bundle. If Finder asks to replace an existing copy, click **Stop**.

### Automated installation in Terminal

Paste the whole block into Terminal. It downloads a fixed revision and checks
the archive’s SHA-256 checksum before extracting the bundle. Only the commands
shown here run.

```sh
(
  set -eu
  revision=a56bc2e19ce79ac35bcf2f4fe47fdf5efa60b34c
  bundle=ProperTypographyLayout.bundle
  layouts="$HOME/Library/Keyboard Layouts"

  for dir in "$layouts" "/Library/Keyboard Layouts"; do
    if [ -e "$dir/$bundle" ] || [ -L "$dir/$bundle" ]; then
      echo "Already present at $dir/$bundle. Nothing changed."
      exit 0
    fi
  done

  mkdir -p "$layouts"
  tmp=$(mktemp -d "$layouts/.proper.XXXXXXXX")
  trap 'rm -rf "$tmp"' EXIT
  cd "$tmp"

  curl -q -fsSL --proto '=https' --retry 2 -o layout.tar.gz \
    "https://github.com/dreikanter/proper-typography-layout/archive/$revision.tar.gz"
  gunzip layout.tar.gz
  echo 'b90ad0d2c4363bbe2beadbd2565770332b99d49f5ceef7826309af6d6403a755  layout.tar' | shasum -a 256 -c -
  tar -xf layout.tar --strip-components 1 "proper-typography-layout-$revision/$bundle"
  mv -n "$bundle" "$layouts/"
  if [ -d "$bundle" ]; then
    echo "Kept the existing copy at $layouts/$bundle."
  else
    echo "Installed $layouts/$bundle."
  fi
)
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
