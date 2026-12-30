# Mineclonia Arabic — Arabic localization and native Luanti support

[العربية](README.md) | [English](README.en.md)

An independent project combining **Arabic localization for Mineclonia** with **native Arabic text support in Luanti 5.17.0**. It includes PO translation catalogs, package-building tools, and a modified Luanti engine for Arabic shaping and bidirectional mixed-script text.

> **Important:** This is an unofficial community project, not an upstream or endorsed release of Mineclonia or Luanti. CI success does not replace visual testing on real devices.

## Project tracks

| Track | Purpose | Status |
|---|---|---|
| Mineclonia translation | Arabic game catalogs and generated TR/PO installation overlay | v7 is a pre-release; in-game testing and target-version matching remain open |
| Arabic-capable Luanti engine | Native shaping, bidirectional layout, mixed-script rendering, and engine UI support | Latest recorded CI, Run #119, passed on Windows and Linux; final visual acceptance remains open |

These are separate packages. Installing the game translation does not install the modified engine, and installing the engine does not automatically install Mineclonia or its translation.

## Downloads

### Mineclonia Arabic translation v7
- [Release page](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-source-4ba113d1-language-code-bridge-v7)
- [Direct ZIP download](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-source-4ba113d1-language-code-bridge-v7/Mineclonia-Arabic-TR-4ba113d1.zip)
- [SHA-256 file](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-source-4ba113d1-language-code-bridge-v7/Mineclonia-Arabic-TR-4ba113d1.zip.sha256)

Recorded package SHA-256:
e851c3055a6dd54e4adc600e3de1c4e769399fba87c8f22d7bf99f8da8c44c94

The package was built from Mineclonia source snapshot commit:
4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da
The README at that snapshot identifies version 0.123.0. The locally reported game tree release=39603 has not been independently matched to that snapshot.

