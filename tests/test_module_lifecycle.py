"""Public entry points with isolated profiles, synthetic modules and no services."""
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest

PACKAGE = Path(__file__).resolve().parents[1]


def snapshot(root):
    """Compare contents, link targets and modes independently of the installer."""
    values = {}
    if root.is_dir():
        for path in root.rglob("*"):
            key = path.relative_to(root).as_posix()
            if path.is_symlink():
                values[key] = ("link", os.readlink(path))
            elif path.is_file():
                values[key] = (stat.S_IMODE(path.stat().st_mode), path.read_bytes())
    return values


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


class ModuleCase(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="aios-modules-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.home = self.root / "isolated home"
        self.runtime = self.home / "runtime"
        self.profile = self.home / "profile"
        self.state = self.profile / "zustand"
        self.config = self.profile / "pfade.json"
        self.source = PACKAGE
        self.extra = self.root / "additional source"
        self.write_config()
        for leaf in ["profile/profil.md", "profile/projekte.md", "output/result",
                     "projects/demo/PLAN.md", ".agents/skills/foreign/SKILL.md"]:
            path = self.home / leaf
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"untouched")
        self.private = self.preserved()

    def write_config(self):
        write_json(self.config, {
            "schema_version": 1, "confirmed": True, "clients": ["codex", "claude-code"],
            "paths": {"source": str(self.source), "profile": "~/profile", "runtime": "~/runtime",
                      "output": "~/output", "coding_roots": ["~/projects"], "customer_roots": []}})

    def preserved(self):
        return {key: value for key, value in snapshot(self.home).items()
                if key.startswith(("projects/", "output/", ".agents/skills/foreign/"))
                or key.startswith("profile/") and not key.startswith("profile/zustand/")}

    def tearDown(self):
        self.assertEqual(self.preserved(), self.private)

    def cli(self, name, *options, answer="", success=True):
        env = dict(os.environ, HOME=str(self.home))
        env.pop("CODEX_HOME", None)
        env.pop("CLAUDE_CONFIG_DIR", None)
        result = subprocess.run(
            [sys.executable, "-B", str(self.source / "scripts" / (name + ".py")),
             "--config", str(self.config), "--home", str(self.home), *map(str, options)],
            text=True, capture_output=True, input=answer, cwd=self.root, env=env, timeout=120)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr or result.stdout[-800:])
        return result.stdout + result.stderr

    def apply(self, name, *options, success=True):
        return self.cli(name, *options, "--apply", answer="yes\n", success=success)

    def module(self, name="demo", source=None, skill=None, **options):
        folder = (source or self.extra) / "module" / name
        command = skill or name
        path = folder / "en/skills" / command / "SKILL.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"---\nname: {command}\ndescription: Report a synthetic example.\n---\n\nExample.\n",
                        encoding="utf-8")
        contract = {
            "id": name, "schema": 1, "version": "1.0.0", "core": {"min": "0.3.0"},
            "class": "B", "origin": {"type": "own"}, "license": {"status": "own"},
            "clients": ["claude-code", "codex"], "languages": ["en"],
            "skills": [{"id": name, "source": {"en": f"en/skills/{command}"}}], **options}
        write_json(folder / "modul.json", contract)
        return folder

    @property
    def inventory(self):
        return json.loads((self.state / "bestand.json").read_bytes())


