# Third-party notices and licensing

This repository combines Mineclonia translation data, a modified Luanti engine source tree, and third-party fonts and assets. **Do not assume that one license applies to every file in this repository.**

## Mineclonia source and translation templates

- Upstream project: https://codeberg.org/mineclonia/mineclonia
- Source mirror used for the current translation snapshot: https://github.com/ZenonSeth/mineclonia-mirror
- Pinned source commit: 4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da
- Upstream legal notice: https://github.com/mineclonia-mirror/mineclonia/blob/main/LEGAL.md

Some Mineclonia components may carry component-specific notices. Retain and review those notices instead of assigning a blanket license to every mod.

The Arabic PO files are translation data derived from upstream Mineclonia message catalogs. This repository does not currently declare a separate root-level license for the authored Arabic translation text. Confirm the relevant rights and intended license with the translation author/upstream project before redistributing the translation as a separately licensed work.

## Luanti engine source and assets

The modified engine source is under luanti/code. Preserve its upstream license and attribution files, especially:
- luanti/code/COPYING.LESSER — source-code license notice (GNU LGPL version 2.1 or later).
- luanti/code/LICENSE.txt — license and attribution inventory for Luanti textures and sounds.
- luanti/code/README.md — project and build information.
- license and attribution files inside luanti/code/lib, luanti/code/irr, and other bundled components.

The engine source license and the media/asset notices are separate. Read the complete source license files before redistributing modified binaries or source bundles.

## Fonts

- Noto Sans Arabic: SIL Open Font License 1.1. Preserve luanti/code/fonts/NotoSansArabic-OFL.txt.
- Arimo and Cousine: the Luanti license inventory identifies these fonts under Apache License 2.0. Keep the attribution and license text supplied by the source distribution.

Do not remove font notices when packaging the engine.

## Project-level license status

No repository-wide LICENSE file is added by this cleanup. The repository includes multiple upstream works and translation content whose license provenance must be resolved before selecting a single license for the combined repository. Add a future root-level license only after the project's original contributions and all included third-party components have been reviewed.

This notice is an inventory aid, not legal advice. The upstream license files remain authoritative.


## Removed legacy Luanti bundle

The old luanti/5.17.0 reference/runtime tree was removed because it did not contain native Arabic shaping and was not the source used for the current rebuilt client. The distributable client is built from luanti/code. Its third-party notices, font licenses, and library licenses remain in the source tree and in the platform packages.
