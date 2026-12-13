# Proper Typography Keyboard Layouts for macOS

English and Russian keyboard layouts with convenient access to typographic symbols.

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

Both layouts come in one bundle. Install it for your account using **Terminal**
or **Finder**, then enable the layouts you want.
Neither method requires Git or administrator privileges.

If you only have a system-wide installation in `/Library/Keyboard Layouts/`,
skip straight to [enabling the layouts](#enable-the-layouts). The installer
leaves the system-wide copy untouched.

### Automated installation in Terminal

You can [inspect the installer](install.sh) before running it.

```sh
curl -fsSL https://raw.githubusercontent.com/dreikanter/proper-typography-layout/main/install.sh | sh
```

Run the same command again to update or repair both layouts. It replaces
`~/Library/Keyboard Layouts/ProperTypographyLayout.bundle` with the copy from
`main`, overwriting any local edits inside the bundle. Other layouts are untouched.
After Terminal prints `Updated`, log out and back in to use the new layouts.

### Manual installation in Finder

1. [Download the ZIP](https://github.com/dreikanter/proper-typography-layout/archive/refs/heads/main.zip)
   and open it. If you already have a clone of the repository, use that folder instead.
2. Copy `ProperTypographyLayout.bundle` from the folder.
3. In Finder, press **Shift–Command–G**, enter `~/Library/Keyboard Layouts/`,
   and press Return. If the folder is missing, create `Keyboard Layouts` inside `~/Library/`.
4. Paste the bundle. If Finder asks to replace an existing copy, click **Stop**.

### Enable the layouts

1. Log out of macOS and log back in.
2. Go to System Settings → Keyboard → Text Input → Edit and click **+**.
3. Add **English – Proper Typography**, **Russian – Proper Typography**, or both.
4. Select a new layout from the input menu and test the grave/tilde key.

## Menu bar preview

<img src="images/menu-bar.png" width="444" alt="Menu bar with En for English on the left and Ру for Russian on the right, in light and dark mode">
