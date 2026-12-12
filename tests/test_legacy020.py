"""Migrate and undo real 0.2.0-dev file layouts in synthetic, offline profiles."""
import json
import shutil
import subprocess

from test_module_lifecycle import ModuleCase, PACKAGE, snapshot, write_json


class Legacy020(ModuleCase):
    def preserved(self):
        return {key: value for key, value in super().preserved().items()
                if not key.startswith("profile/state/")}

    def install_previous(self, language):
        self.source = self.root / "source"
        self.source.mkdir()
        archive = subprocess.run(["git", "-C", str(PACKAGE), "archive", "48dc0d0", "scripts", "de", "en"],
                                 check=True, capture_output=True)
        subprocess.run(["tar", "-x", "-C", str(self.source)], input=archive.stdout, check=True)
        if language == "en":
            self.state = self.profile / "state"
            self.config.rename(self.profile / "paths.json")
            self.config = self.profile / "paths.json"
        self.write_config()
        cfg = json.loads(self.config.read_bytes())
        cfg["language"] = language
        write_json(self.config, cfg)
        self.private = self.preserved()
        self.apply("install")
        self.assertEqual(self.inventory["schema_version"], 2)
        self.assertEqual(self.inventory["manifest"]["version"], "0.2.0-dev")

    def exchange_checkout(self):
        for name in ("scripts", "de", "en"):
            (self.source / name).rename(self.root / f"previous-{name}")
        for name in ("scripts", "module"):
            shutil.copytree(PACKAGE / name, self.source / name, ignore=shutil.ignore_patterns("__pycache__"))

    def test_REQ_04_update_and_rollback_old_references_both_languages(self):
        for lang, old, skill, refs in (("de", "allgemein", "tagesstart", "referenzen"),
                                       ("en", "general", "daily-briefing", "references")):
            with self.subTest(lang=lang):
                if lang == "en":
                    self.tearDown()
                    self.setUp()
                self.install_previous(lang)
                self.exchange_checkout()
                link = self.home / ".agents/skills" / skill
                rule = self.home / ".codex/AGENTS.md"
                self.assertEqual(link.readlink(), self.runtime / old / "skills" / skill)
                self.assertIn(f"/{old}/{refs}/", rule.read_text())
                original = self.root / "initial-link"
                link.rename(original)
                link.symlink_to(self.home / "projects")
                blocked = snapshot(self.home)
                self.apply("update", success=False)
                self.assertEqual(blocked, snapshot(self.home))
                link.unlink()
                original.rename(link)
                raw = rule.read_bytes()
                rule.write_bytes(raw + b"local")
                self.apply("update", success=False)
                self.assertEqual(rule.read_bytes(), raw + b"local")
                rule.write_bytes(raw)
                before = snapshot(self.runtime), snapshot(self.home / ".agents"), snapshot(self.home / ".claude")
                registry = (self.state / "bestand.json").read_bytes()
                self.apply("update")
                self.assertEqual(link.readlink(), self.runtime / "modules/kern" / lang / "skills" / skill)
                self.assertIn(f"/modules/kern/{lang}/{refs}/", rule.read_text())
                self.assertFalse((self.runtime / old).exists())
                self.assertIn("present", self.cli("setup_status", "--json"))
                self.apply("recover", "--rollback")
                self.assertEqual(before, (snapshot(self.runtime), snapshot(self.home / ".agents"),
                                          snapshot(self.home / ".claude")))
                self.assertEqual(registry, (self.state / "bestand.json").read_bytes())
                self.assertEqual(rule.read_bytes(), raw)
                self.assertIn("present", self.cli("setup_status", "--json"))

    def test_REQ_08_real_legacy_uninstall_and_empty_runtime(self):
        self.install_previous("de")
        self.apply("uninstall")
        self.assertTrue(self.runtime.is_dir())
        self.assertEqual(list(self.runtime.iterdir()), [])
        self.exchange_checkout()
        old = {name: (self.state / name).read_bytes() for name in
               ("installation.json", "operation.json", "bestand.json")}
        marker = self.runtime / "foreign"
        marker.write_bytes(b"untouched")
        self.apply("install", success=False)
        self.assertEqual(marker.read_bytes(), b"untouched")
        marker.unlink()
        for bad in ({"status": "interrupted"}, {"action": "update"}, {"steps": []}):
            write_json(self.state / "operation.json", {**json.loads(old["operation.json"]), **bad})
            self.apply("install", success=False)
            self.assertFalse(any(self.runtime.iterdir()))
        incomplete = json.loads(old["operation.json"])
        incomplete["steps"][0]["capture"]["status"] = "captured"
        write_json(self.state / "operation.json", incomplete)
        for action in ("install", "install_plan"):
            with self.subTest(incomplete_capture=action):
                self.cli(action, success=False)
        (self.state / "operation.json").write_bytes(old["operation.json"])
        history = json.loads(old["installation.json"])
        write_json(self.state / "installation.json", {**history, "status": "failed"})
        with self.subTest(failed_history=True):
            self.cli("install", success=False)
        (self.state / "installation.json").write_bytes(old["installation.json"])
        self.apply("install")
        self.assertEqual(self.inventory["schema_version"], 3)
        operation = json.loads((self.state / "operation.json").read_bytes())
        for name, raw in old.items():
            self.assertEqual((self.state / "sicherungen" / operation["id"] / name).read_bytes(), raw)
        self.assertEqual((self.state / "installation.json").read_bytes(), old["installation.json"])
        self.apply("recover", "--rollback")
        self.assertEqual((self.state / "bestand.json").read_bytes(), old["bestand.json"])
        self.assertEqual(list(self.runtime.iterdir()), [])
        self.assertEqual(json.loads(self.cli("setup_status", "--json", success=False))["status"], "uninstalled")
