"""Reconcile a deliberate restoration only after an operation has finished."""
import hashlib
import json
import os
import subprocess
import sys
from unittest.mock import patch

from test_module_lifecycle import ModuleCase, PACKAGE, snapshot, write_json
import test_recovery

sys.path.insert(0, str(PACKAGE / "scripts"))
import package_operations as operations


class RestoredFiles(ModuleCase):
    @property
    def rule(self):
        return self.home / ".codex/AGENTS.md"

    @property
    def journal(self):
        return self.state / "operation.json"

    @staticmethod
    def replace(path):
        copy = path.with_suffix(".copy")
        copy.write_bytes(path.read_bytes())
        copy.chmod(path.stat().st_mode & 0o777)
        copy.replace(path)

    def status(self, expected, *, bundled=False):
        source = self.source
        try:
            if bundled:
                self.source = self.runtime
            result = json.loads(self.cli("setup_status", "--json", success=expected == "present"))
        finally:
            self.source = source
        self.assertEqual(result["status"], expected)
        return result

    def test_REQ_04_replaced_owned_directory_blocks_status_and_planning(self):
        output = self.home / "output"
        # Have installation create the output directory. Preserve the fixture's result.
        fixture = self.root / "fixture"
        output.rename(fixture)
        self.apply("install")
        output.rename(self.root / "original")
        self.status("missing")
        output.mkdir()
        (output / "foreign").write_bytes(b"keep this")
        before = snapshot(self.home)
        for bundled in (False, True):
            result = self.status("limited", bundled=bundled)
            self.assertEqual(result["file_integration"], "limited")
            self.assertIn("directory", " ".join(result["problems"]).lower())
        for args in (("update",), ("uninstall",), ("recover", "--rollback")):
            self.apply(*args, success=False)
        self.assertEqual(snapshot(self.home), before)
        self.assertEqual((output / "foreign").read_bytes(), b"keep this")
        output.rename(self.root / "preserved")
        (self.root / "original").rename(output)
        self.status("present")
        self.cli("uninstall")
        output.rename(self.root / "original")
        fixture.rename(output)

    def test_REQ_07_adopt_restored_file_after_preview_and_rollback(self):
        self.apply("install")
        rule = self.rule
        original = rule.read_bytes()
        self.replace(rule)
        inode = rule.stat().st_ino
        before = snapshot(self.home)
        self.status("limited")
        for args in (("update",), ("uninstall",), ("recover", "--rollback")):
            self.apply(*args, success=False)
        args = ("recover", "--adopt-restored", rule)
        preview = self.cli(*args)
        for text in (str(rule), "kern", hashlib.sha256(original).hexdigest(), "backup"):
            self.assertIn(text, preview)
        for answer in ("", "no\n"):
            self.cli(*args, "--apply", answer=answer)
        self.assertEqual(snapshot(self.home), before)
        self.apply(*args)
        self.assertEqual(rule.stat().st_ino, inode)
        self.assertEqual(rule.read_bytes(), original)
        after = snapshot(self.home)
        new_copies = [name for name in after.keys() - before.keys()
                      if name.startswith("profile/zustand/sicherungen/") and after[name] == (0o600, original)]
        self.assertEqual(len(new_copies), 1)
        self.assertEqual(after["profile/zustand/bestand.json"], before["profile/zustand/bestand.json"])
        self.status("present")
        self.status("present", bundled=True)
        self.cli("update")
        self.cli("uninstall")
        self.apply("recover", "--rollback")
        self.assertFalse(rule.exists())
        self.assertFalse((self.state / "bestand.json").exists())
        self.assertEqual((self.home / new_copies[0]).read_bytes(), original)

    def test_REQ_07_adopt_after_in_place_restore_then_update_and_uninstall(self):
        self.apply("install")
        rule = self.rule
        original, info = rule.read_bytes(), rule.stat()
        rule.write_bytes(b"local change")
        self.apply("update", success=False)
        rule.write_bytes(original)
        os.utime(rule, ns=(info.st_atime_ns, info.st_mtime_ns + 1000000000))
        self.status("limited")
        self.apply("recover", "--adopt-restored", rule)
        self.assertEqual(rule.stat().st_ino, info.st_ino)
        self.status("present")
        self.apply("update")
        self.apply("uninstall")
        self.status("uninstalled")

    def reject(self, *paths):
        args = [arg for path in paths for arg in ("--adopt-restored", path)]
        before = snapshot(self.home)
        self.apply("recover", *args, success=False)
        self.assertEqual(snapshot(self.home), before)

    def test_REQ_07_adoption_rejects_unmanaged_links_permissions_and_wrong_bytes(self):
        self.apply("install")
        rule = self.rule
        original = rule.read_bytes()
        for path in (rule, self.state / "bestand.json", self.journal, self.home / "projects/demo/PLAN.md",
                     self.home / "output", self.home / ".agents/skills/tagesstart", "AGENTS.md"):
            with self.subTest(path=path):
                self.reject(path)
        rule.write_bytes(b"X" * len(original))
        self.reject(rule)
        rule.write_bytes(original)
        rule.chmod(0o644)
        self.reject(rule)
        rule.chmod(0o600)
        other = self.root / "other"
        os.link(rule, other)
        self.reject(rule)
        rule.unlink()
        rule.symlink_to(other)
        self.reject(rule)
        self.assertTrue(rule.is_symlink())
        self.assertEqual(other.read_bytes(), original)
        rule.unlink()
        self.reject(rule)

    def test_REQ_07_batch_kept_and_replaced_files_before_and_after_rollback(self):
        module = self.module()
        self.apply("install", "--source", self.extra, "--module", "demo")
        skill = self.runtime / "modules/demo/en/skills/demo/SKILL.md"
        original = skill.read_bytes()
        modified = original + b"\nReviewed revision.\n"
        (module / "en/skills/demo/SKILL.md").write_bytes(modified)
        self.apply("update")
        self.replace(self.rule)
        self.replace(skill)
        self.reject(self.rule)
        self.reject(self.rule, self.rule)
        self.apply("recover", "--adopt-restored", self.rule, "--adopt-restored", skill)
        self.assertEqual(skill.read_bytes(), modified)
        self.status("present")
        test_recovery.Recovery.kill(self, "recover", "captured", skill, "--rollback")
        self.reject(self.rule)
        self.apply("recover", "--resume")
        self.assertEqual(skill.read_bytes(), original)
        self.status("present")
        for path in (skill, self.rule, self.rule):
            self.replace(path)
            self.status("limited")
            self.apply("recover", "--adopt-restored", path)
            self.status("present", bundled=True)
        self.apply("uninstall", "--module", "demo")
        self.status("present")
        self.assertFalse(skill.exists())

    def test_REQ_07_open_operations_never_adopt_even_matching_bytes(self):
        self.apply("install")
        test_recovery.Recovery.kill(self, "uninstall", "captured", self.home / ".agents/skills/tagesstart")
        rule = self.rule
        saved = self.root / "saved"
        rule.rename(saved)
        rule.write_bytes(saved.read_bytes())
        rule.chmod(0o600)
        self.reject(rule)
        for option in ("--resume", "--rollback"):
            self.apply("recover", option, success=False)
            self.assertEqual(rule.read_bytes(), saved.read_bytes())
            self.assertNotEqual(rule.stat().st_ino, saved.stat().st_ino)
        rule.rename(self.root / "replacement")
        saved.rename(rule)
        self.apply("recover", "--rollback")
        self.status("present")

    def test_REQ_07_adoption_rechecks_preview_and_backup_before_commit(self):
        self.apply("install")
        rule = self.rule
        self.replace(rule)

        def plan():
            return operations.restored_files.plan(operations.context(self.config, self.home), [str(rule)])

        planned = plan()
        self.replace(rule)
        before = snapshot(self.home)
        with self.assertRaisesRegex(ValueError, "changed since preview"):
            operations.execute(planned, self.config, self.home)
        self.assertEqual(snapshot(self.home), before)
        journal = self.journal.read_bytes()
        publish = operations.bestand.publish
        foreign = b"unrelated edit after backup"

        def change_before_exchange(*args, **kwargs):
            rule.write_bytes(foreign)
            return publish(*args, **kwargs)

        with patch.object(operations.bestand, "publish", side_effect=change_before_exchange):
            with self.assertRaisesRegex(ValueError, "changed"):
                operations.execute(plan(), self.config, self.home)
        self.assertEqual(self.journal.read_bytes(), journal)
        self.assertEqual(rule.read_bytes(), foreign)
        self.status("limited")

    def test_REQ_07_stale_adoption_does_not_create_or_populate_a_replaced_state_directory(self):
        self.apply("install")
        self.replace(self.rule)
        planned = operations.restored_files.plan(operations.context(self.config, self.home), [str(self.rule)])
        lock = self.state / "betrieb.lock"
        lock.rename(self.root / "parked")
        with self.assertRaises(FileNotFoundError):
            operations.execute(planned, self.config, self.home)
        self.assertFalse(lock.exists())
        (self.root / "parked").rename(lock)
        self.state.rename(self.root / "previous")
        for existing in (False, True):
            with self.subTest(existing=existing):
                if existing:
                    self.state.mkdir(exist_ok=True)
                    (self.state / "foreign").write_bytes(b"untouched")
                before = snapshot(self.home)
                with self.assertRaises((ValueError, OSError)):
                    operations.execute(planned, self.config, self.home)
                self.assertEqual(self.state.exists(), existing)
                self.assertEqual(snapshot(self.home), before)

    def test_REQ_07_adopted_identity_bound_for_activation_and_next_conflict(self):
        folder = self.module(requires={"runtime": [{"name": "python3", "min": "3.9"}]},
                             tools=[{"id": "tools", "source": "scripts"}],
                             mcp=[{"id": "local", "command": ["python3", "scripts/no-run.py"],
                                   "provides": ["tasks.read"]}])
        (folder / "scripts").mkdir()
        (folder / "scripts/no-run.py").write_text("raise SystemExit(181)\n")
        self.apply("install", "--source", self.extra, "--module", "demo")
        self.replace(self.rule)
        args = ("activate", "--module", "demo", "--entry", "mcp/local")
        self.apply(*args, success=False)
        self.apply("recover", "--adopt-restored", self.rule)
        self.apply(*args)
        self.assertTrue(self.inventory["activation"]["demo"]["mcp"]["local"])
        self.replace(self.rule)
        before = snapshot(self.home)
        for command in (("update",), ("uninstall",), ("recover", "--rollback"), (*args, "--disable")):
            self.apply(*command, success=False)
        self.assertEqual(snapshot(self.home), before)
        self.apply("recover", "--adopt-restored", self.rule)
        self.apply("recover", "--rollback")
        self.assertFalse(self.inventory["activation"]["demo"]["mcp"]["local"])
        self.status("present")

    def test_REQ_07_adoption_checks_actual_directory_at_each_write(self):
        self.apply("install")
        self.replace(self.rule)
        planned = operations.restored_files.plan(operations.context(self.config, self.home), [str(self.rule)])
        before = self.journal.read_bytes()
        for point in ("lock", "journal", "receipt", "copy"):
            with self.subTest(point=point):
                module, name = ((operations.bestand, "operation_lock") if point == "lock"
                                else (operations.sicher, "exclusive_file"))
                original = getattr(module, name)
                moved = []
                saved = self.root / "saved"

                def exchange(path, *args, **kwargs):
                    target = ("lock" if point == "lock" else "journal" if path.name.startswith("journal-")
                              else "copy" if path.suffix == ".file" else "receipt")
                    if point == target and not moved:
                        directory = path if point == "lock" else path.parent
                        directory.rename(saved)
                        directory.mkdir()
                        (directory / "foreign").write_bytes(b"untouched")
                        moved.append(directory)
                    return original(path, *args, **kwargs)

                try:
                    with patch.object(module, name, side_effect=exchange):
                        with self.assertRaises((OSError, ValueError)):
                            operations.execute(planned, self.config, self.home)
                    self.assertEqual(len(moved), 1)
                    self.assertEqual(list(moved[0].iterdir()), [moved[0] / "foreign"])
                    self.assertEqual((moved[0] / "foreign").read_bytes(), b"untouched")
                finally:
                    if moved:
                        moved[0].rename(self.root / point)
                        saved.rename(moved[0])
                self.assertEqual(self.journal.read_bytes(), before)

    def test_REQ_07_adoption_rechecks_directory_before_creating_a_backup(self):
        self.apply("install")
        self.replace(self.rule)
        planned = operations.restored_files.plan(operations.context(self.config, self.home), [str(self.rule)])
        base = planned["base"]
        saved = self.root / "relocated"
        before = snapshot(base)
        original = operations.sicher.check_directory_id

        def relocate(fd, expected):
            original(fd, expected)
            if expected == planned["directories"][base] and not saved.exists():
                base.rename(saved)
                base.mkdir()
                (base / "foreign").write_bytes(b"untouched")

        with patch.object(operations.sicher, "check_directory_id", side_effect=relocate):
            with self.assertRaises((ValueError, OSError)):
                operations.execute(planned, self.config, self.home)
        self.assertEqual(list(base.iterdir()), [base / "foreign"])
        self.assertEqual((base / "foreign").read_bytes(), b"untouched")
        self.assertEqual(snapshot(saved), before)

    def test_REQ_07_adoption_rechecks_open_file_before_writing_data(self):
        self.apply("install")
        self.replace(self.rule)
        planned = operations.restored_files.plan(operations.context(self.config, self.home), [str(self.rule)])
        base = planned["base"]
        before = operations.bestand.read_snapshot(self.journal)
        rule = operations.bestand.read_snapshot(self.rule)
        original = os.open
        for point in ("copy", "receipt", "journal", "file"):
            with self.subTest(point=point):
                saved = self.root / ("moved-" + point)
                created = []

                def relocate(name, flags, *args, **kwargs):
                    fd = original(name, flags, *args, **kwargs)
                    if not created and flags & os.O_CREAT and flags & os.O_EXCL:
                        path = base / name
                        kind = ("journal" if path.name.startswith("journal-") else
                                "copy" if path.suffix == ".file" else "receipt")
                        if kind == point or (kind == "copy" and point == "file"):
                            created.append(path)
                            if point == "file":
                                path.rename(saved)
                                path.write_bytes(b"foreign")
                            else:
                                base.rename(saved)
                                base.mkdir()
                                (base / "foreign").write_bytes(b"untouched")
                    return fd

                with patch.object(os, "open", side_effect=relocate):
                    with self.assertRaises((ValueError, OSError)):
                        operations.execute(planned, self.config, self.home)
                self.assertEqual(len(created), 1)
                if point == "file":
                    self.assertEqual(created[0].read_bytes(), b"foreign")
                    reserved = saved
                else:
                    self.assertEqual(list(base.iterdir()), [base / "foreign"])
                    self.assertEqual((base / "foreign").read_bytes(), b"untouched")
                    base.rename(self.root / ("replacement-" + point))
                    saved.rename(base)
                    reserved = created[0]
                self.assertEqual(operations.bestand.read_snapshot(self.journal), before)
                self.assertEqual(operations.bestand.read_snapshot(self.rule), rule)
                self.assertEqual(reserved.stat().st_size, 0)
                self.assertEqual(reserved.stat().st_mode & 0o777, 0o600)
        self.status("limited")
        self.apply("recover", "--adopt-restored", self.rule)
        self.status("present")

    def test_REQ_07_adoption_keeps_previous_journal_when_candidate_swapped(self):
        self.apply("install")
        self.replace(self.rule)
        planned = operations.restored_files.plan(operations.context(self.config, self.home), [str(self.rule)])
        before = self.journal.read_bytes()
        publish = operations.bestand.publish
        replacements = []

        def intervene(*args, prepared, **kwargs):
            def after_checks(snapshot):
                prepared(snapshot)
                slot = next(path for path in planned["base"].glob("journal-*.json")
                            if path.stat().st_ino == snapshot[1][1])
                slot.rename(self.root / "proposed")
                slot.write_bytes(b"foreign")
                replacements.append(slot)
            return publish(*args, prepared=after_checks, **kwargs)

        with patch.object(operations.bestand, "publish", side_effect=intervene):
            with self.assertRaises((OSError, ValueError)):
                operations.execute(planned, self.config, self.home)
        self.assertEqual(len(replacements), 1)
        self.assertEqual(self.journal.read_bytes(), before)
        self.assertEqual(replacements[0].read_bytes(), b"foreign")

    def exchange_at_commit(self, mode):
        self.apply("install")
        self.replace(self.rule)
        planned = operations.restored_files.plan(operations.context(self.config, self.home), [str(self.rule)])
        before = operations.bestand.read_snapshot(self.journal)
        method = operations.sicher.exchange_move_at
        saved = self.root / "parked"
        exchanges = []
        observed = {}

        def intervene(source, slot_name, destination, live_name):
            if not exchanges:
                slot = planned["base"] / slot_name
                path = self.journal if mode == "live" else slot
                path.rename(saved)
                if mode == "link":
                    path.symlink_to(saved)
                else:
                    path.write_bytes(saved.read_bytes() if mode == "identical" else b"foreign")
                observed.update(path=path, stamp=operations.token(path), slot=slot)
            exchanges.append(True)
            return method(source, slot_name, destination, live_name)

        with patch.object(operations.sicher, "exchange_move_at", side_effect=intervene):
            with self.assertRaises((ValueError, OSError)):
                operations.execute(planned, self.config, self.home)
        self.assertEqual(operations.token(observed["path"]), observed["stamp"])
        self.assertEqual(len(exchanges), 2)
        if mode == "live":
            self.assertEqual(self.journal.read_bytes(), b"foreign")
            self.assertEqual(operations.bestand.read_snapshot(saved), before)
            self.journal.rename(self.root / "foreign")
            saved.rename(self.journal)
        else:
            self.assertEqual(operations.bestand.read_snapshot(self.journal), before)
            if mode == "link":
                self.assertEqual(observed["slot"].readlink(), saved)
            elif mode == "identical":
                self.assertEqual(observed["slot"].read_bytes(), saved.read_bytes())
            else:
                self.assertEqual(observed["slot"].read_bytes(), b"foreign")
        self.status("limited")
        self.apply("recover", "--adopt-restored", self.rule)
        self.status("present")

    def test_REQ_07_journal_exchange_restores_previous_after_foreign_file(self):
        self.exchange_at_commit("file")

    def test_REQ_07_journal_exchange_restores_previous_after_identical_file(self):
        self.exchange_at_commit("identical")

    def test_REQ_07_journal_exchange_restores_previous_after_link(self):
        self.exchange_at_commit("link")

    def test_REQ_07_journal_exchange_returns_foreign_live_object(self):
        self.exchange_at_commit("live")

    def test_REQ_07_journal_exchange_stops_if_object_changes_again(self):
        self.apply("install")
        self.replace(self.rule)
        planned = operations.restored_files.plan(operations.context(self.config, self.home), [str(self.rule)])
        exchange = operations.sicher.exchange_move_at
        read = operations.bestand.read_snapshot
        before = read(self.journal)
        swaps = []
        saved = self.root / "first"

        def intervene(source, slot_name, destination, live_name):
            slot = planned["base"] / slot_name
            if not swaps:
                slot.rename(self.root / "proposal")
                slot.write_bytes(b"first replacement")
            swaps.append(slot)
            return exchange(source, slot_name, destination, live_name)

        def change_again(path, *args, **kwargs):
            result = read(path, *args, **kwargs)
            if swaps and path == swaps[0] and not saved.exists():
                self.journal.rename(saved)
                self.journal.write_bytes(b"second replacement")
            return result

        with patch.object(operations.sicher, "exchange_move_at", side_effect=intervene), \
                patch.object(operations.bestand, "read_snapshot", side_effect=change_again):
            with self.assertRaisesRegex(ValueError, "changed again"):
                operations.execute(planned, self.config, self.home)
        self.assertEqual(len(swaps), 1)
        self.assertEqual(read(swaps[0]), before)
        self.assertEqual(saved.read_bytes(), b"first replacement")
        self.assertEqual(self.journal.read_bytes(), b"second replacement")
        self.status("limited")

    def test_REQ_07_adoption_receipt_and_private_copy_required(self):
        self.apply("install")
        self.replace(self.rule)
        self.apply("recover", "--adopt-restored", self.rule)
        original = self.journal.read_bytes()
        journal = json.loads(original)
        record = next(row for row in journal["steps"] if row["path"] == str(self.rule))
        ref = record["restored"]["prepared"]
        base = self.state / "sicherungen" / journal["id"]
        prefix = "restored-" + ref["id"] + "-*"
        for evidence in (next(base.glob(prefix + ".file")), next(base.glob(prefix + ".json"))):
            data = evidence.read_bytes()
            evidence.write_bytes(b"corrupt")
            self.status("limited")
            self.apply("recover", "--rollback", success=False)
            self.apply("update", success=False)
            evidence.write_bytes(data)
        self.status("present")
        self.replace(self.rule)
        ref["stamp"] = operations.token(self.rule)
        write_json(self.journal, journal)
        self.status("limited", bundled=True)
        self.apply("uninstall", success=False)
        self.apply("recover", "--rollback", success=False)
        ref["id"] = "../invalid"
        write_json(self.journal, journal)
        self.reject(self.rule)
        self.journal.write_bytes(original)
        self.apply("recover", "--adopt-restored", self.rule)
        self.apply("recover", "--rollback")

    def test_REQ_06_crash_on_either_side_of_adoption_exchange(self):
        self.apply("install")
        other = self.home / ".claude/CLAUDE.md"
        self.replace(self.rule)
        self.replace(other)
        before = self.journal.read_bytes()
        # The child exits at the actual atomic exchange, without running cleanup.
        program = """
import os, sys
sys.path.insert(0, sys.argv[1])
import recover, safe_files
exchange = safe_files.exchange_move_at
def crash(*args):
    if sys.argv[2] == 'after':
        exchange(*args)
    os._exit(73)
safe_files.exchange_move_at = crash
sys.exit(recover.main(sys.argv[3:]))
"""
        for when in ("before", "after"):
            result = subprocess.run(
                [sys.executable, "-B", "-c", program, str(PACKAGE / "scripts"), when,
                 "--config", str(self.config), "--home", str(self.home), "--adopt-restored",
                 str(self.rule), "--adopt-restored", str(other), "--apply"],
                cwd=self.root, env=dict(os.environ, HOME=str(self.home)), input="yes\n", text=True,
                timeout=60, capture_output=True)
            self.assertEqual(result.returncode, 73, result.stderr)
            if when == "before":
                self.assertEqual(self.journal.read_bytes(), before)
                self.status("limited")
                self.apply("update", success=False)
        self.assertNotEqual(self.journal.read_bytes(), before)
        self.status("present")
        self.apply("recover", "--rollback")
        self.assertFalse(self.rule.exists())
        self.assertFalse(other.exists())
