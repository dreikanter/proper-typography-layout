#!/bin/sh
set -eu

# When piped into sh, wait for the whole function before starting the install.
main() {
  bundle=ProperTypographyLayout.bundle
  layouts="$HOME/Library/Keyboard Layouts"

  for dir in "$layouts" "/Library/Keyboard Layouts"; do
    if [ -e "$dir/$bundle" ] || [ -L "$dir/$bundle" ]; then
      echo "Already present at $dir/$bundle. Nothing changed."
      return
    fi
  done

  mkdir -p "$layouts"
  tmp=$(mktemp -d "$layouts/.proper.XXXXXXXX")
  trap 'rm -rf "$tmp"' EXIT

  curl -q -fsSL --proto '=https' --retry 2 -o "$tmp/layout.tar.gz" \
    https://github.com/dreikanter/proper-typography-layout/archive/refs/heads/main.tar.gz
  tar -xzf "$tmp/layout.tar.gz" -C "$tmp" --strip-components 1 \
    "proper-typography-layout-main/$bundle"
  mv -nv "$tmp/$bundle" "$layouts/"
}

main
