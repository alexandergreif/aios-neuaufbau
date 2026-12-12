"""Power loss is simulated in a child process, never by a switch in the installer."""
import json
import os
import subprocess
import sys

from test_module_lifecycle import ModuleCase, snapshot

# Inject an abrupt process exit at a real filesystem boundary, with no exception
# handlers, cleanups or parent process state available to the next command.
CRASH = r"""
import builtins, os, sys
from pathlib import Path
source, action, point, watched, *args = sys.argv[1:]
sys.path.insert(0, str(Path(source) / 'scripts'))
import safe_files, package_inventory
from importlib import import_module

target = Path(watched)
initial = target.lstat().st_ino if os.path.lexists(target) else None

def intercept(module, name):
    real = getattr(module, name)
    def call(*args, **kwargs):
        result = real(*args, **kwargs)
        exists = os.path.lexists(target)
        if point == 'mkdir' and exists and initial is None and target.is_dir():
            os._exit(73)
        if point == 'rmdir' and initial is not None and not exists:
            os._exit(73)
        if point == 'published' and exists and target.lstat().st_ino != initial:
            os._exit(73)
        if point == 'captured' and initial is not None and not exists:
            os._exit(73)
        if point == 'registry' and name == 'exclusive_move_at' and exists and target.lstat().st_ino != initial:
            os._exit(73)
        return result
    setattr(module, name, call)

for method in ('exclusive_file', 'exclusive_link', 'exclusive_move_at', 'exchange_at'):
    intercept(safe_files, method)
intercept(package_inventory, 'publish')
intercept(os, 'mkdir')
intercept(os, 'rmdir')
builtins.input = lambda *a: 'yes'
sys.argv = [action, *args, '--apply']
sys.exit(import_module(action).main(sys.argv[1:]))
"""


