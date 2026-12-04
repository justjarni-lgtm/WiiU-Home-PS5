# Wii U Modern theme

A custom Playtendoh launcher theme for a Wii U-focused setup. It keeps the existing Playtendoh
layout and Wii U bubble motif, with light grey and white surfaces, Nintendo-blue accents,
translucent panels and rounder corners.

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

- Uses the built-in light theme as its base, retaining the existing layout and component styling.
- Keeps the Wii U's existing bubble motif rather than introducing a new screen or navigation model.
- Uses supported theme colour tokens, corner scale and motif options from `port/ui/theme.h`.
- This is a theme, not the proposed WaraWara Plaza-style home-screen redesign. That larger layout
  needs the project owner's approval before implementation.
