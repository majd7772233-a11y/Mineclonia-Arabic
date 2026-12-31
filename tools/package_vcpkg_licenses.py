#!/usr/bin/env python3
"""Collect vcpkg copyright notices from the installed package file manifests."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from pathlib import Path, PurePosixPath
from typing import Iterable

DEFAULT_REQUIRED_PORTS = ("libraqm", "harfbuzz", "fribidi", "freetype")
NOTICE_BASE_NAMES = ("copyright", "license", "licence", "copying", "notice")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def is_notice_name(name: str) -> bool:
    lowered = name.casefold()
    return any(lowered == base or lowered.startswith(base + ".") for base in NOTICE_BASE_NAMES)


def read_package_manifests(info_dir: Path, triplet: str) -> dict[str, list[str]]:
    suffix = f"_{triplet}.list"
    manifests = sorted(info_dir.glob(f"*_{triplet}.list"))
    if not manifests:
        raise RuntimeError(
            f"no vcpkg installed-package file manifests matching '*_{triplet}.list' "
            f"were found under {info_dir}"
        )

    packages: dict[str, list[str]] = {}
    for manifest_path in manifests:
        stem = manifest_path.name[:-len(suffix)]
        package_name, separator, version = stem.partition("_")
        if not separator or not package_name or not version:
            raise RuntimeError(f"unrecognized vcpkg package manifest name: {manifest_path.name}")

        package_paths = packages.setdefault(package_name, [])
        for raw_line in manifest_path.read_text(encoding="utf-8", errors="replace").splitlines():
            entry = raw_line.strip().replace("\\", "/")
            if not entry:
                continue
            path = PurePosixPath(entry)
            if path.is_absolute() or ".." in path.parts:
                raise RuntimeError(
                    f"unsafe path in vcpkg manifest {manifest_path.name}: {entry}"
                )
            # vcpkg info/*.list entries are rooted at the installed tree and
            # commonly include the triplet directory as their first component
            # (for example: x64-linux/share/harfbuzz/copyright). Also accept
            # older/unprefixed entries that start directly at share/.
            parts = path.parts
            if parts and parts[0].casefold() == triplet.casefold():
                parts = parts[1:]
            if not parts:
                continue
            normalized = PurePosixPath(*parts)
            package_paths.append(normalized.as_posix())

    return packages


def is_distributable_payload_path(path: PurePosixPath) -> bool:
    """Return whether a package file is payload rather than share metadata."""
    parts = path.parts
    if not parts:
        return False
    if parts[0] == "share":
        return False
    if len(parts) >= 2 and parts[0] == "debug" and parts[1] == "share":
        return False
    if parts[0] == "vcpkg":
        return False
    return True


def copy_package_notices(
    installed_dir: Path,
    info_dir: Path,
    output_dir: Path,
    triplet: str,
    required_ports: Iterable[str] = DEFAULT_REQUIRED_PORTS,
    fail_on_missing: bool = True,
) -> dict[str, object]:
    installed_dir = installed_dir.resolve()
    share_dir = installed_dir / "share"
    if not share_dir.is_dir():
        raise FileNotFoundError(f"vcpkg share directory was not found: {share_dir}")
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    packages = read_package_manifests(info_dir, triplet)
    copied_packages: list[str] = []
    missing_packages: list[str] = []
    metadata_only_packages: list[str] = []
    file_records: list[dict[str, object]] = []

    for package_name, package_paths in sorted(packages.items()):
        notice_paths: list[PurePosixPath] = []
        has_distributable_payload = any(
            is_distributable_payload_path(PurePosixPath(entry))
            for entry in set(package_paths)
        )
        for entry in sorted(set(package_paths)):
            path = PurePosixPath(entry)
            if len(path.parts) < 3 or path.parts[0] != "share":
                continue
            if not is_notice_name(path.name):
                continue
            source_path = installed_dir.joinpath(*path.parts)
            if source_path.is_file():
                notice_paths.append(path)

        if not notice_paths:
            if has_distributable_payload:
                missing_packages.append(package_name)
            else:
                # Empty vcpkg ports may install only CMake/pkg-config/usage
                # metadata when the target system already provides the library.
                metadata_only_packages.append(package_name)
            continue

        copied_any = False
        for relative in notice_paths:
            source_path = installed_dir.joinpath(*relative.parts)
            relative_under_share = PurePosixPath(*relative.parts[1:])
            # Most ports store notices under share/<port>/copyright.
            # The package name is already the output directory, so remove
            # that duplicate component. Preserve helper paths such as
            # share/intl/copyright for gettext-libintl.
            if (
                len(relative_under_share.parts) > 1
                and relative_under_share.parts[0].casefold() == package_name.casefold()
            ):
                relative_under_share = PurePosixPath(*relative_under_share.parts[1:])
            target_path = output_dir / package_name / Path(*relative_under_share.parts)
            target_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_path, target_path)
            copied_any = True
            file_records.append({
                "package": package_name,
                "source_path": relative.as_posix(),
                "path": target_path.relative_to(output_dir).as_posix(),
                "bytes": target_path.stat().st_size,
                "sha256": sha256_file(target_path),
            })
        if copied_any:
            copied_packages.append(package_name)

    required_ports = tuple(sorted(set(required_ports)))
    required_missing = sorted(set(required_ports) - set(copied_packages))
    manifest: dict[str, object] = {
        "schema_version": 2,
        "triplet": triplet,
        "source": f"vcpkg_installed/vcpkg/info/*_{triplet}.list (triplet-prefixed or share-relative paths) + vcpkg_installed/{triplet}/share",
        "installed_package_count": len(packages),
        "packages_with_notices": len(copied_packages),
        "copied_packages": copied_packages,
        "metadata_only_packages_without_payload": sorted(metadata_only_packages),
        "packages_missing_notices": sorted(missing_packages),
        "required_ports": list(required_ports),
        "missing_required_ports": required_missing,
        "files": file_records,
    }
    (output_dir / "MANIFEST.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    readme = (
        "vcpkg third-party notices\n"
        "=========================\n\n"
        f"Triplet: {triplet}\n"
        f"Installed packages: {len(packages)}\n"
        f"Packages with copied notices: {len(copied_packages)}\n"
        f"Metadata-only packages (no redistributable payload): {len(metadata_only_packages)}\n\n"
        "The package list comes from vcpkg's installed file manifests. Only files "
        "actually owned by an installed package are considered; generated CMake "
        "and pkg-config metadata folders under share/ are not treated as packages. "
        "Packages containing only share metadata and no payload are recorded separately "
        "as metadata-only. The manifest records each copied notice and its SHA-256 digest.\n\n"
        f"Packages without a notice despite containing payload: {', '.join(sorted(missing_packages)) if missing_packages else 'none'}.\n"
    )
    (output_dir / "README.md").write_text(readme, encoding="utf-8")

    # Report every installed package without a notice before checking the
    # required subset. This keeps the strict inventory failure actionable.
    if fail_on_missing and missing_packages:
        raise RuntimeError(
            "vcpkg packages containing payload without a distributable copyright/license notice: "
            + ", ".join(sorted(missing_packages))
        )
    if required_missing:
        raise RuntimeError(
            "required vcpkg notice(s) missing for: " + ", ".join(required_missing)
        )
    if not file_records:
        raise RuntimeError("no vcpkg copyright/license files were copied")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Copy copyright/license notices for every installed vcpkg package."
    )
    parser.add_argument("--installed-dir", required=True, type=Path)
    parser.add_argument("--info-dir", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--triplet", required=True)
    parser.add_argument("--required-port", action="append", default=[])
    parser.add_argument("--fail-on-missing", action="store_true")
    args = parser.parse_args()
    info_dir = args.info_dir or (args.installed_dir.resolve().parent / "vcpkg" / "info")
    required = args.required_port or list(DEFAULT_REQUIRED_PORTS)
    result = copy_package_notices(
        args.installed_dir,
        info_dir,
        args.output,
        args.triplet,
        required_ports=required,
        fail_on_missing=args.fail_on_missing,
    )
    print(
        f"Packaged copyright/license notices for {result['packages_with_notices']} "
        f"of {result['installed_package_count']} installed {args.triplet} packages."
    )
    print(f"Notice manifest: {args.output / 'MANIFEST.json'}")


if __name__ == "__main__":
    main()
