# Mineclonia Arabic
### Explore Mineclonia in Arabic, with native Arabic support in Luanti

I built **Mineclonia Arabic** to bring a complete Arabic experience to Mineclonia. It goes beyond translating words: Arabic support is integrated into the engine so letters shape and connect correctly, text flows from right to left, and Arabic works naturally alongside English and numbers throughout the interface and the game.

This project brings together engine-level development and a substantial effort to translate and review the game's content. I'm proud of how far it has come, and of having played Mineclonia myself in Arabic on the version I use.

[العربية](README.md) · [English](README.en.md) · [Downloads and releases](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases)

## What makes this project special?

### Arabic support inside the engine

I rebuilt the Luanti client with technologies dedicated to Arabic text processing:

- **Arabic shaping:** letters are rendered in their correct connected forms according to their position in a word.
- **Bidirectional text (BiDi):** Arabic, English, digits, and punctuation can appear together on the same line.
- **Font fallback:** Noto Sans Arabic is included to provide clear coverage for Arabic characters.
- **Text layout and editing:** line layout, height calculations, and mixed-script text handling are improved across interface elements and text fields.

The implementation uses Raqm, HarfBuzz, FriBidi, and FreeType, with dedicated tests for Arabic shaping and text layout.

### Mineclonia translation

I prepared a broad Arabic translation covering the game's content and modules:

- **163 translation modules.**
- **162 runtime catalogs** in ar.tr format, plus a native PO catalog for content that needs plural forms and contexts.
- **5,018 translated messages** in the pinned source-template snapshot.
- Reviewed terminology and names for tools, blocks, and items to keep the Arabic clear and consistent.

I tested the translation myself while playing. That hands-on experience was an important part of reviewing and refining the text.

## Downloads

I prepare releases that bring together the native Arabic Luanti client and the Mineclonia translation package. Platform builds, the translation archive, and SHA-256 checksums are published on the releases page:

**[Open Mineclonia Arabic releases](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases)**

Each release will include:

| File | Contents |
|---|---|
| luanti-arabic-windows-x64.zip | Native Arabic Luanti client for Windows 64-bit |
| luanti-arabic-linux-x64.tar.gz | Native Arabic Luanti client for Linux 64-bit |
| Mineclonia-Arabic-TR-4ba113d1.zip | Arabic translation files for Mineclonia |
| SHA256SUMS.txt and sha256 files | Download integrity verification |

## Windows installation

1. Open the [releases page](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases) and download the Windows package.
2. Extract the complete archive into its own folder, keeping the original file and directory structure.
3. Run bin\luanti.exe.
4. Open Settings, then Language, and choose Arabic [ar].
5. Install Mineclonia from the client's Content tab, or place the game folder inside games.
6. Close the client, download the Mineclonia translation package, and extract it into the game folder containing game.conf.
7. When asked to merge the mods folder, choose merge so your existing add-ons remain available.
8. Reopen Luanti and launch Mineclonia.

## Linux installation

1. Download the Linux package from the [releases page](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases).
2. Extract the complete archive into its own directory.
3. Run bin/luanti.
4. Open Settings, then Language, and choose Arabic.
5. Install Mineclonia from the Content tab, or place the game folder inside games.
6. Extract the translation package into the Mineclonia directory containing game.conf, merging the mods folder.
7. Launch the game and enjoy Mineclonia in Arabic.

## Verify your downloads

After downloading a ZIP package, verify its SHA-256 on Windows with PowerShell:

    Get-FileHash .\Mineclonia-Arabic-TR-4ba113d1.zip -Algorithm SHA256

Compare the resulting value with the supplied sha256 file or SHA256SUMS.txt included with the release.

## Development and contributions

I keep PO files as reviewable translation sources, generate the runtime catalogs from them, and validate the results before publication. The Arabic Luanti client is built on Windows and Linux, with Arabic text-layout and filesystem tests running through GitHub Actions.

For source builds, see the [build and testing guide](docs/BUILD_TESTING.md). Shared Arabic terminology is documented in GLOSSARY.md, and the Mineclonia template snapshot is recorded in SOURCE_VERSION.md.

## Credits and licensing

This project uses open-source technologies and components, and preserves their authors' notices and licenses in the repository and distribution packages. Details are available in THIRD_PARTY_NOTICES.md and the accompanying license files.

---

**Mineclonia Arabic** is a project I continue to refine with care, so that playing in Arabic feels natural and enjoyable—from the first menu to the smallest detail inside the world.

[GitHub repository](https://github.com/majd7772233-a11y/Mineclonia-Arabic) · [Releases](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases) · [Report an issue](https://github.com/majd7772233-a11y/Mineclonia-Arabic/issues)