class Recovery(ModuleCase):
    def kill(self, action, point, target, *args):
        env = dict(os.environ, HOME=str(self.home))
        env.pop("CODEX_HOME", None)
        env.pop("CLAUDE_CONFIG_DIR", None)
        child = subprocess.run([sys.executable, "-B", "-c", CRASH, str(self.source), action, point,
                                str(target), "--config", str(self.config), "--home", str(self.home),
                                *map(str, args)], cwd=self.root, env=env, text=True, capture_output=True,
                               timeout=120)
        self.assertEqual(child.returncode, 73, child.stderr or child.stdout[-500:])

    def test_REQ_06_hard_exit_after_publication_resume_new_process(self):
        target = self.home / ".claude/CLAUDE.md"
        self.kill("install", "published", target)
        self.assertTrue(target.is_file())
        self.assertTrue((self.state / "operation.json").is_file(), "No operation journal after first client write")
        self.assertTrue((self.state / "sicherungen").is_dir())
        token = target.stat().st_ino
        self.apply("recover", "--resume")
        self.assertEqual(token, target.stat().st_ino)
        self.assertIn("present", self.cli("setup_status", "--json"))
        self.assertEqual(self.inventory["status"], "installed")
        self.apply("recover", "--resume", success=False)

    def test_REQ_07_occupied_during_interrupt_and_replaced_identical(self):
        target = self.home / ".claude/CLAUDE.md"
        self.kill("install", "published", target)
        saved = target.with_name("saved")
        target.rename(saved)
        target.write_bytes(saved.read_bytes())
        target.chmod(0o600)
        before = snapshot(self.home)
        for option in ("--resume", "--rollback"):
            self.apply("recover", option, success=False)
            self.assertEqual(snapshot(self.home), before)
        target.unlink()
        saved.rename(target)
        self.apply("recover", "--rollback")
        self.assertFalse(target.exists())
        self.assertFalse((self.state / "bestand.json").exists())

    def test_REQ_07_foreign_file_after_capture_stops_both_directions(self):
        self.apply("install")
        target = self.home / ".agents/skills/tagesstart"
        self.kill("uninstall", "captured", target)
        self.assertFalse(os.path.lexists(target))
        target.write_bytes(b"foreign here")
        before = snapshot(self.home)
        for option in ("--resume", "--rollback"):
            self.apply("recover", option, success=False)
            self.assertEqual(snapshot(self.home), before)
        target.unlink()
        self.apply("recover", "--rollback")
        self.assertTrue(target.is_symlink())
        self.assertIn("present", self.cli("setup_status", "--json"))

    def test_REQ_06_crash_at_registry_commit_then_undo(self):
        self.kill("install", "registry", self.state / "bestand.json")
        self.assertNotIn('"status": "present"', self.cli("setup_status", "--json", success=False))
        self.apply("recover", "--resume")
        self.assertIn("present", self.cli("setup_status", "--json"))
        self.apply("recover", "--rollback")
        self.assertFalse(snapshot(self.runtime))

    def test_REQ_06_hard_exit_on_directory_creation_and_cleanup(self):
        target = self.runtime / "modules/kern"
        self.kill("install", "mkdir", target)
        self.assertTrue(target.is_dir())
        self.apply("recover", "--resume")
        self.assertIn("present", self.cli("setup_status", "--json"))
        self.kill("uninstall", "rmdir", target)
        self.assertFalse(target.exists())
        self.apply("recover", "--resume")
        self.assertEqual(self.inventory["status"], "uninstalled")
        self.apply("recover", "--rollback")
        self.assertTrue(target.is_dir())
        self.assertIn("present", self.cli("setup_status", "--json"))

    def test_REQ_06_interrupted_update_does_not_reload_changed_sources(self):
        module = self.module()
        self.apply("install", "--source", self.extra, "--module", "demo")
        before = snapshot(self.runtime)
        original_registry = (self.state / "bestand.json").read_bytes()
        skill = module / "en/skills/demo/SKILL.md"
        data = skill.read_bytes() + b"\nReviewed changes.\n"
        skill.write_bytes(data)
        target = self.runtime / "modules/demo/en/skills/demo/SKILL.md"
        self.kill("update", "captured", target)
        self.assertFalse(target.exists())
        skill.write_bytes(b"Unreviewed source after interruption.")
        self.apply("recover", "--resume")
        self.assertEqual(target.read_bytes(), data)
        self.kill("recover", "captured", target, "--rollback")
        self.apply("recover", "--resume")
        self.assertEqual(snapshot(self.runtime), before)
        self.assertEqual((self.state / "bestand.json").read_bytes(), original_registry)
        self.assertIn("present", self.cli("setup_status", "--json"))

    def test_REQ_07_refuse_tampered_backup_and_replaced_parent(self):
        self.apply("install")
        target = self.home / ".claude/CLAUDE.md"
        self.kill("uninstall", "captured", target)
        journal = json.loads((self.state / "operation.json").read_bytes())
        base = self.state / "sicherungen" / journal["id"]
        step = next(index for index, value in enumerate(journal["steps"]) if value["path"] == str(target))
        copy = base / str(step) / "before"
        original = copy.read_bytes()
        copy.write_bytes(b"different bytes")
        current = snapshot(self.home)
        for option in ("--resume", "--rollback"):
            self.apply("recover", option, success=False)
            self.assertEqual(current, snapshot(self.home))
        copy.write_bytes(original)
        parked = self.home / "parked"
        target.parent.rename(parked)
        target.parent.symlink_to(self.home / "projects")
        self.apply("recover", "--rollback", success=False)
        self.assertFalse((self.home / "projects/CLAUDE.md").exists())
        target.parent.unlink()
        parked.rename(target.parent)
        self.apply("recover", "--rollback")
        self.assertEqual(target.read_bytes(), original)

    def test_REQ_07_change_to_unchanged_target_or_new_foreign_file_blocks_before_writes(self):
        self.apply("install")
        self.module()
        self.apply("update", "--source", self.extra, "--module", "demo")
        rule = self.home / ".codex/AGENTS.md"
        rule.write_bytes(b"my edit after update")
        before = snapshot(self.home)
        self.apply("recover", "--rollback", success=False)
        self.assertEqual(snapshot(self.home), before)
        self.assertTrue((self.home / ".agents/skills/demo").is_symlink())

    def test_REQ_08_empty_runtime_plan_requires_proven_uninstall(self):
        self.runtime.mkdir()
        self.cli("install_plan", "--json", success=False)
        self.apply("install", success=False)
        self.runtime.rmdir()
        self.apply("install")
        self.apply("uninstall")
        self.runtime.mkdir(exist_ok=True)
        self.assertEqual(json.loads(self.cli("install_plan", "--json"))["conflicts"], [])
        operation = self.state / "operation.json"
        previous = operation.read_bytes()
        operation.write_text('{"status":"completed","action":"uninstall"}')
        for action in ("install", "install_plan"):
            self.cli(action, success=False)
        operation.write_bytes(previous)
        self.apply("install")
        self.assertIn("present", self.cli("setup_status", "--json"))

    def test_REQ_04_missing_or_inconsistent_journal_cannot_report_success(self):
        self.apply("install")
        journal = self.state / "operation.json"
        raw = journal.read_bytes()
        journal.unlink()
        self.cli("setup_status", "--json", success=False)
        journal.write_text('{"status":"completed"}')
        self.cli("setup_status", "--json", success=False)
        journal.write_bytes(raw)
        self.assertIn("present", self.cli("setup_status", "--json"))

    def test_REQ_07_cannot_claim_preexisting_empty_directory_in_journal(self):
        existed = self.home / ".claude/skills"
        existed.mkdir(parents=True)
        self.apply("install")
        journal = self.state / "operation.json"
        edit = json.loads(journal.read_bytes())
        edit["created"][str(existed)] = [existed.stat().st_dev, existed.stat().st_ino]
        journal.write_text(json.dumps(edit))
        prior = snapshot(self.home)
        self.apply("recover", "--rollback", success=False)
        self.assertEqual(snapshot(self.home), prior)
        self.assertTrue(existed.is_dir())

    def test_REQ_04_status_checks_file_link_mode_and_journal_path(self):
        self.apply("install")
        for raw in (".claude/CLAUDE.md", ".agents/skills/tagesstart",
                    "runtime/modules/kern/de/skills/tagesstart/SKILL.md"):
            path = self.home / raw
            saved = path.with_name("parked")
            path.rename(saved)
            if saved.is_symlink():
                path.symlink_to(os.readlink(saved))
            else:
                path.write_bytes(saved.read_bytes())
                path.chmod(saved.stat().st_mode)
            with self.subTest(path=raw):
                self.cli("setup_status", "--json", success=False)
                self.apply("update", success=False)
            path.unlink()
            saved.rename(path)
        rule = self.home / ".claude/CLAUDE.md"
        mode = rule.stat().st_mode
        rule.chmod(0o644)
        with self.subTest(changed_mode=True):
            self.cli("setup_status", "--json", success=False)
        rule.chmod(mode)
        journal = self.state / "operation.json"
        raw = journal.read_bytes()
        op = json.loads(raw)
        op["steps"][0]["path"] = str(self.home / "outside")
        journal.write_text(json.dumps(op))
        with self.subTest(journal=True):
            self.cli("setup_status", "--json", success=False)
        journal.write_bytes(raw)
        self.assertIn("present", self.cli("setup_status", "--json"))

    def test_REQ_04_status_and_operations_reject_the_same_incomplete_evidence(self):
        self.apply("install")
        journal = self.state / "operation.json"
        raw = journal.read_bytes()
        original = json.loads(raw)
        for payload in ({"removed": []}, {"removed": {str(self.home): [1, 2]}},
                        {"setup": "succeeded"}, {"other": True}):
            journal.write_text(json.dumps({**original, **payload}))
            before = snapshot(self.home)
            with self.subTest(payload=payload):
                self.apply("update", success=False)
                self.cli("setup_status", "--json", success=False)
                result = subprocess.run(
                    [sys.executable, "-B", str(self.runtime / "scripts/setup_status.py"),
                     "--config", str(self.config), "--home", str(self.home), "--json"],
                    text=True, capture_output=True, cwd=self.root, timeout=30)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertEqual(json.loads(result.stdout)["status"], "limited")
                self.assertEqual(snapshot(self.home), before)
        journal.write_bytes(raw)
        self.assertIn("present", self.cli("setup_status", "--json"))

    def test_REQ_07_reserved_state_rejects_an_aliased_journal(self):
        self.apply("install")
        operation = self.state / "operation.json"
        alias = self.home / "unmanaged"
        os.link(operation, alias)
        before = snapshot(self.home)
        self.apply("uninstall", success=False)
        self.assertEqual(snapshot(self.home), before)
        self.assertTrue(os.path.samefile(operation, alias))

    def test_REQ_07_no_reinstall_over_new_runtime_content_during_recovery(self):
        self.apply("install")
        self.apply("uninstall")
        self.runtime.mkdir(exist_ok=True)
        self.kill("install", "mkdir", self.runtime / "modules")
        extra = self.runtime / "foreign"
        extra.write_bytes(b"untouched")
        before = snapshot(self.home)
        self.apply("recover", "--resume", success=False)
        self.assertEqual(before, snapshot(self.home))
        self.apply("recover", "--rollback")
        self.assertEqual(extra.read_bytes(), b"untouched")
        self.assertEqual(self.inventory["status"], "uninstalled")

    def test_REQ_07_undo_reinstall_restores_initially_missing_output_tree(self):
        self.apply("install")
        self.apply("uninstall")
        output = self.home / "output"
        parked = self.root / "parked"
        output.rename(parked)
        try:
            self.apply("install")
            self.assertTrue(output.is_dir())
            self.apply("recover", "--rollback")
            self.assertFalse(output.exists())
        finally:
            if output.exists():
                output.rmdir()
            parked.rename(output)

    def test_REQ_06_malformed_control_fields_give_conflict_without_retry(self):
        self.kill("install", "mkdir", self.runtime / "modules")
        op_path = self.state / "operation.json"
        original = json.loads(op_path.read_bytes())
        for change in ({"setup": "succeeded"}, {"steps": None}, {"direction": "nonsense"},
                       {"id": "../outside"}, {"status": "completed"}, {"removed": ["/"]}):
            with self.subTest(changed=next(iter(change))):
                op_path.write_text(json.dumps({**original, **change}))
                before = snapshot(self.home)
                self.cli("recover", "--resume", success=False)
                self.assertEqual(before, snapshot(self.home))

    def test_REQ_03_recovery_preview_names_actual_direction_owner_and_links(self):
        target = self.home / ".claude/skills/tagesstart"
        self.apply("install")
        before = snapshot(self.home)
        preview = self.cli("recover", "--rollback")
        self.assertIn(f"remove: {target}", preview)
        self.assertNotIn(f"add: {target}", preview)
        self.assertIn("owner=kern", preview)
        self.assertIn(f"link={target.readlink()}", preview)
        self.assertEqual(before, snapshot(self.home))
        self.apply("uninstall")
        preview = self.cli("recover", "--rollback")
        self.assertIn(f"add: {target}", preview)
        self.assertNotIn(f"remove: {target}", preview)
        self.assertIn(f"link={self.runtime / 'modules/kern/de/skills/tagesstart'}", preview)

    def test_REQ_03_recovery_preview_does_not_propose_recreating_published_files(self):
        target = self.home / ".claude/CLAUDE.md"
        self.kill("install", "published", target)
        preview = self.cli("recover", "--resume")
        self.assertIn(f"done: {target}", preview)
        self.assertNotIn(f"add: {target}", preview)
