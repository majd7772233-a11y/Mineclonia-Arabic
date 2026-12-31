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


## Client-package licensing inventory — v1.0.1

The post-publication audit found that the v1.0.0 Windows and Linux archives omitted the main Luanti license/attribution files and the installed vcpkg port notices. The v1.0.0 assets remain unchanged; the omission was corrected in the separately published [v1.0.1 release](https://github.com/majd7772233-a11y/Mineclonia-Arabic/releases/tag/mineclonia-arabic-native-v1.0.1).

Both v1.0.1 client archives now carry:
- `doc/COPYING.LESSER` and `doc/LICENSE.txt`.
- `doc/THIRD_PARTY_NOTICES.md`.
- The bundled Irrlicht, lstrpack, and Lua notices under `doc/third-party/`.
- vcpkg copyright/license notices under `doc/third-party/vcpkg/<port>/`.
- `doc/third-party/vcpkg/MANIFEST.json`, recording the source paths, byte sizes, and SHA-256 digest for each copied notice.
- The existing font-license files under `fonts/`.

The collector reads vcpkg's installed file manifests rather than guessing package names from generated `share/` directories. It distinguishes packages with redistributable payload from metadata-only records, rejects unsafe paths, and fails packaging if a payload-bearing package lacks a notice or if any required Arabic-shaping dependency notice is absent.

Run #135 ([workflow](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/52935297620), source commit `ff9f47b47453e6b69b3d6ffefe7f577c27bb3e97`) passed the packaging gates on both platforms:
- Linux x64: notices copied for 38 of 40 installed package records. The remaining records are metadata-only packages without redistributable payload and are recorded separately in the manifest; the strict missing-notice check passed.
- Windows x64: notices copied for all 29 of 29 installed package records.
- Both jobs verified the Luanti notice files, bundled component notices, Noto Sans Arabic font/license, and the required Arabic shaping dependencies before uploading their packages.

This closes the known client-archive notice omission for v1.0.1. It does **not** create a repository-wide license or decide a separate license for the authored Arabic PO translation. The repository still combines works with different terms; retain upstream notices and complete a rights review before assigning a blanket license or relicensing derived content.

## vcpkg package inventory source

The v1.0.1 packaging collector enumerates installed ports from the vcpkg installed file manifests under `vcpkg/info/*_<triplet>.list`. It copies only copyright/license files listed as belonging to each installed package, rather than treating every generated subdirectory under `share/` as a package. This keeps CMake package-config and pkg-config metadata directories out of the licensing inventory while retaining a strict missing-notice check for every installed port.


## vcpkg installed-file manifest path handling

vcpkg package file lists may record paths with the triplet as their first component (for example, `x64-linux/share/harfbuzz/copyright`). The packager strips that leading triplet component before resolving the file under the triplet-specific installed directory, and also accepts paths already relative to that directory. It never treats generated CMake/pkg-config folders as package identities.


## Empty vcpkg packages on systems with built-in dependencies

Some vcpkg ports intentionally become empty packages on a particular platform when the required library is supplied by the host system. If the installed file manifest contains only share metadata (for example usage instructions or a CMake wrapper) and no redistributable payload, the notice collector records the package under metadata_only_packages_without_payload. Any package manifest containing actual payload outside share remains subject to the strict copyright/license requirement.
