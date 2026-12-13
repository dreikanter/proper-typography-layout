#!/bin/sh
set -eu

# When piped into sh, wait for the whole function before starting the install.
main() {
  bundle=ProperTypographyLayout.bundle
  layouts="${HOME:?}/Library/Keyboard Layouts"
  if [ -L "$layouts" ]; then
    echo "Cannot install through a symbolic link at $layouts." >&2
    return 1
  fi
  mkdir -p "$layouts"
  tmp=$(mktemp -d "$layouts/.proper.XXXXXXXX")
  trap 'rm -rf "$tmp"' EXIT

  curl -q -fsSL --proto '=https' --retry 2 -o "$tmp/layout.tar.gz" \
    https://github.com/dreikanter/proper-typography-layout/archive/refs/heads/main.tar.gz
  tar -xzf "$tmp/layout.tar.gz" -C "$tmp" --strip-components 1 \
    "proper-typography-layout-main/$bundle"

  contents="$tmp/$bundle/Contents"
  if [ ! -s "$contents/Info.plist" ] ||
     [ ! -s "$contents/Resources/English – Proper Typography.keylayout" ] ||
     [ ! -s "$contents/Resources/Russian – Proper Typography.keylayout" ]; then
    echo "The downloaded keyboard layout bundle is incomplete." >&2
    return 1
  fi

  rm -rf "$layouts/$bundle"
  mv "$tmp/$bundle" "$layouts/"
  echo "Installed $layouts/$bundle."
  echo "Log out and back in to use the new layouts."
}

main
