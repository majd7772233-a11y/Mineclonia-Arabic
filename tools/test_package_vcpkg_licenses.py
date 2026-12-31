from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from package_vcpkg_licenses import copy_package_notices


class PackageVcpkgLicensesTests(unittest.TestCase):
    def write_package(
        self, installed: Path, info: Path, triplet: str, package: str,
        files: dict[str, str],
        prefix_triplet: bool = True,
    ) -> None:
        entries = []
        for relative, content in files.items():
            target = installed / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            entries.append(f"{triplet}/{relative}" if prefix_triplet else relative)
        info.mkdir(parents=True, exist_ok=True)
        (info / f"{package}_1.0.0_{triplet}.list").write_text(
            "\n".join(entries) + "\n", encoding="utf-8"
        )

    def test_collects_actual_package_notices_and_ignores_share_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            installed = root / "vcpkg_installed" / "x64-windows"
            info = root / "vcpkg_installed" / "vcpkg" / "info"
            triplet = "x64-windows"
            required = ("libraqm", "harfbuzz", "fribidi", "freetype")
            for package in required:
                self.write_package(
                    installed, info, triplet, package,
                    {f"share/{package}/copyright": f"Copyright notice for {package}\n"},
                )

            # This directory is generated CMake metadata, not an installed vcpkg port.
            (installed / "share" / "DBus1").mkdir(parents=True)
            (installed / "share" / "DBus1" / "DBus1Config.cmake").write_text(
                "# generated package config\n", encoding="utf-8"
            )
            (installed / "share" / "doc").mkdir(parents=True)
            (installed / "share" / "doc" / "README.md").write_text(
                "generated documentation\n", encoding="utf-8"
            )

            # One port's installed file list records a license under a helper directory.
            self.write_package(
                installed, info, triplet, "gettext-libintl",
                {"share/intl/copyright": "gettext license notice\n"},
            )

            output = root / "package" / "doc" / "third-party" / "vcpkg"
            manifest = copy_package_notices(
                installed, info, output, triplet,
                required_ports=required, fail_on_missing=True,
            )
            self.assertEqual(manifest["installed_package_count"], 5)
            self.assertEqual(manifest["packages_with_notices"], 5)
            self.assertEqual(manifest["packages_missing_notices"], [])
            self.assertTrue((output / "gettext-libintl" / "intl" / "copyright").is_file())
            self.assertFalse((output / "DBus1").exists())
            self.assertFalse((output / "doc").exists())
            saved = json.loads((output / "MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(saved["triplet"], triplet)
            self.assertEqual(len(saved["files"]), 5)
            self.assertTrue(all(len(x["sha256"]) == 64 for x in saved["files"]))

    def test_manifest_package_names_are_not_confused_with_share_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            installed = root / "vcpkg_installed" / "x64-linux"
            info = root / "vcpkg_installed" / "vcpkg" / "info"
            self.write_package(
                installed, info, "x64-linux", "libjpeg-turbo",
                {"share/libjpeg-turbo/copyright": "jpeg license\n"},
            )
            self.write_package(
                installed, info, "x64-linux", "gettext-libintl",
                {"share/intl/copyright": "gettext license\n"},
            )
            self.write_package(
                installed, info, "x64-linux", "sqlite3",
                {"share/sqlite3/copyright": "sqlite license\n"},
            )
            output = root / "output"
            manifest = copy_package_notices(
                installed, info, output, "x64-linux",
                required_ports=(), fail_on_missing=True,
            )
            self.assertEqual(manifest["installed_package_count"], 3)
            self.assertEqual(manifest["packages_with_notices"], 3)
            self.assertTrue((output / "libjpeg-turbo" / "libjpeg-turbo" / "copyright").is_file())
            self.assertTrue((output / "gettext-libintl" / "intl" / "copyright").is_file())
            self.assertTrue((output / "sqlite3" / "sqlite3" / "copyright").is_file())

    def test_accepts_unprefixed_file_manifest_entries(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            installed = root / "vcpkg_installed" / "x64-linux"
            info = root / "vcpkg_installed" / "vcpkg" / "info"
            self.write_package(
                installed, info, "x64-linux", "libraqm",
                {"share/libraqm/copyright": "libraqm license\n"},
                prefix_triplet=False,
            )
            output = root / "output"
            manifest = copy_package_notices(
                installed, info, output, "x64-linux",
                required_ports=("libraqm",), fail_on_missing=True,
            )
            self.assertEqual(manifest["packages_with_notices"], 1)
            self.assertTrue((output / "libraqm" / "libraqm" / "copyright").is_file())

    def test_fails_when_an_installed_package_has_no_notice(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            installed = root / "vcpkg_installed" / "x64-linux"
            info = root / "vcpkg_installed" / "vcpkg" / "info"
            self.write_package(
                installed, info, "x64-linux", "libraqm",
                {
                    "share/libraqm/usage": "usage information\n",
                    "include/libraqm.h": "/* library header payload */\n",
                },
            )
            with self.assertRaisesRegex(RuntimeError, "containing payload without a distributable"):
                copy_package_notices(
                    installed, info, root / "output", "x64-linux",
                    required_ports=("libraqm",), fail_on_missing=True,
                )

    def test_skips_empty_metadata_only_packages_but_records_them(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            installed = root / "vcpkg_installed" / "x64-linux"
            info = root / "vcpkg_installed" / "vcpkg" / "info"
            self.write_package(
                installed, info, "x64-linux", "zlib",
                {
                    "include/zlib.h": "/* zlib header */\n",
                    "share/zlib/copyright": "zlib license\n",
                },
            )
            self.write_package(
                installed, info, "x64-linux", "libiconv",
                {
                    "share/iconv/vcpkg-cmake-wrapper.cmake": "# wrapper only\n",
                    "share/libiconv/usage": "metadata only\n",
                },
            )
            self.write_package(
                installed, info, "x64-linux", "gettext-libintl",
                {"share/gettext-libintl/usage": "metadata only\n"},
            )

            output = root / "output"
            manifest = copy_package_notices(
                installed, info, output, "x64-linux",
                required_ports=(), fail_on_missing=True,
            )
            self.assertEqual(manifest["installed_package_count"], 3)
            self.assertEqual(manifest["packages_with_notices"], 1)
            self.assertEqual(
                manifest["metadata_only_packages_without_payload"],
                ["gettext-libintl", "libiconv"],
            )
            self.assertEqual(manifest["packages_missing_notices"], [])
            self.assertTrue((output / "zlib" / "zlib" / "copyright").is_file())

    def test_fails_when_a_required_arabic_dependency_is_missing(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            installed = root / "vcpkg_installed" / "x64-linux"
            info = root / "vcpkg_installed" / "vcpkg" / "info"
            self.write_package(
                installed, info, "x64-linux", "libraqm",
                {"share/libraqm/copyright": "libraqm license\n"},
            )
            with self.assertRaisesRegex(RuntimeError, "required vcpkg notice"):
                copy_package_notices(
                    installed, info, root / "output", "x64-linux",
                    required_ports=("libraqm", "harfbuzz", "fribidi", "freetype"),
                    fail_on_missing=True,
                )


if __name__ == "__main__":
    unittest.main()
