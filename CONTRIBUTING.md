# Contributing to Mineclonia Arabic

Thank you for taking an interest in the project. Contributions that improve Arabic quality, correctness, accessibility, and build reliability are welcome.

## Before you start

- Read [README.md](README.md) or [README.en.md](README.en.md) to understand the supported release.
- Check [GLOSSARY.md](GLOSSARY.md) before introducing or changing Arabic terminology.
- Review [SOURCE_VERSION.md](SOURCE_VERSION.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) before submitting derived content.
- For larger changes, open an issue first so the intended scope and approach can be discussed.

## Translation contributions

- Treat the Arabic `.po` files under `mods/` as the editable source.
- Do not edit generated `.ar.tr` files or release ZIPs by hand. CI generates runtime catalogs from the PO sources.
- Preserve `msgid`, `msgctxt`, plural forms, placeholders, formatting tokens, and intentional newlines.
- Do not remove or rewrite entries simply because a phrase is difficult to translate; explain the context and propose a consistent wording.
- Keep terminology aligned with `GLOSSARY.md`. Include the source module and a short explanation when a term is ambiguous.
- Do not add content copied from a source whose redistribution rights are unclear. State the origin and license or permission for any new third-party text or assets.

## Engine and build contributions

- The supported release targets are the rebuilt Luanti client for Windows x64 and Linux x64. Android is not part of v1.0.1.
- Keep `luanti/code/` as the only Luanti build source. Do not reintroduce the removed `luanti/5.17.0/` runtime tree or external language activation patches.
- Keep changes scoped and include regression tests for behavior changes.
- Separate static validation, configure, build, unit tests, packaging, and real GUI verification in your report. Do not describe a package or GUI as tested unless evidence exists.

## Pull requests

1. Fork the repository and create a focused branch in your fork.
2. Explain the user-visible behavior and why the change is needed.
3. List the files or translation modules changed and their source provenance.
4. Report the exact checks run and their results. Include Windows/Linux results separately where applicable.
5. Include screenshots or logs for visual and GUI changes, with private data removed.
6. Confirm that license notices and existing user data are preserved.

The maintainers review contributions before merging into `main`. The release workflow publishes a stable release from `main` only after the required validation, Windows/Linux build and package jobs, and translation packaging succeed.

## Licensing and contribution provenance

The repository contains upstream engine/game material, translation data, fonts, and other components with different license terms. There is no blanket root-level license for the combined repository. By submitting a contribution, identify its author, source, and applicable license or permission. Do not assume that a license for one directory applies to the entire repository. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
