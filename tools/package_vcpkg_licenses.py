#!/usr/bin/env python3
"""Collect the vcpkg copyright notices needed by the installed client package."""
from __future__ import annotations
import argparse
import hashlib
import json
import shutil
from pathlib import Path
from typing import Iterable

NOTICE_NAMES = ("copyright", "copyright.txt", "license", "license.txt", "copying", "copying.txt", "notice", "notice.txt")
DEFAULT_REQUIRED_PORTS = ("libraqm", "harfbuzz", "fribidi", "freetype")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def find_notice(port_dir: Path) -> Path | None:
    entries = {item.name.lower(): item for item in port_dir.iterdir()}
    for name in NOTICE_NAMES:
        candidate = entries.get(name)
        if candidate is not None and (candidate.is_file() or candidate.is_dir()):
            return candidate
    return None


def file_records(root: Path, port_name: str, notice_name: str) -> list[dict[str, object]]:
    source = root / port_name / notice_name
    files = [source] if source.is_file() else sorted(p for p in source.rglob("*") if p.is_file())
    return [
        {"path": path.relative_to(root).as_posix(), "bytes": path.stat().st_size, "sha256": sha256_file(path)}
        for path in files
    ]


def collect_licenses(
    installed_dir: Path,
    output_dir: Path,
    triplet: str,
    required_ports: Iterable[str] = DEFAULT_REQUIRED_PORTS,
    fail_on_missing: bool = True,
) -> dict[str, object]:
    share_dir = installed_dir.resolve() / "share"
    if not share_dir.is_dir():
        raise FileNotFoundError(f"vcpkg share directory was not found: {share_dir}")
    port_dirs = sorted(p for p in share_dir.iterdir() if p.is_dir())
    if not port_dirs:
        raise RuntimeError(f"no installed vcpkg ports were found under: {share_dir}")

    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    copied_ports: list[str] = []
    missing_ports: list[str] = []
    records: list[dict[str, object]] = []
    for port_dir in port_dirs:
        notice = find_notice(port_dir)
        if notice is None:
            missing_ports.append(port_dir.name)
            continue
        destination = output_dir / port_dir.name
        destination.mkdir(parents=True, exist_ok=True)
        target = destination / notice.name
        if notice.is_dir():
            shutil.copytree(notice, target)
        else:
            shutil.copy2(notice, target)
        copied_ports.append(port_dir.name)
        records.extend(file_records(output_dir, port_dir.name, notice.name))

    required_ports = tuple(required_ports)
    required_missing = sorted(set(required_ports) - set(copied_ports))
    manifest: dict[str, object] = {
        "schema_version": 1,
        "triplet": triplet,
        "source": f"vcpkg_installed/{triplet}/share/<port>/<copyright-or-license-file>",
        "installed_port_directories": len(port_dirs),
        "ports_with_notices": len(copied_ports),
        "copied_ports": copied_ports,
        "missing_notice_ports": missing_ports,
        "required_ports": sorted(set(required_ports)),
        "missing_required_ports": required_missing,
        "files": records,
    }
    (output_dir / "MANIFEST.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    readme = (
        "vcpkg third-party notices\n"
        "=========================\n\n"
        f"Triplet: {triplet}\n"
        f"Installed port folders: {len(port_dirs)}\n"
        f"Ports with copied notices: {len(copied_ports)}\n\n"
        "Each port directory contains the copyright/license notice shipped by the same "
        "vcpkg installation that supplied the client build. Preserve this directory "
        "when redistributing the client. MANIFEST.json records every copied file and "
        "its SHA-256 digest.\n\n"
        f"Missing notice files: {', '.join(missing_ports) if missing_ports else 'none'}.\n"
    )
    (output_dir / "README.md").write_text(readme, encoding="utf-8")

    if required_missing:
        raise RuntimeError("required vcpkg notice(s) missing for: " + ", ".join(required_missing))
    if fail_on_missing and missing_ports:
        raise RuntimeError(
            "vcpkg ports without a distributable copyright/license notice: "
            + ", ".join(missing_ports)
        )
    if not records:
        raise RuntimeError("no vcpkg copyright/license files were copied")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description="Copy installed vcpkg port notices into a client package.")
    parser.add_argument("--installed-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--triplet", required=True)
    parser.add_argument("--required-port", action="append", default=[])
    parser.add_argument("--fail-on-missing", action="store_true")
    args = parser.parse_args()
    required = args.required_port or list(DEFAULT_REQUIRED_PORTS)
    result = collect_licenses(
        args.installed_dir, args.output, args.triplet, required_ports=required,
        fail_on_missing=args.fail_on_missing,
    )
    print(f"Packaged {result['ports_with_notices']} vcpkg license notices for {args.triplet}.")
    print(f"Notice manifest: {args.output / 'MANIFEST.json'}")


if __name__ == "__main__":
    main()
