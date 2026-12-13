"""Public installer boundaries for binary attachments and registry-only switches."""
import json

from test_module_lifecycle import ModuleCase, snapshot, write_json


class ModuleAdditions(ModuleCase):
    def install_demo(self, *args, success=True):
        return self.apply("install", "--source", self.extra, "--module", "demo", *args, success=success)

    def test_req_18_font(self):
        skill = self.module() / "en/skills/demo"
        font = skill / "type.woff2"
        original = b"wOF2" + b"\xff\x00" * 8000
        font.write_bytes(original)
        self.apply("install")
        core = snapshot(self.runtime / "modules/kern")
        out = self.apply("update", "--source", self.extra, "--module", "demo")
        self.assertIn("missing reference to type.woff2", out)
        for client in (".claude", ".agents"):
            self.assertEqual((self.home / client / "skills/demo/type.woff2").read_bytes(), original)
        target = self.runtime / "modules/demo/en/skills/demo/type.woff2"
        self.apply("uninstall", "--module", "demo")
        self.assertFalse(target.exists())
        self.apply("recover", "--rollback")
        self.assertEqual(target.read_bytes(), original)
        target.write_bytes(original + b"local")
        for action in ("update", "uninstall"):
            self.apply(action, "--module", "demo", success=False)
            self.assertEqual(target.read_bytes(), original + b"local")
        self.assertEqual(core, snapshot(self.runtime / "modules/kern"))

    def test_req_18_text(self):
        for leaf, data, error in (("bad.md", b"wOF2\xff", "UTF-8"),
                                  ("bad.woff2", b"other\xff", "WOFF2"),
                                  ("bad.woff2", None, "Symlink")):
            with self.subTest(leaf=leaf, error=error):
                path = self.module() / "en/skills/demo" / leaf
                if data is None:
                    path.unlink()
                    path.symlink_to(self.config)
                else:
                    path.write_bytes(data)
                out = self.install_demo(success=False)
                self.assertIn(error, out)
                self.assertIn(leaf, out)
                self.assertFalse(self.runtime.exists())
                if path.is_file() and not path.is_symlink() and leaf.endswith(".md"):
                    path.unlink()

    def switches(self, name="demo", **options):
        folder = self.module(name,
            hooks=[{"id": "signal", "event": ["stop", "subagent-stop", "notification"],
                    "script": "signal.py", "on_error": "warn", "timeout_seconds": 2}],
            statuslines=[{"id": "line", "script": "line.py", "timeout_seconds": 2}], **options)
        for leaf in ("line.py", "signal.py"):
            (folder / leaf).write_text("raise SystemExit(99)\n")
        return folder

    def toggle(self, entry, *args, module="demo", success=True):
        return self.apply("activate", "--module", module, "--entry", entry, *args, success=success)

    def test_req_18_switches(self):
        folder = self.switches()
        self.switches("neighbor")
        out = self.install_demo("--module", "neighbor")
        self.assertIn("statuslines/line: off", out)
        self.assertIn("notification unsupported in codex", out)
        self.assertIn("statusline unsupported in codex", out)
        self.assertNotIn("statuslines", self.inventory["activation"]["kern"])
        before = snapshot(self.home)
        args = ("--module", "demo", "--entry", "statuslines/line")
        self.cli("activate", *args, "--apply", answer="no\n")
        self.assertEqual(before, snapshot(self.home))
        self.assertIn("registry only", self.toggle("statuslines/line"))
        self.assertIn("collision", self.toggle("statuslines/line", module="neighbor", success=False))
        out = self.toggle("hooks/signal")
        self.assertIn("codex: Stop, SubagentStop", out)
        self.assertIn("claude-code: Stop, SubagentStop, Notification", out)
        self.assertIn("notification unsupported in codex", out)
        enabled = self.inventory["activation"]
        self.assertTrue(enabled["demo"]["statuslines"]["line"])
        self.assertTrue(enabled["demo"]["hooks"]["signal"])
        self.toggle("statuslines/line", "--disable")
        self.assertTrue(self.inventory["activation"]["demo"]["hooks"]["signal"])
        self.apply("recover", "--rollback")
        self.assertEqual(enabled, self.inventory["activation"])
        (folder / "line.py").write_text("raise SystemExit(98)\n")
        self.apply("update")
        self.assertFalse(self.inventory["activation"]["demo"]["statuslines"]["line"])
        self.assertFalse(self.inventory["activation"]["demo"]["hooks"]["signal"])
        self.apply("recover", "--rollback")
        self.assertEqual(enabled, self.inventory["activation"])
        self.assertIn("present", self.cli("setup_status", "--json"))
        self.assertFalse((self.home / ".claude/settings.json").exists())
        self.assertFalse((self.home / ".codex/hooks.json").exists())

    def test_req_18_unsupported(self):
        folder = self.switches(clients=["codex"])
        source = folder / "modul.json"
        value = json.loads(source.read_text())
        value["hooks"][0]["event"] = "notification"
        write_json(source, value)
        self.install_demo()
        current = snapshot(self.home)
        for entry in ("statuslines/line", "hooks/signal", "statuslines/missing"):
            self.toggle(entry, success=False)
            self.assertEqual(snapshot(self.home), current)

    def test_req_18_setup(self):
        self.switches(requires={"runtime": [{"name": "python3"}]},
                      setup=[{"id": "init", "command": ["python3", "-c", "pass"]}])
        self.install_demo()
        self.assertIn("finish setup", self.toggle("statuslines/line", success=False))
        self.toggle("setup/init")
        self.toggle("statuslines/line")
        self.assertIn("Disable dependent", self.toggle("setup/init", "--disable", success=False))
        self.toggle("statuslines/line", "--disable")
        self.toggle("setup/init", "--disable")

    def test_req_18_invalid(self):
        for field, update, error in (
                ("statuslines", {"script": "absent.py"}, "missing"),
                ("statuslines", {"script": "../outside"}, "script"),
                ("statuslines", {"script": "signal.py"}, "Overlapping"),
                ("statuslines", {"timeout_seconds": 0}, "timeout_seconds"),
                ("statuslines", None, "Duplicate"),
                ("hooks", {"event": ["stop", "before-commit"]}, "event"),
                ("hooks", {"event": ["notification", "notification"]}, "event"),
                ("hooks", {"event": []}, "event"),
                ("hooks", {"event": "unmapped"}, "event")):
            with self.subTest(update=update):
                source = self.switches() / "modul.json"
                value = json.loads(source.read_text())
                if update:
                    value[field][0].update(update)
                else:
                    value[field].append({**value[field][0], "script": "other.py"})
                write_json(source, value)
                self.assertIn(error.lower(), self.install_demo(success=False).lower())
                self.assertFalse(self.runtime.exists())
