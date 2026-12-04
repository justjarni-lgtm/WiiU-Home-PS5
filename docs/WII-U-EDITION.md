# Wii U Modern theme

This is a custom Playtendoh launcher theme for a Wii U-focused setup. It keeps the existing
Playtendoh layout and Wii U bubble motif, with a deep blue background, brighter Wii U blue accents,
translucent blue panels and slightly rounder corners.

## Install

1. Copy `wii-u-modern.json` to `/data/ps5cemu/themes/` on the PS5.
2. Open Playtendoh, then **Settings > Launcher > Theme**.
3. Choose **Wii U Modern**.
4. To keep the launcher focused on Wii U, open **Settings > Launcher > Sides** and hide every
   system except **Wii U**.

The theme changes appearance only. Hiding other sides changes what the launcher shows; it does not
remove their emulator files from the installation. The Wii U games and Cemu setup remain managed by
Playtendoh as before.

## Design notes

- Uses the built-in `classic` theme as its base, so the existing layout and component styling remain
  intact.
- Keeps the Wii U's existing side motif rather than introducing a new screen or navigation model.
- Uses the supported theme colour tokens, corner scale and motif options from `port/ui/theme.h`.