### Modified Luanti client
The latest recorded engine build is [Run #119](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43428203852):

- [Windows x64 Artifact — 14039541061](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43428203852/artifacts/14039541061)
- [Linux x64 Artifact — 14037439127](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43428203852/artifacts/14037439127)

These are GitHub Actions Artifacts, not permanent GitHub Releases. Availability is subject to GitHub's artifact-retention policy.

## Installation A: Mineclonia Arabic translation

This installs the game's Arabic catalogs. It does not install the modified Luanti client and does not provide full Arabic shaping by itself.

### Requirements
1. Luanti 5.10.0 or newer; the included helper is prepared for Luanti 5.17.0.
2. Mineclonia installed as a game.
3. Windows to run the supplied activation helper.
4. Luanti fully closed before modifying files.

### Step-by-step
1. Download the v7 ZIP.
2. Verify its SHA-256 in PowerShell:

   Get-FileHash .\Mineclonia-Arabic-TR-4ba113d1.zip -Algorithm SHA256

   Compare the result with the published hash above or the supplied SHA-256 file.
3. Open the Mineclonia game directory containing game.conf. Do not select the Luanti installation directory here.
4. Extract **all ZIP contents** into that Mineclonia directory.
5. When prompted to merge the mods directory, choose merge. Do not replace the complete mods directory; add the Arabic locale files while preserving existing game content and mods.
6. Keep these files beside the mods directory: ENABLE_ARABIC_LANGUAGE.bat, ENABLE_ARABIC_LANGUAGE.ps1, the luanti-locale directory, INSTALL_ARABIC.txt, and ARABIC_TRANSLATION_MANIFEST.json.
7. Run ENABLE_ARABIC_LANGUAGE.bat.
8. Select the Luanti installation root containing bin and builtin. Do not select the Mineclonia directory. The helper may also resolve the root if you select bin or builtin directly.
9. Windows may request administrator permission if the installation is protected.
10. When the helper reports success, close it and restart Luanti. It sets the Arabic language preference, adds Arabic to the language selector, and installs the language-code bridge so the client announces ar to the game server.
11. Open Mineclonia and test menus, items, and in-game descriptions.

### Backups and removal
The activation helper creates backups before replacing existing files, under:

%LOCALAPPDATA%\Mineclonia-Arabic\LuantiBackups

Each timestamped directory contains backup-manifest.json.

To remove the translation:
1. Close Luanti.
2. Use ARABIC_TRANSLATION_MANIFEST.json to identify the files installed by this package.
3. Remove only this package's translation files from the relevant mods/*/locale directories. Do not remove Arabic catalogs belonging to other games or mods.
4. Restore Luanti files from LuantiBackups according to backup-manifest.json.
5. There is no complete automatic uninstaller yet. Manual restoration from the recorded backups is the safe procedure.

## Installation B: Luanti client with native Arabic support

This installs the modified Luanti engine. Install Mineclonia as a separate game after launching the client.

### Windows
1. Open [Run #119](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43428203852) and download Artifact 14039541061.
2. Extract the outer Artifact archive. It contains luanti-arabic-windows-x64.zip.
3. Extract the inner ZIP completely into a new, empty directory, preferably outside your existing Luanti installation.
4. Do not copy only luanti.exe or mix the package with another installation. Keep the DLLs, builtin files, fonts, and resources together.
5. Run bin\luanti.exe.
6. Open Settings, then Language, and select Arabic.
7. Install Mineclonia from the Content tab, or put the correct game directory under the package's games directory and reopen the game list.
8. Create a test world and check menus, inventory, short labels, and lines mixing Arabic, English, and digits.
9. On first launch, the package may migrate the existing user profile from %APPDATA%\Minetest to a Minetest directory beside the package files. The migration leaves the old AppData source unchanged.
10. If the portable Minetest directory already exists, startup does not automatically merge AppData over it. Do not delete the old profile until your worlds and settings are confirmed in the new directory.

### Linux
1. Download Artifact 14037439127 from the Run #119 page.
2. Extract the outer Artifact archive, then extract luanti-arabic-linux-x64.tar.gz inside it.
3. Keep the complete directory structure, including bin, share, resources, and required libraries.
4. Run bin/luanti from the extracted package directory.
5. Select Arabic under Settings, then Language, and install Mineclonia from the Content tab.
6. Create a world and test Arabic and mixed-script rendering. Do not copy the executable alone into a different installation.

### Verification status
Run #119 passed Windows and Linux builds, TestArabicTextLayout (18/18), and TestFileSys (16/16). The Windows package smoke test and synthetic user-profile migration checks also passed in CI.

These results do not replace real-device visual testing. Recheck short labels, inventory elements, small text, progress/loading messages, and lines mixing Arabic, English, and digits. Final GUI acceptance remains open.

## Using both tracks together
1. Install the modified Luanti client for your operating system.
2. Install Mineclonia as a game.
3. Apply the Mineclonia Arabic translation package to the game directory and run its activation helper.
4. Test the game translation separately from the engine menus.

Translation v7 remains a pre-release. Its runtime in a real client and its exact match to the local game tree have not been confirmed. Keep a copy of the game directory before installing it.

## Validation and building from source

From the repository root, with Python 3.12:

    python -m pip install polib==1.2.0
    python tools/check_po.py
    python tools/validate_luanti_arabic.py
    python -m pip install luaparser==4.2.0
    python tools/validate_lua_syntax.py
    python tools/validate_arabic_test_source.py

See [docs/BUILD_TESTING.md](docs/BUILD_TESTING.md) for CMake, vcpkg, build, test, and packaging instructions.

## Repository map

| Path | Contents |
|---|---|
| mods/ | Mineclonia Arabic PO source catalogs |
| tools/ | Validators, converters, activation scripts, and tests |
| luanti/code/ | Modified Luanti source |
| luanti/5.17.0/ | Reference/test tree; its EXE is not proof of a build from current HEAD |
| luanti/mineclonia-en/ | English reference templates |
| docs/ | Project state, architecture, roadmap, build, and handoff notes |
| .github/workflows/ | Translation validation and engine builds |
| GLOSSARY.md | Shared Arabic terminology |
| SOURCE_VERSION.md | Mineclonia source snapshot |
| SOURCE_TEMPLATES.md | Source templates and blob hashes |

## Known limitations
- Mineclonia translation v7 is a pre-release, not an upstream release or Weblate merge.
- The translation snapshot has not been proven identical to the local game tree reported as release=39603.
- The translation package has not been confirmed in a running game client.
- The latest engine CI found in this branch is Run #119, dated November 13, 2026. It verifies the recorded checks, not final GUI acceptance on every device.
- The bundled luanti/5.17.0 tree is not a substitute for an Artifact built from current HEAD.
- Do not remove fonts, MO/TR catalogs, or DLL/EXE files merely because of their extensions; some are required or intentional reference assets.

## Licensing and contributing
This repository contains upstream components under different licenses. No single license automatically covers every file. Review [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and the original license files before redistribution.

When contributing:
- Open an Issue with reproduction steps, Luanti version, and operating system.
- Preserve msgid, placeholders, and plural forms when editing PO files; follow GLOSSARY.md.
- Before modifying the engine, read AGENTS.md and the relevant documentation, and update documentation with the change.

[Repository](https://github.com/majd7772233-a11y/Mineclonia-Arabic) · [Issues](https://github.com/majd7772233-a11y/Mineclonia-Arabic/issues) · [Releases](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases)
