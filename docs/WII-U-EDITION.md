# Wii U Modern theme

A Wii U-focused Playtendoh edition with a light, blue-accented theme and a dedicated cover-tile
layout for the Wii U games library. It is the games menu only, not a WaraWara Plaza or launcher
home-screen redesign.

## Install

1. Copy `wii-u-modern.json` to `/data/ps5cemu/themes/` on the PS5.
2. Open Playtendoh, then **Settings > Launcher > Theme**.
3. Choose **Wii U Modern**.
4. To keep the launcher focused on Wii U, open **Settings > Launcher > Sides** and hide every
   system except **Wii U**.

The Wii U library shows four cover tiles per row. Use the D-pad to move between games, Cross to
launch, and Options for a game's existing menu. Search, sorting, filters, favourites, collections,
and Cemu launching remain in place. Other systems keep their existing library layout.

Hiding other sides changes what the launcher shows; it does not remove their emulator files from
the installation. The Wii U games and Cemu setup remain managed by Playtendoh as before.

## Build verification

Every push runs the repository's PC test workflow, including a C++ syntax check of the frontend shell files. This is a compile check, not a complete PS5 package build; an installable ShadowPlus package still requires the PS5 build and packaging steps in the project Makefile.

## Design notes

- Uses the built-in light theme as its base and supported theme tokens from `port/ui/theme.h`.
- The Wii U-only tile shelf reuses the existing cover-art loader, game filtering, focus treatment,
  game menu and launch path; other systems are unchanged.
- Keeps the Wii U's existing bubble motif and does not add a separate launcher home screen.
