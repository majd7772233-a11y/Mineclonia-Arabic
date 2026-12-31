# Third-party notices and licensing

This repository combines a modified Luanti engine, Mineclonia-derived translation data, fonts, libraries, and other upstream material. **No single license is assumed to cover every file in this repository.**

## Mineclonia source and translation data

- Upstream project: https://codeberg.org/mineclonia/mineclonia
- Source mirror used for the published translation snapshot: https://github.com/ZenonSeth/mineclonia-mirror
- Pinned source commit: `4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da`
- Upstream legal notice: https://github.com/ZenonSeth/mineclonia-mirror/blob/4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da/LEGAL.md

The pinned upstream legal notice identifies the Mineclonia source code as GPL-3.0-or-later and explains that individual mods may carry different notices. It also distinguishes source-code licensing from texture, sound, and other media licensing. Review the notice and the relevant mod directory before reusing a particular file.

The Arabic PO catalogs are translation data derived from upstream Mineclonia message catalogs. The release manifest identifies the source snapshot and the exact package contents. This repository does not currently publish a separate root-level license for the authored Arabic translation text, and this file does not assign a new license to it. Do not infer that the license of one mod, the engine, or an asset applies to all translation files. Any separate reuse or relicensing of the PO work should be based on the relevant upstream terms and a clear rights review.

The published translation archive contains 162 generated `.ar.tr` runtime catalogs and one native PO catalog for plural/context-sensitive messages. The PO files under `mods/` are the reviewable source; generated TR files are distribution output.

## Luanti engine source and assets

The modified engine source is under `luanti/code`. Preserve its upstream license and attribution files, especially:
- `luanti/code/COPYING.LESSER` — Luanti source-code license notice (GNU LGPL 2.1 or later).
- `luanti/code/LICENSE.txt` — Luanti media and attribution inventory.
- `luanti/code/README.md` — project and build information.
- License and attribution files in `luanti/code/lib`, `luanti/code/irr`, and other bundled components.

The engine source license and media/asset notices are separate. Keep all notices needed by redistributed source and binary packages. This summary does not replace the complete upstream license texts.

## Fonts

- Noto Sans Arabic: SIL Open Font License 1.1. Preserve `luanti/code/fonts/NotoSansArabic-OFL.txt`.
- Arimo and Cousine: the Luanti license inventory identifies these fonts under Apache License 2.0. Keep the attribution and license text supplied by the source distribution.

Do not remove font notices when packaging the engine.

## Project-level license status

There is no repository-wide `LICENSE` file at this time. That is deliberate: the repository contains multiple upstream works, generated translation data, original project changes, and assets with different licensing terms. A single root license must not be added until file provenance and redistribution rights have been reviewed and the intended terms for original contributions have been chosen.

For contributions, state the author, origin, and applicable license or permission. See [CONTRIBUTING.md](CONTRIBUTING.md). This inventory is not legal advice; upstream license files and notices remain authoritative.

## Removed legacy Luanti bundle

The old `luanti/5.17.0/` reference/runtime tree is no longer part of the project. The distributable client is built from `luanti/code/`; its third-party notices, font licenses, and library licenses remain in the source tree and platform packages.


## Client-package licensing inventory

A post-publication audit of v1.0.0's Windows and Linux archives found that the font notices were present but the package omitted the main Luanti COPYING.LESSER and LICENSE.txt files, as well as the installed vcpkg port copyright notices. This is a packaging omission; it does not alter the source repository's existing license files.

The v1.0.1 packaging workflow is being corrected to include:
- doc/COPYING.LESSER and doc/LICENSE.txt.
- doc/THIRD_PARTY_NOTICES.md.
- The bundled Irrlicht, lstrpack, and Lua notices under doc/third-party/.
- The copyright notice from every installed vcpkg port under doc/third-party/vcpkg/<port>/copyright, plus a SHA-256 manifest.

The build fails if an installed vcpkg port has no recognizable notice or if an Arabic shaping dependency (Raqm, HarfBuzz, FriBidi, or FreeType) is missing its notice. The font license files continue to ship under fonts/.

Until v1.0.1 passes both platform packaging gates, do not claim that the v1.0.0 client archives contain the complete licensing inventory. No repository-wide license is created: each upstream file retains its own terms.


## vcpkg package inventory source

The v1.0.1 packaging collector enumerates installed ports from the vcpkg installed file manifests under `vcpkg/info/*_<triplet>.list`. It copies only copyright/license files listed as belonging to each installed package, rather than treating every generated subdirectory under `share/` as a package. This keeps CMake package-config and pkg-config metadata directories out of the licensing inventory while retaining a strict missing-notice check for every installed port.


## vcpkg installed-file manifest path handling

vcpkg package file lists may record paths with the triplet as their first component (for example, `x64-linux/share/harfbuzz/copyright`). The packager strips that leading triplet component before resolving the file under the triplet-specific installed directory, and also accepts paths already relative to that directory. It never treats generated CMake/pkg-config folders as package identities.


## Empty vcpkg packages on systems with built-in dependencies

Some vcpkg ports intentionally become empty packages on a particular platform when the required library is supplied by the host system. If the installed file manifest contains only share metadata (for example usage instructions or a CMake wrapper) and no redistributable payload, the notice collector records the package under metadata_only_packages_without_payload. Any package manifest containing actual payload outside share remains subject to the strict copyright/license requirement.
