"""Boundary cases from section 13 of the project layout."""
import json
import os
import unicodedata

from coding_case import MODULE, ProjectCase
from test_coding_gates import BehaviorCase, CODE, PLAN


class Measurement(ProjectCase):
    def info(self):
        return json.loads(self.run_cli("fingerprint"))

    def test_req_13_normalization_and_unicode_follow_git(self):
        self.write(".gitattributes", "*.txt text eol=lf\n")
        name = "Übergabe.txt"
        self.write(name, b"one\r\ntwo\r\n")
        result = self.info()
        self.assertIn("Git normalizes", str(result["warnings"]))
        self.commit("normalized")
        self.assertEqual(self.info()["fingerprint"], result["fingerprint"])
        self.write(name, b"one\ntwo\n")
        self.assertEqual(self.info()["fingerprint"], result["fingerprint"])
        self.assertFalse(self.info()["warnings"])
        recorded = self.git("ls-files", "-z", "--", name).strip("\0")
        self.assertEqual(unicodedata.normalize("NFC", recorded), name)
        self.git("config", "core.filemode", "false")
        (self.project / name).chmod(0o755)
        self.assertIn("Git mode differs", str(self.info()["warnings"]))

    def test_req_13_submodule_dirty_and_committed_gitlink(self):
        sub = self.project / "sub"
        sub.mkdir()
        self.git("-C", "sub", "init", "-q")
        self.write("sub/file", "one")
        self.git("-C", "sub", "add", "file")
        self.git("-C", "sub", "commit", "-qm", "first")
        self.git("add", "sub")
        first = self.info()
        self.write("sub/file", "two")
        self.assertIn("submodule", self.run_cli("fingerprint", ok=False))
        self.git("-C", "sub", "add", "file")
        self.git("-C", "sub", "commit", "-qm", "second")
        self.assertNotEqual(first["fingerprint"]["code"], self.info()["fingerprint"]["code"])

    def test_req_13_batches_are_complete_beyond_two_chunk_boundaries(self):
        for i in range(300):
            self.write(f"dir/{i:04d}.py", "initial")
        fp = self.info()["fingerprint"]
        for i in (0, 127, 128, 256, 299):
            self.write(f"dir/{i:04d}.py", "updated")
            self.assertNotEqual(fp, self.info()["fingerprint"])
            self.write(f"dir/{i:04d}.py", "initial")
        self.assertEqual(self.info()["fingerprint"], fp)

    def test_req_16_resume_response_has_exact_schema(self):
        expected = '{"last_verified":"S1","next_open":"S2"}'
        script = MODULE / "scripts/resume_check.py"
        self.run_cli("--expected", expected, stdin=expected, script=script)
        for value in ('{"last_verified":"S2","next_open":"S1"}', '{"next_open":"S2"}',
                      '{"last_verified":"S1","next_open":"S1","next_open":"S2"}', "not json"):
            self.run_cli("--expected", expected, stdin=value, script=script, ok=False)


class Assessment(BehaviorCase):
    def test_req_14_junit_names_survive_refactoring_while_comments_do_not(self):
        tool = """import sys
from pathlib import Path
from value import value
name = Path('tests/label').read_text().splitlines()[0]
failed = value() != 2
outcome = '<failure message="missing result"/>' if failed else ''
xml = f'<testsuite tests="1" failures="{int(failed)}"><testcase file="tests/label" name="{name}">{outcome}</testcase></testsuite>'
Path(sys.argv[1]).write_text(xml)
sys.exit(int(failed))
"""
        command = "python3 report.py {junit}"
        self.write(CODE, "def value(): return 1\n")
        self.write("report.py", tool)
        self.commit("existing program")
        self.setup_plan(commands=(command, command))
        self.write("tests/label", "REQ-01 dynamically named test\n")
        self.red()
        self.run_cli("check", CODE)
        self.write(CODE, "def value(): return 2\n")
        self.run_cli("suite")
        self.status("in Arbeit", "erledigt")
        self.git("add", "--", ".")
        self.run_cli("commit")
        self.commit("green")
        self.write(PLAN, self.read(PLAN).replace("\n\n### Freigaben", "\n| S2 | Umbau | | Refactoring | nein | | in Arbeit |\n\n### Freigaben"))
        self.write(CODE, "def value():\n    return 2\n")
        for label, valid in (("renamed\n# REQ-01", False), ("renamed REQ-010", False), ("new REQ-01", True)):
            self.write("tests/label", label)
            self.run_cli("suite")
            self.git("add", "--", ".")
            self.run_cli("commit", ok=valid)

    def test_req_15_tenth_7_suite_command_change_before_and_after_staging(self):
        self.done()
        self.write(PLAN, self.read(PLAN).replace("Testbefehl: python3", "Testbefehl: /usr/bin/python3"))
        self.run_cli("commit")
        self.git("add", "--", PLAN)
        self.run_cli("commit", ok=False)
        self.run_cli("suite")
        self.git("add", "--", ".")
        self.run_cli("commit")

    def test_req_15_multiple_steps_and_new_requirements_after_anchor(self):
        self.ready()
        self.commit("first change")
        actual = self.read(PLAN)
        self.write(PLAN, actual.replace("\n\n### Offene Entscheidungen", "\n| REQ-02 | Zweite | Neu |\n\n### Offene Entscheidungen")
                   .replace("REQ-01 | Verhalten", "REQ-01, REQ-02 | Verhalten"))
        self.run_cli("check", CODE, ok=False)
        self.run_cli("red", "REQ-02", "--expected", "missing", ok=False)
        self.write(PLAN, actual.replace("| in Arbeit |", "| erledigt |").replace(
            "\n\n### Freigaben", "\n| S2 | Umbau | | Refactoring | nein | | erledigt |\n\n### Freigaben"))
        self.git("add", "--", ".")
        self.run_cli("commit", ok=False)

    def test_req_15_existing_file_and_parent_symlink_around_evidence_are_rejected(self):
        self.baseline()
        outside = self.root / "other"
        outside.mkdir()
        os.symlink(outside, self.project / ".aios/belege")
        self.run_cli("suite", ok=False)
        self.assertFalse(list(outside.iterdir()))

    def test_req_15_config_both_versions_on_move_and_reclassifying_change(self):
        self.done()
        self.write(".aios/config.json", '{"aios-coding": {"paths": {"docs": ["value.py"]}}}')
        self.git("add", "--", ".aios/config.json")
        self.write(CODE, "def value(): return 2\n")
        self.run_cli("suite")
        self.git("add", "--", ".")
        self.run_cli("commit", ok=False)

    def test_req_15_code_needs_previous_green_for_refactoring_and_setup_needs_no_req(self):
        self.baseline(kind="Refactoring")
        self.run_cli("check", CODE, ok=False)
        self.write(PLAN, self.read(PLAN).replace("Refactoring", "Einrichtung"))
        self.run_cli("check", CODE, ok=False)
        self.write(PLAN, self.read(PLAN).replace("REQ-01 | Einrichtung", " | Einrichtung"))
        self.run_cli("check", CODE)