class ModuleLifecycle(ModuleCase):
    def test_REQ_08_reinstall_after_completed_uninstall_retains_profile(self):
        self.apply("install")
        self.apply("uninstall")
        before = (self.state / "bestand.json").read_bytes()
        self.assertEqual(json.loads(before)["status"], "uninstalled")
        self.assertFalse(snapshot(self.runtime))
        self.cli("install")
        self.assertEqual((self.state / "bestand.json").read_bytes(), before)
        self.apply("install")
        self.assertEqual(self.inventory["status"], "installed")
        self.assertIn(before, snapshot_bytes(self.state / "sicherungen"))
        self.assertIn("present", self.cli("setup_status", "--json"))

    def test_REQ_01_core_version_and_owned_layout(self):
        self.apply("install")
        rule = self.runtime / "modules/kern/de/regeln/kern.md"
        self.assertTrue(rule.is_file(), "Core must live in its own installed module")
        manifest = self.inventory["manifest"]
        self.assertEqual(manifest["version"], "0.3.0-dev")
        self.assertEqual(self.inventory["owned"][str(rule)]["owner"], "kern")
        self.assertEqual(rule.read_bytes(), (PACKAGE / "module/kern/de/regeln/kern.md").read_bytes())
        self.assertFalse((self.runtime / "allgemein").exists())

    def test_REQ_03_preview_selection_and_byte_identical_skill(self):
        folder = self.module()
        args = ("--source", self.extra, "--module", "demo")
        before = snapshot(self.home)
        preview = self.cli("install", *args)
        self.assertIn("demo", preview)
        self.assertIn("en", preview)
        self.cli("install", *args, "--apply", answer="no\n")
        self.assertEqual(snapshot(self.home), before)
        self.apply("install", *args)
        for base in (".claude", ".agents"):
            link = self.home / base / "skills/demo"
            self.assertEqual(link.readlink(), self.runtime / "modules/demo/en/skills/demo")
            self.assertEqual((link / "SKILL.md").read_bytes(), (folder / "en/skills/demo/SKILL.md").read_bytes())
            self.assertEqual(self.inventory["owned"][str(link)]["owner"], "demo")
        self.assertEqual(self.inventory["commands"]["demo"], "demo")
        self.assertTrue(all(entry["owner"] in ("kern", "demo") for entry in self.inventory["owned"].values()))

    def test_REQ_05_install_and_remove_one_module_without_source(self):
        self.module()
        self.apply("install")
        core = snapshot(self.runtime / "modules/kern")
        self.apply("update", "--source", self.extra, "--module", "demo")
        self.assertIn("present", self.cli("setup_status", "--json"))
        self.extra.rename(self.root / "offline")
        self.apply("uninstall", "--module", "demo")
        self.assertFalse(os.path.lexists(self.home / ".claude/skills/demo"))
        self.assertFalse((self.runtime / "modules/demo").exists())
        self.assertNotIn("demo", self.inventory["commands"])
        self.assertEqual(snapshot(self.runtime / "modules/kern"), core)
        self.assertIn("present", self.cli("setup_status", "--json"))

    def test_REQ_04_conflict_with_retargeted_link_blocks_update(self):
        self.apply("install")
        link = self.home / ".agents/skills/tagesstart"
        link.unlink()
        link.symlink_to(self.home / "projects")
        before = snapshot(self.home)
        self.apply("update", success=False)
        self.assertEqual(snapshot(self.home), before)

    def test_REQ_07_rollback_of_completed_install_removes_only_owned_targets(self):
        self.apply("install")
        path = self.runtime / "modules/kern/other.txt"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"foreign")
        self.apply("recover", "--rollback")
        self.assertEqual(path.read_bytes(), b"foreign")
        self.assertFalse((self.home / ".codex/AGENTS.md").exists())
        self.assertFalse((self.runtime / "paket.json").exists())
        self.assertFalse((self.state / "bestand.json").exists())


def snapshot_bytes(folder):
    return [value for mode, value in snapshot(folder).values() if mode != "link"]



class ProjectBoundary(ModuleCase):
    def test_REQ_04_client_targets_must_not_overlap_any_project_root(self):
        cfg = json.loads(self.config.read_bytes())
        cfg["paths"]["customer_roots"] = ["~/clients/accounts"]
        write_json(self.config, cfg)
        self.private = self.preserved()
        before = snapshot(self.home)
        for option in ("--codex-home", "--claude-config-dir"):
            for path in ("projects/demo", "PROJECTS", "clients", "clients/accounts/one"):
                args = (option, self.home / path)
                for command in ("install", "install_plan"):
                    with self.subTest(option=option, path=path, command=command):
                        out = self.cli(command, *args, success=False)
                        self.assertIn("project root", out.lower())
        self.assertEqual(snapshot(self.home), before)
        self.apply("install", "--codex-home", self.home / "projects/demo", success=False)
        self.assertEqual(snapshot(self.home), before)

    def test_REQ_04_new_project_root_blocks_a_saved_binding(self):
        directory = self.home / "custom"
        self.apply("install", "--claude-config-dir", directory)
        cfg = json.loads(self.config.read_bytes())
        cfg["paths"]["customer_roots"] = ["~/custom/clients"]
        write_json(self.config, cfg)
        self.private = self.preserved()
        before = snapshot(self.home)
        for command in ("setup_status", "update", "uninstall"):
            with self.subTest(command=command):
                self.cli(command, success=False)
        self.apply("recover", "--rollback", success=False)
        self.assertEqual(before, snapshot(self.home))

    def test_REQ_04_fixed_codex_skill_folder_obeys_project_boundary(self):
        cfg = json.loads(self.config.read_bytes())
        cfg["paths"]["coding_roots"] = ["~/.agents/skills/foreign"]
        write_json(self.config, cfg)
        self.private = self.preserved()
        before = snapshot(self.home)
        for name in ("install", "install_plan"):
            with self.subTest(name=name):
                self.assertIn("project root", self.cli(name, success=False).lower())
        self.assertEqual(before, snapshot(self.home))
