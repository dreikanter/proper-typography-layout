#!/bin/sh
set -eu

english="Contents/Resources/English – Proper Typography.keylayout"
russian="Contents/Resources/Russian – Proper Typography.keylayout"

check_download() {
  if [ -L "$1" ] || [ ! -s "$1/Contents/Info.plist" ] ||
     [ ! -s "$1/$english" ] || [ ! -s "$1/$russian" ]; then
    echo "Expected a complete Proper Typography bundle at $1." >&2
    return 1
  fi
}

# A damaged installation may have only one layout or its original metadata.
is_installed_bundle() {
  if [ -L "$1" ] || [ ! -d "$1" ]; then
    return 1
  fi
  if [ -f "$1/$english" ] || [ -f "$1/$russian" ]; then
    return 0
  fi
  [ -f "$1/Contents/Info.plist" ] &&
    grep -Fq '<string>Proper Typography Layout</string>' "$1/Contents/Info.plist"
}

cleanup() {
  # If the new bundle is still staged, restore the previous one.
  if [ -d "$tmp/previous" ] && [ -d "$tmp/$bundle" ]; then
    if [ -e "$target" ] || [ -L "$target" ] || ! mv "$tmp/previous" "$target"; then
      echo "Previous bundle saved at $tmp/previous." >&2
      return 1
    fi
  fi
  rm -rf "$tmp"
}

# When piped into sh, wait for the whole function before starting the install.
main() {
  bundle=ProperTypographyLayout.bundle
  layouts="$HOME/Library/Keyboard Layouts"
  target="$layouts/$bundle"
  system="/Library/Keyboard Layouts/$bundle"

  if [ ! -e "$target" ] && { [ -e "$system" ] || [ -L "$system" ]; }; then
    echo "System-wide installation at $system. This installer only updates per-user copies."
    return
  fi

  mkdir -p "$layouts"
  tmp=$(mktemp -d "$layouts/.proper.XXXXXXXX")
  trap cleanup EXIT
  trap 'exit 1' HUP INT TERM

  curl -q -fsSL --proto '=https' --retry 2 -o "$tmp/layout.tar.gz" \
    https://github.com/dreikanter/proper-typography-layout/archive/refs/heads/main.tar.gz
  tar -xzf "$tmp/layout.tar.gz" -C "$tmp" --strip-components 1 \
    "proper-typography-layout-main/$bundle"
  check_download "$tmp/$bundle"

  action=Installed
  if [ -e "$target" ] || [ -L "$target" ]; then
    if ! is_installed_bundle "$target"; then
      echo "Cannot identify $target as a Proper Typography bundle. Nothing changed." >&2
      return 1
    fi
    mv "$target" "$tmp/previous"
    action=Updated
  fi

  mv -n "$tmp/$bundle" "$layouts/"
  if [ -d "$tmp/$bundle" ]; then
    echo "Could not replace $target." >&2
    return 1
  fi
  echo "$action $target."
  echo "Log out and back in to use the new layouts."
}

main
