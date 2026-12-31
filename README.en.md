# Mineclonia Arabic
### Explore Mineclonia in Arabic, with native Arabic support in Luanti

I built **Mineclonia Arabic** to bring a complete Arabic experience to Mineclonia. It goes beyond translating words: Arabic support is integrated into the Luanti engine so letters shape and connect correctly, text flows from right to left, and Arabic works naturally alongside English and digits throughout the interface and game.

The project combines engine-level development with a substantial translation and review effort. I'm proud of how far it has come, and of having played Mineclonia in Arabic on the version I use.

[العربية](README.md) · [English](README.en.md) · [Stable release v1.0.1](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.1)

## What makes this project special?

### Native Arabic support in the engine

The rebuilt Luanti client includes technologies dedicated to Arabic text processing:

- **Arabic shaping:** letters render in their correct connected forms according to their position in a word.
- **Bidirectional text (BiDi):** Arabic, English, digits, and punctuation can appear together on the same line.
- **Font fallback:** Noto Sans Arabic is included for clear Arabic glyph coverage.
- **Text layout and editing:** line baselines, line height, and mixed-script text handling are improved across interface elements and text fields.

The implementation uses Raqm, HarfBuzz, FriBidi, and FreeType, with dedicated Arabic shaping and layout regression tests.

### Mineclonia translation

The Arabic translation covers the game's modules and content:

- **163 translation modules.**
- **162 runtime catalogs** in `.ar.tr` format, plus one native PO catalog for plural forms and contexts.
- **5,018 translated messages** in the pinned source-template snapshot.
- Reviewed terminology for tools, blocks, and items to keep the Arabic clear and consistent.

I tested the translation myself while playing. That hands-on experience was an important part of reviewing and refining the text.

## Downloads — stable release v1.0.1

The stable release is available now. Download the client for your operating system and the Mineclonia translation package:

| File | Download |
|---|---|
| Windows x64 client | [luanti-arabic-windows-x64.zip](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/luanti-arabic-windows-x64.zip) |
| Linux x64 client | [luanti-arabic-linux-x64.tar.gz](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/luanti-arabic-linux-x64.tar.gz) |
| Mineclonia Arabic translation | [Mineclonia-Arabic-TR-4ba113d1.zip](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/Mineclonia-Arabic-TR-4ba113d1.zip) |
| Checksums | [SHA256SUMS.txt](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/SHA256SUMS.txt) |

[View the release page and all assets](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.1)

**Platforms in v1.0.1:** Windows x64 and Linux x64. This release does not include an Android package. Both client archives now include Luanti and bundled-component notices, plus the collected vcpkg notices and their SHA-256 manifest.

## Windows installation

1. Download the [Windows x64 package](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/luanti-arabic-windows-x64.zip) and extract the complete archive into its own folder.
2. Run `bin\\luanti.exe` from the extracted folder.
3. Open Settings, then Language, and choose Arabic `[ar]`.
4. Install Mineclonia from the Content tab, or place the game folder inside `games`.
5. Close Luanti completely.
6. Download the [Mineclonia translation package](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/Mineclonia-Arabic-TR-4ba113d1.zip) and extract it into the game folder containing `game.conf`.
7. When asked to merge the `mods` folder, choose merge. Do not replace the entire game folder.
8. Reopen the Arabic Luanti client and launch Mineclonia.

## Linux installation

1. Download the [Linux x64 package](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/luanti-arabic-linux-x64.tar.gz) and extract the complete archive into its own directory.
2. Run `bin/luanti`.
3. Open Settings, then Language, and choose Arabic.
4. Install Mineclonia from the Content tab, or place the game folder inside `games`.
5. Close Luanti and extract the [translation package](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/download/mineclonia-arabic-native-v1.0.1/Mineclonia-Arabic-TR-4ba113d1.zip) into the Mineclonia directory containing `game.conf`, merging the `mods` folder.
6. Reopen the client and launch the game.

## Verify your downloads

Download `SHA256SUMS.txt` into the same directory as the three release archives.

On Linux:

```bash
sha256sum -c SHA256SUMS.txt
```

On Windows PowerShell:

```powershell
Get-Content ./SHA256SUMS.txt | ForEach-Object {
    $parts = $_ -split '\s+', 2
    $expected = $parts[0].ToLowerInvariant()
    $file = $parts[1].TrimStart('*')
    $actual = (Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $expected) { throw "SHA-256 mismatch: $file" }
    Write-Host "OK $file"
}
```

All three archives must be present in that directory before running the check.

## Translation source and compatibility

The package is generated from the Arabic PO files against the pinned Mineclonia source snapshot at commit `4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da`; that snapshot's README reports version `0.123.0`. The project owner confirmed manual in-game testing on an installed Mineclonia copy reporting `release=39603`. A complete Git-tree comparison between that local installation and the pinned snapshot has not been recorded; see `ARABIC_TRANSLATION_MANIFEST.json` inside the translation archive for the precise scope.

## Development and contributions

PO files are the reviewable translation source; runtime catalogs are generated and validated in CI. Do not edit generated TR files by hand. See [CONTRIBUTING.md](CONTRIBUTING.md), the [Arabic glossary](GLOSSARY.md), and the [build and testing guide](docs/BUILD_TESTING.md).

## Credits and licensing

Third-party notices and license files are preserved in the repository and distribution packages. No single license is assumed to cover every file; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and the included notices. This is an unofficial community distribution, not a Mojang-endorsed release or a replacement for the original Mineclonia project.

---

**Mineclonia Arabic** is a project I continue to refine with care, so that playing in Arabic feels natural and enjoyable—from the first menu to the smallest detail inside the world.

[GitHub repository](https://github.com/majd7772233-a11y/Mineclonia-Arabic) · [Stable release](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.1) · [Report an issue](https://github.com/majd7772233-a11y/Mineclonia-Arabic/issues) · [Security policy](SECURITY.md)
