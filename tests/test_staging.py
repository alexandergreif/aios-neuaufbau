"""Foreign objects appearing at a temporary name must survive, even after errors."""

import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_package
import languages
import package_inventory as inventory
import prepare_client
import safe_files
import setup_profile


class Staging(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def check_reused_name(self, module, invoke):
        dest = self.root / "installed"
        markers = []
        rename = module.exclusive_rename

        def publish(source, target):
            rename(source, target)
            source.mkdir()
            marker = source / "foreign"
            marker.write_bytes(b"synthetic")
            markers.append(marker)

        with patch.object(module, "exclusive_rename", side_effect=publish):
            invoke(dest)
        self.assertTrue(dest.is_dir())
        self.assertEqual(len(markers), 1)
        self.assertTrue(markers[0].is_file(), "Deleted a foreign folder after success")
        self.assertEqual(markers[0].read_bytes(), b"synthetic")

    def test_REQ_07_build_leaves_reused_name_alone(self):
        self.check_reused_name(build_package, lambda dest: build_package.build(dest, {Path("example"): b"data"}))

    def test_REQ_07_client_preparation_leaves_reused_name_alone(self):
        data = {Path(languages.get("de").core_path): b"# fixture"}
        self.check_reused_name(prepare_client, lambda dest: prepare_client.prepare(dest, data))

    def test_REQ_07_profile_setup_leaves_reused_name_alone(self):
        with patch.object(setup_profile, "template", return_value="fixture"), \
                patch.object(setup_profile, "profile_text", return_value="fixture"):
            self.check_reused_name(setup_profile, lambda dest: setup_profile.save_profile(dest, {}, []))

    def test_REQ_07_failed_publication_keeps_new_content_in_staging(self):
        def stop(parent, stage, target):
            (self.root / stage / "foreign").write_bytes(b"synthetic")
            raise FileExistsError("intentional conflict")
        with patch.object(safe_files, "exclusive_rename_at", side_effect=stop):
            with self.assertRaises(FileExistsError):
                safe_files.build_directory(self.root / "build", {Path("example"): b"data"})
        self.assertEqual([path.read_bytes() for path in self.root.rglob("foreign")], [b"synthetic"])
        self.assertFalse((self.root / "build").exists())

    def test_REQ_07_journal_keeps_old_object_in_backup_without_unlink(self):
        ident = str(uuid.uuid4())
        base = self.root / "sicherungen" / ident
        base.mkdir(parents=True)
        target = self.root / "operation.json"
        old = inventory.encoded({"stage": "start"})
        target.write_bytes(old)
        previous = inventory.read_snapshot(target)
        incoming = self.root / "incoming"
        incoming.write_bytes(b"synthetic")
        unlink = os.unlink
        swapped = []

        def intercept(name, *args, **kwargs):
            if str(name).startswith(".aios-bestand-"):
                os.replace(incoming, name, dst_dir_fd=kwargs["dir_fd"])
                swapped.append(self.root / name)
            return unlink(name, *args, **kwargs)

        with patch.object(os, "unlink", side_effect=intercept):
            inventory.publish(target, {"id": ident, "stage": "done"}, previous)
        self.assertTrue(all(path.is_file() for path in swapped), "Deleted the newly arrived object")
        self.assertEqual(swapped, [])
        self.assertEqual(incoming.read_bytes(), b"synthetic")
        self.assertEqual([p.read_bytes() for p in base.rglob("*") if p.is_file()], [old])
        self.assertEqual(inventory.decode(target.read_bytes()), {"id": ident, "stage": "done"})
