import hashlib
import json
import os

from coding_case import ProjectCase


class GitTests(ProjectCase):
    def fingerprint(self):
        return json.loads(self.run_cli("fingerprint"))["fingerprint"]

    def test_req_13_published_fingerprint_mode_and_path(self):
        self.write("src/export.py", 'print("ok")\n').chmod(0o755)
        self.write("tests/test_export.py", 'def test_req_01():\n    assert True\n')
        fp = self.fingerprint()
        self.assertEqual(fp["total"], "sha256:058becb695af3ba635edf7eb5ecdc69eb15212611eba438fbc44bc231e04ff1e")
        self.commit()
        self.assertEqual(self.fingerprint(), fp)
        (self.project / "src/export.py").chmod(0o644)
        self.assertEqual(self.fingerprint()["code"],
                         "sha256:29bfce2e0339edaf85a113fcbc4d2cf581cc751ea693514bc01635d73a7a58cb")
        self.git("config", "core.filemode", "false")
        self.assertEqual(self.fingerprint(), fp)

    def test_req_13_symlinks_raw_git_names_ignored_deleted_in_index_and_working_tree(self):
        self.write(".gitignore", "*.ignore\n")
        self.write("a\tλ\n.txt", "a")
        os.symlink("target", self.project / "link")
        self.commit()
        baseline = self.fingerprint()
        self.write("readme.md", "doc")
        self.write("temp.ignore", "ignored")
        self.write("prototyp/x", "experiment")
        self.write(".aios/belege/detail", "report")
        self.assertEqual(self.fingerprint(), baseline)
        self.write("a\tλ\n.txt", "b")
        self.git("add", "--", "a\tλ\n.txt")
        self.assertNotEqual(self.fingerprint()["code"], baseline["code"])
        self.write("a\tλ\n.txt", "a")
        before = (self.project / ".git/index").read_bytes()
        self.assertEqual(self.fingerprint(), baseline)
        self.assertEqual((self.project / ".git/index").read_bytes(), before)
        (self.project / "a\tλ\n.txt").unlink()
        (self.project / "link").unlink()
        self.assertEqual(self.fingerprint()["code"], "sha256:" + hashlib.sha256(b"").hexdigest())

    def test_req_13_config_index_priority_globs_directories_and_case(self):
        self.write("module/a.md", "runtime")
        self.write("other/a.md", "doc")
        self.write("other/a.MD", "code")
        self.write("spec/a.py", "test")
        self.write("nested/pyproject.toml", "build")
        self.commit()
        fp = self.fingerprint()
        self.write(".aios/config.json", json.dumps({"aios-coding": {
            "paths": {"code": ["module/**"], "test": ["other/*"]}, "contracts": "spec"}}))
        self.assertEqual(self.fingerprint(), fp)
        self.git("add", "--", ".aios/config.json")
        new = self.fingerprint()
        self.assertNotEqual(new["test"], fp["test"])
        self.assertNotEqual(new["code"], fp["code"])
        self.assertNotEqual(new["contract"], fp["contract"])
        self.assertEqual(new["build"], fp["build"])
        for bad in ("..", "/tmp", "a/../b", ".", ".", ".git/x", ".aios/PLAN.md", "prototyp"):
            self.write(".aios/config.json", json.dumps({"aios-coding": {"evidence": bad}}))
            self.git("add", "--", ".aios/config.json")
            self.run_cli("fingerprint", ok=False)

    def test_req_12_start_rejects_dirty_code_build_test_contract_and_keeps_plan(self):
        original = "# Plan\n\nExisting text.\n"
        self.write(".aios/PLAN.md", original)
        for path in ("src/app", "tests/app", "package.json", ".aios/contracts/example.md"):
            f = self.write(path, "change")
            self.run_cli("start", "--language", "de", ok=False)
            self.assertEqual(self.read(".aios/PLAN.md"), original)
            f.unlink()
        self.run_cli("start", "--language", "de")
        self.assertTrue(self.read(".aios/PLAN.md").startswith(original))
        self.assertIn("Basis: leer", self.read(".aios/PLAN.md"))
        self.assertIn("Modus: aios-coding", self.read(".aios/PLAN.md"))
        self.assertTrue((self.project / ".aios/NOTIZEN.md").is_file())
        once = self.read(".aios/PLAN.md")
        self.run_cli("start", "--language", "de")
        self.assertEqual(self.read(".aios/PLAN.md"), once)
        self.write(".aios/NOTES.md", "conflict")
        self.run_cli("start", "--language", "de", ok=False)

    def test_req_12_start_en_and_unchanged_short_base(self):
        self.write("main.py", "pass\n")
        self.commit()
        base = self.git("rev-parse", "--short", "HEAD")
        output = self.run_cli("start", "--language", "en")
        self.assertIn(base, output)
        self.assertIn("Mode: aios-coding", self.read(".aios/PLAN.md"))
        self.assertIn("Base: " + base, self.read(".aios/PLAN.md"))
        self.assertTrue((self.project / ".aios/NOTES.md").is_file())

    def test_req_13_start_never_follows_escaped_links(self):
        outside = self.root / "external"
        outside.mkdir()
        (outside / "PLAN.md").write_text("unchanged")
        os.symlink(outside, self.project / ".aios")
        self.run_cli("start", "--language", "de", ok=False)
        self.assertEqual((outside / "PLAN.md").read_text(), "unchanged")
        self.assertFalse((outside / "NOTIZEN.md").exists())
