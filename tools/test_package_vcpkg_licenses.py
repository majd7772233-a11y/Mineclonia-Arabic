from __future__ import annotations
import json
import tempfile
import unittest
from pathlib import Path
from package_vcpkg_licenses import collect_licenses


class PackageVcpkgLicensesTests(unittest.TestCase):
    def test_collects_required_notices_and_hash_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            installed = root / "installed"
            for port in ("libraqm", "harfbuzz", "fribidi", "freetype"):
                folder = installed / "share" / port
                folder.mkdir(parents=True)
                (folder / "copyright").write_text(f"Copyright notice for {port}\n", encoding="utf-8")
            output = root / "package" / "doc" / "third-party" / "vcpkg"
            manifest = collect_licenses(
                installed, output, "x64-windows",
                required_ports=("libraqm", "harfbuzz", "fribidi", "freetype"),
                fail_on_missing=True,
            )
            self.assertEqual(manifest["ports_with_notices"], 4)
            self.assertEqual(manifest["missing_notice_ports"], [])
            self.assertTrue((output / "libraqm" / "copyright").is_file())
            saved = json.loads((output / "MANIFEST.json").read_text(encoding="utf-8"))
            self.assertEqual(saved["triplet"], "x64-windows")
            self.assertEqual(len(saved["files"]), 4)
            self.assertEqual(len(saved["files"][0]["sha256"]), 64)

    def test_fails_when_an_installed_port_has_no_notice(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            installed = root / "installed"
            (installed / "share" / "libraqm").mkdir(parents=True)
            (installed / "share" / "harfbuzz").mkdir(parents=True)
            (installed / "share" / "libraqm" / "copyright").write_text("license\n", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "without a distributable"):
                collect_licenses(installed, root / "output", "x64-linux",
                                 required_ports=("libraqm",), fail_on_missing=True)

    def test_fails_when_a_required_arabic_dependency_is_missing(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            installed = root / "installed"
            port = installed / "share" / "libraqm"
            port.mkdir(parents=True)
            (port / "copyright").write_text("license\n", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "required vcpkg notice"):
                collect_licenses(
                    installed, root / "output", "x64-linux",
                    required_ports=("libraqm", "harfbuzz", "fribidi", "freetype"),
                    fail_on_missing=True,
                )


if __name__ == "__main__":
    unittest.main()
