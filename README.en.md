# Mineclonia Arabic
### Arabic localization and native Arabic support in Luanti

[العربية](README.md) · [English](README.en.md) · [Releases](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases)

This project combines two pieces for an Arabic Mineclonia experience: a rebuilt Luanti client with native Arabic shaping and bidirectional text layout, and an Arabic translation overlay for the Mineclonia game.

**Do not use the old, unmodified Luanti build for full Arabic support.** Native shaping, BiDi, and RTL are implemented in the rebuilt client itself, not in a script that merely adds Arabic to the language selector.

## Download

The unified stable release contains the rebuilt engine clients and the game translation overlay:

[Mineclonia Arabic — Native Luanti Arabic Support v1.0.0](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.0)

| File | Platform/content |
|---|---|
| luanti-arabic-windows-x64.zip | Native Arabic Luanti client for Windows 64-bit |
| luanti-arabic-linux-x64.tar.gz | Native Arabic Luanti client for Linux 64-bit |
| Mineclonia-Arabic-TR-4ba113d1.zip | Mineclonia Arabic translation overlay |
| SHA256SUMS.txt and sha256 files | Download integrity checks |

All assets are available from the [release page](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.0).

## What is included?

**Native Arabic Luanti client**
- Built from luanti/code on Luanti 5.17.0.
- Uses Raqm with HarfBuzz, FriBidi, and FreeType for Arabic shaping and bidirectional layout.
- Supports mixed Arabic, English, and digits in the same line.
- Includes Noto Sans Arabic and its license.
- Arabic is selectable under Settings then Language because native Arabic support is part of the engine itself.

**Mineclonia translation**
- 163 translation modules.
- 162 runtime ar.tr catalogs.
- One native PO catalog for plural/context-sensitive gettext messages.
- 5,018 translated messages in the pinned source snapshot.
- The project owner reports manually playing and checking Mineclonia in Arabic on a local installation identified as release=39603, using the rebuilt Luanti client.

The translation template snapshot is pinned in SOURCE_VERSION.md at commit 4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da; its source README identifies version 0.123.0. The owner-confirmed test on the installed release=39603 game is manual device validation. A complete Git-level comparison between that local game tree and the pinned translation snapshot has not been recorded. This is not an official Mineclonia release or a Weblate merge.

## Windows installation — step by step

### 1. Install the native Arabic Luanti client

1. Open the [release page](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.0).
2. Download luanti-arabic-windows-x64.zip.
3. Extract the complete archive into a new directory, such as D:\Games\Luanti Arabic.
4. Do not copy luanti.exe alone or mix this package with another Luanti installation. Keep bin, builtin, fonts, locale, and all runtime libraries together.
5. Run bin\luanti.exe.
6. Open Settings, then Language, and select Arabic [ar].
7. Save the setting and restart the client if requested.

### 2. Install Mineclonia

1. Open the Content tab in the client.
2. Find and install Mineclonia, or copy its game directory into the games directory of this Luanti installation.
3. Confirm that the game directory contains game.conf.
4. Close Luanti before installing the translation files.

### 3. Install the translation overlay

1. Download Mineclonia-Arabic-TR-4ba113d1.zip from the release page.
2. Verify its SHA-256 in PowerShell:

   Get-FileHash .\Mineclonia-Arabic-TR-4ba113d1.zip -Algorithm SHA256

   Compare the result with the supplied sha256 file or SHA256SUMS.txt.
3. Open the Mineclonia game directory containing game.conf, not the Luanti installation root.
4. Extract the translation ZIP into that game directory.
5. When prompted to merge the mods directory, choose merge. Do not replace the entire directory, or you may lose existing mods.
6. Start the rebuilt Arabic-capable Luanti client, ensure Arabic is selected, and launch Mineclonia.

**No separate activation script is used.** Do not copy a standalone MO file, patch builtin, or manually edit minetest.conf. Arabic shaping and bidirectional layout are built into the rebuilt client; this ZIP contains the game's translation catalogs.

## Linux installation — step by step

1. Download luanti-arabic-linux-x64.tar.gz from the release page.
2. Extract the archive into a new directory, keeping the entire directory structure.
3. Run bin/luanti from inside the extracted package.
4. Open Settings, then Language, and select Arabic.
5. Install Mineclonia from the Content tab, or copy the game directory into games.
6. Close the client, then extract Mineclonia-Arabic-TR-4ba113d1.zip into the Mineclonia game directory containing game.conf, merging mods.
7. Start the client and test the engine UI and the game.

## Updating or removing the translation

- To install an updated translation ZIP, close Luanti and extract it into the Mineclonia game directory, merging mods.
- ARABIC_TRANSLATION_MANIFEST.json inside the package lists the translation files and source metadata.
- To remove the overlay, remove only this package's ar.tr files and original PO catalog from their mods/*/locale directories. Do not remove Arabic translations supplied by other mods.
- Do not delete the Luanti user-data or worlds directory when removing translation files.

## Validation and building from source

GitHub Actions validates the engine catalogs, gettext formatting, Lua syntax, and C++ test registration; builds the client on Windows and Linux; and runs these suites on both platforms:

- TestArabicTextLayout: 18 tests.
- TestFileSys: 16 tests.

It also builds the Mineclonia translation overlay and round-trip compares generated TR catalogs with their PO source. Quick checks from the repository root:

    python -m pip install polib==1.2.0
    python tools/check_po.py
    python tools/validate_luanti_arabic.py
    python -m pip install luaparser==4.2.0
    python tools/validate_lua_syntax.py
    python tools/validate_arabic_test_source.py

See docs/BUILD_TESTING.md for CMake, vcpkg, build, and packaging details.

## Repository layout

| Path | Contents |
|---|---|
| luanti/code/ | Modified Luanti source used to build the Arabic client |
| mods/ | Mineclonia Arabic PO source catalogs |
| tools/ | PO/Lua validators and the translation-package builder |
| .github/workflows/ | Engine build, translation validation, and unified release |
| docs/ | Architecture, state, roadmap, and release documentation |
| GLOSSARY.md | Shared Arabic terminology |
| SOURCE_VERSION.md | Mineclonia source snapshot used for translation |
| SOURCE_TEMPLATES.md | Translation templates and hashes |

The old luanti/5.17.0/ tree has been removed from the repository. The only engine build source is luanti/code/; no old bundled executable or reference tree is used.

## Licensing and contributing

The repository contains source code, fonts, and resources under several upstream licenses. Review THIRD_PARTY_NOTICES.md and the original license files before redistribution. No single repository-wide license has been added without reviewing every component.

When editing PO catalogs, preserve msgid, placeholders, and plural forms, and follow GLOSSARY.md. Before changing the engine, read AGENTS.md and the relevant docs/ pages, and update documentation with the change.

[Repository](https://github.com/majd7772233-a11y/Mineclonia-Arabic) · [Releases](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases) · [Issues](https://github.com/majd7772233-a11y/Mineclonia-Arabic/issues)
