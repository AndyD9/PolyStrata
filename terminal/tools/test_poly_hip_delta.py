"""Windows HIP incremental upgrades with existing download, extraction and rollback code."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import setup
from strata_control import poly_hip_delta
from strata_control.transfer import sha256_file


class HipDelta(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        self.repo = root / "repo"
        self.repo.mkdir()
        self.engine = self.repo / setup.ENGINE_POLY_DIR
        self.release = root / "release"
        self.release.mkdir()
        self.old = self.release / "old.zip"
        self.new = self.release / "new.zip"
        self.delta = self.release / poly_hip_delta.asset_name(self.new.name)
        self.gpu = {"arch": "gfx1200"}
        self.write_full(self.old, "old")
        self.write_full(self.new, "new")
        for name, value in {"ROOT": self.repo, "WIN": True, "POLY_EXE": "strata-poly.exe",
                            "POLY_PREBUILT_URL": str(self.release), "source_hash": lambda _: "new",
                            "poly_hip_asset": lambda _: self.new.name,
                            "cpu_info": lambda: ("test CPU", True, False), "hip_runtime_beside_exe": lambda _: None}.items():
            patch = mock.patch.object(setup, name, value)
            patch.start()
            self.addCleanup(patch.stop)
        environment = mock.patch.dict("os.environ", {"STRATA_POLY_HIP_DELTA": "1", "STRATA_SKIP_SHA256": "0"})
        environment.start()
        self.addCleanup(environment.stop)

    def write_full(self, dest, src, runtime=b"same runtime"):
        with zipfile.ZipFile(dest, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            archive.writestr("BUILD.json", json.dumps({"source": "release-hip", "backend": "hip", "platform": "windows-x64",
                                                       "family": "rdna4", "archs": ["gfx1200"], "src": src}))
            archive.writestr("strata-poly.exe", src.encode())
            archive.writestr("amdhip64_7.dll", runtime)
            archive.writestr("rocm/bin/amdhip64_7.dll", runtime)
            archive.writestr("rocm/.kpack/test.kpack", b"same library data")

    def install_old(self):
        with zipfile.ZipFile(self.old) as archive:
            archive.extractall(self.engine)

    def published(self, asset, base):
        path = self.release / asset
        return (path.stat().st_size, sha256_file(path)) if path.is_file() else None

    def test_upgrade_keeps_runtime_and_rolls_back_the_replaced_files(self):
        self.install_old()
        poly_hip_delta.make_delta(self.old, self.new, self.delta)
        self.new.unlink()
        runtime = self.engine / "rocm/bin/amdhip64_7.dll"
        before_hash = sha256_file(runtime)
        before_mtime = runtime.stat().st_mtime_ns
        with mock.patch.object(setup, "engine_digest", self.published):
            self.assertTrue(setup.get_poly_prebuilt_hip(self.gpu))
            self.assertEqual((self.engine / "strata-poly.exe").read_bytes(), b"new")
            self.assertEqual(sha256_file(runtime), before_hash)
            self.assertEqual(runtime.stat().st_mtime_ns, before_mtime)
            self.assertEqual(setup.rollback_engine(), 0)
            self.assertEqual((self.engine / "strata-poly.exe").read_bytes(), b"old")
            self.assertEqual(sha256_file(runtime), before_hash)
            self.assertEqual(setup.rollback_engine(), 0)
            self.assertEqual((self.engine / "strata-poly.exe").read_bytes(), b"new")

    def test_invalid_delta_leaves_the_install_intact_and_can_be_retried(self):
        self.install_old()
        poly_hip_delta.make_delta(self.old, self.new, self.delta)
        intact = self.delta.read_bytes()
        pin = self.published(self.delta.name, None)
        self.new.unlink()
        self.delta.write_bytes(intact[:-1] + bytes([intact[-1] ^ 1]))
        with mock.patch.object(setup, "engine_digest", return_value=pin):
            self.assertFalse(setup.get_poly_prebuilt_hip(self.gpu))
            self.assertEqual((self.engine / "strata-poly.exe").read_bytes(), b"old")
            self.assertFalse((self.engine / ".previous").exists())
            self.delta.write_bytes(intact)
            self.assertTrue(setup.get_poly_prebuilt_hip(self.gpu))
            self.assertEqual((self.engine / "strata-poly.exe").read_bytes(), b"new")

    def test_changed_installed_runtime_uses_the_full_archive(self):
        self.install_old()
        poly_hip_delta.make_delta(self.old, self.new, self.delta)
        runtime = self.engine / "rocm/bin/amdhip64_7.dll"
        runtime.write_bytes(b"changed runtime")
        with mock.patch.object(setup, "engine_digest", self.published):
            self.assertTrue(setup.get_poly_prebuilt_hip(self.gpu))
        self.assertEqual((self.engine / "strata-poly.exe").read_bytes(), b"new")
        self.assertEqual(runtime.read_bytes(), b"same runtime")
        self.assertEqual((self.engine / ".previous" / "rocm/bin/amdhip64_7.dll").read_bytes(), b"changed runtime")

    def test_fresh_install_uses_full_archive_even_with_delta_enabled(self):
        poly_hip_delta.make_delta(self.old, self.new, self.delta)
        with mock.patch.object(setup, "engine_digest", side_effect=self.published) as digest:
            self.assertTrue(setup.get_poly_prebuilt_hip(self.gpu))
        self.assertEqual([call.args[0] for call in digest.call_args_list], ["new.zip"])
        self.assertEqual((self.engine / "strata-poly.exe").read_bytes(), b"new")

    def test_missing_delta_digest_uses_full_archive(self):
        self.install_old()
        poly_hip_delta.make_delta(self.old, self.new, self.delta)
        self.delta.unlink()
        with mock.patch.object(setup, "engine_digest", self.published):
            self.assertTrue(setup.get_poly_prebuilt_hip(self.gpu))
        self.assertEqual((self.engine / "strata-poly.exe").read_bytes(), b"new")
        self.assertTrue((self.engine / ".previous" / "rocm").is_dir())

    def test_malformed_inventory_uses_full_archive_even_with_a_matching_checksum(self):
        self.install_old()
        with zipfile.ZipFile(self.delta, "w") as archive:
            archive.writestr("DELTA.json", json.dumps({"version": 1, "unchanged": ["rocm/bin/amdhip64_7.dll"]}))
            for name in poly_hip_delta.PAYLOAD:
                archive.writestr(name, "")
        with mock.patch.object(setup, "engine_digest", self.published):
            self.assertTrue(setup.get_poly_prebuilt_hip(self.gpu))
        self.assertEqual((self.engine / "strata-poly.exe").read_bytes(), b"new")
        self.assertTrue((self.engine / ".previous" / "rocm").is_dir())

    def test_packager_rejects_changed_runtime(self):
        self.write_full(self.new, "new", runtime=b"new runtime")
        with self.assertRaisesRegex(ValueError, "full archive is needed"):
            poly_hip_delta.make_delta(self.old, self.new, self.delta)
        self.assertFalse(self.delta.exists())


if __name__ == "__main__":
    unittest.main()
