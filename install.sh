#!/bin/sh
set -eu

check_bundle() {
  if [ -L "$1" ] || [ ! -s "$1/Contents/Info.plist" ] ||
     [ ! -s "$1/Contents/Resources/English – Proper Typography.keylayout" ] ||
     [ ! -s "$1/Contents/Resources/Russian – Proper Typography.keylayout" ]; then
    echo "Expected a complete Proper Typography bundle at $1." >&2
    return 1
  fi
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

  if [ -e "$system" ] || [ -L "$system" ]; then
    echo "Already present at $system. Nothing changed."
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
  check_bundle "$tmp/$bundle"

  action=Installed
  if [ -e "$target" ] || [ -L "$target" ]; then
    check_bundle "$target"
    mv "$target" "$tmp/previous"
    action=Updated
  fi

  mv -n "$tmp/$bundle" "$layouts/"
  if [ -d "$tmp/$bundle" ]; then
    echo "Could not replace $target." >&2
    return 1
  fi
  echo "$action $target."
}

main
