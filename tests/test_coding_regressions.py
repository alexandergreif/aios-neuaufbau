"""Regression cases for issues observed while building the optional module."""
import json
from coding_case import ProjectCase
from test_coding_gates import BAD, BehaviorCase, CODE, CONTRACT, GOOD, PLAN, REQ, SUITE, TEST, TESTS

REPORT = ".aios/belege/uebergabe.md"


class Regressions(BehaviorCase):
    def test_req_14_existing_file_must_not_hide_wrong_value(self):
        self.setup_plan(contract="ja")
        self.write(".aios/contracts/REQ-01-result.md", CONTRACT)
        self.write(TEST, TESTS)
        # Keep the path and test fixed. Only the return value changes.
        for source, expected in ((GOOD, "green"), (BAD, "red"), (GOOD, "green")):
            with self.subTest(source=source):
                self.write(CODE, source)
                self.run_cli("test", "REQ-01", ok=expected == "green")
                evidence = self.json(REQ + "test.json")
                self.assertEqual(evidence["result"], expected)
                self.assertEqual(evidence["names"], ["test_req_01_value"])
                self.assertEqual(evidence["tests_failed"], ["test_req_01_value"] if expected == "red" else [])

    def test_req_14_complete_duplicate_junit_name_with_missing_file(self):
        self.write("emit.py", """from pathlib import Path
import sys
case = '<testcase name="test_req_01_result"{}><failure message="missing result"/></testcase>'
known = case.format(' file="tests/one.py"')
unknown = case.format('')
tests = {"both": known + unknown, "one": known, "two": unknown}[sys.argv[1]]
Path(sys.argv[2]).write_text(f'<testsuite tests="{tests.count("<testcase")}">{tests}</testsuite>')
sys.exit(1)
""")
        self.commit("local runner")
        one = "python3 emit.py one {junit}"
        two = "python3 emit.py two {junit}"
        for command in ("python3 emit.py both {junit}", one + " && " + two, two + " && " + one):
            with self.subTest(command=command):
                self.setup_plan(commands=(command, command))
                self.write("tests/one.py", "# first class\n")
                self.write("tests/two.py", "# second class, same method name\n")
                self.red()
                self.assertEqual(set(self.json(".aios/belege/REQ-01/red.json")["test_files"]),
                                 {"tests/one.py", "tests/two.py"})
                (self.project / "tests/two.py").unlink()
                self.run_cli("check", CODE, ok=False)

    def test_req_14_complete_parts_do_not_share_temporary_home(self):
        import runners
        self.write("emit.py", """from pathlib import Path
import sys
marker = Path.home() / "previous"
if marker.exists():
    sys.exit(7)
marker.write_text("written by this part")
Path(sys.argv[1]).write_text('<testsuite tests="1"><testcase name="verified"/></testsuite>')
""")
        part = "python3 emit.py {junit}"
        result = runners.run(self.project, part + " && " + part)
        self.assertEqual(result["error"], "")
        self.assertEqual(result["tests_run"], 2)

    def test_req_14_complete_unittest_detects_silent_early_return(self):
        import runners
        self.write(TEST, """import unittest
class Sample(unittest.TestCase):
    def test_req_01_first(self): pass
    def test_req_01_second(self): self.fail("unobserved")
def load_tests(loader, tests, pattern):
    class Aborted(unittest.TestSuite):
        def run(self, result, debug=False):
            next(iter(self)).run(result)
            return result
    return Aborted(loader.loadTestsFromTestCase(Sample))
""")
        result = runners.run(self.project, "python3 -m unittest discover -s tests")
        self.assertEqual(result["tests_run"], 1)
        self.assertTrue(result["error"])

    def test_req_14_dynamic_test_needs_method_and_test_case_files(self):
        helper = "tests/test_helper.py"
        self.baseline()
        self.write(helper, "def verify(case):\n    case.fail('missing result')\n")
        self.write(TEST, """import unittest
from test_helper import verify
class Dynamic(unittest.TestCase):
    pass
setattr(Dynamic, "test_req_" + "01_state", verify)
""")
        self.red()
        red = self.json(".aios/belege/REQ-01/red.json")
        self.assertEqual(set(red["test_files"]), {TEST, helper})
        for path in (TEST, helper):
            original = self.read(path)
            (self.project / path).unlink()
            self.run_cli("check", CODE, ok=False)
            self.write(path, original)
            self.run_cli("check", CODE)

    def test_req_14_removed_red_test_before_first_write(self):
        self.baseline()
        self.red()
        (self.project / TEST).unlink()
        self.run_cli("check", CODE, ok=False)
        self.write(TEST, TESTS + "# still present\n")
        self.run_cli("check", CODE)
        self.run_cli("handover", ok=False)
        self.assertIn("Testdateien geändert", self.read(REPORT))

    def test_req_15_removed_red_test_in_first_code_commit_even_if_suite_green(self):
        self.ready()
        (self.project / TEST).rename(self.project / "tests/test_renamed.py")
        self.run_cli("suite")
        self.git("add", "--", ".")
        self.assertIn("Missing red test file", self.run_cli("commit", ok=False))
        (self.project / "tests/test_renamed.py").rename(self.project / TEST)
        self.write(TEST, TESTS + "# adjusted\n")
        self.run_cli("suite")
        self.git("add", "--", ".")
        self.run_cli("commit")

    def assert_recorded_path_blocks_both_gates(self):
        reason = "Missing red test file or wrong class:"
        self.assertIn(reason, self.run_cli("check", CODE, ok=False))
        # Prepare a green tree independently of the already blocked write.
        self.write(CODE, GOOD)
        self.run_cli("suite")
        suite = self.json(SUITE)
        self.assertEqual((suite["result"], suite["tests_run"]), ("green", 1))
        self.git("add", "--", CODE, "tests", ".aios")
        self.assertIn(reason, self.run_cli("commit", ok=False))

    def test_req_15_recorded_path_is_a_symlink_to_a_working_test(self):
        self.baseline()
        self.red()
        self.run_cli("check", CODE)
        current = self.project / TEST
        moved = current.with_name("source_of_test.py")
        current.rename(moved)
        current.symlink_to(moved.name)
        self.assert_recorded_path_blocks_both_gates()

    def test_req_15_recorded_path_has_the_wrong_class(self):
        self.baseline()
        self.red()
        self.run_cli("check", CODE)
        self.write("info.md", "a document\n")
        self.git("add", "--", "info.md")
        record = self.json(REQ + "red.json")
        record["test_files"] = {"info.md": self.git("hash-object", "info.md")}
        self.write(REQ + "red.json", json.dumps(record))
        self.assert_recorded_path_blocks_both_gates()

    def test_req_14_contradictory_evidence_fails_closed(self):
        self.ready()
        leaf = ".aios/belege/REQ-01/red.json"
        original = self.json(leaf)
        for edit in ({"tests_failed": ["test_req_01_never_ran"]}, {"created": "not a time"},
                     {"error": "test attempt failed"}, {"test_files": {"../other": "a" * 40}},
                     {"fingerprint": dict(original["fingerprint"], total="sha256:" + "1" * 64)}):
            self.write(leaf, json.dumps(dict(original, **edit)))
            with self.subTest(field=next(iter(edit))):
                self.run_cli("check", CODE, ok=False)

    def test_req_14_signal_killed_test_is_not_an_expected_failure(self):
        import runners
        self.write("report.py", """import os, signal, sys
from pathlib import Path
Path(sys.argv[1]).write_text('<testsuite tests="1"><testcase name="test_req_01"><failure message="expected"/></testcase></testsuite>')
os.kill(os.getpid(), signal.SIGTERM)
""")
        self.assertTrue(runners.run(self.project, "python3 report.py {junit}")["error"])

    def test_req_12_config_and_test_command_changes_before_next_step(self):
        self.done()
        text = self.read(PLAN).replace("\n\n### Freigaben",
               "\n| S2 | Next | REQ-01 | Verhalten | nein | | in Arbeit |\n\n### Freigaben")
        self.write(PLAN, text)
        self.run_cli("step", "S2")
        self.write(PLAN, text.replace("Testbefehl: python3", "Testbefehl: /usr/bin/python3"))
        self.run_cli("step", "S2", ok=False)
        self.write(PLAN, text)
        self.write(".aios/config.json", "{}")
        self.run_cli("step", "S2", ok=False)
        self.git("add", "--", ".aios/config.json")
        self.run_cli("step", "S2", ok=False)

    def test_req_16_plain_class_is_not_a_test_case(self):
        self.baseline()
        self.write(TEST, TESTS.replace("unittest.TestCase", "object"))
        self.run_cli("handover", ok=False)
        self.assertIn("| REQ-01 | kein Test gefunden", self.read(REPORT))

    def test_req_16_deleted_tables_and_restoration_appear_in_history(self):
        self.done()
        complete = self.read(PLAN)
        self.write(PLAN, "# Project\n")
        self.commit("manual mode removal")
        self.write(PLAN, complete)
        self.commit("manual restoration")
        self.run_cli("handover", ok=False)
        report = self.read(REPORT)
        for key in ("REQ-01", "DEC-01", "S1"):
            self.assertIn(key + " gelöscht", report)

    def test_req_16_change_to_decision_and_title_visible(self):
        self.done()
        self.write(PLAN, self.read(PLAN).replace("Welche Form?", "Welche Sprache?")
                   .replace("| S1 | Wert |", "| S1 | Format |"))
        self.run_cli("handover", ok=False)
        report = self.read(REPORT)
        self.assertIn("Welche Form?", report)
        self.assertIn("Welche Sprache?", report)
        self.assertIn("Format", report)

    def test_req_12_setup_only_can_start_with_no_test_command_before_first_commit(self):
        self.write("README.md", "doc\n")
        self.commit()
        self.setup_plan(kind="Einrichtung", req="", commands=("", ""))
        self.run_cli("step", "S1")
        self.run_cli("check", CODE)
        self.git("add", "--", ".aios")
        self.run_cli("commit", ok=False)

    def test_req_12_missing_command_in_behavior_step_blocks_writes(self):
        self.baseline(commands=("", ""))
        self.run_cli("step", "S1", ok=False)
        self.run_cli("check", CODE, ok=False)

    def test_req_14_command_cannot_shorten_by_shell_comment(self):
        self.baseline()
        self.write(PLAN, self.read(PLAN).replace(" -k {req_ident}", " -k {req_ident} # && absent"))
        self.red(ok=False)

    def test_req_14_unrelated_or_incomplete_junit_records_cannot_look_green(self):
        import runners
        for xml in ('<testsuite tests="1"><testcase name="x"><unknown/></testcase></testsuite>',
                    '<testsuites tests="1"><testsuite tests="0"/><testcase name="x"/></testsuites>',
                    '<testsuite tests="1"><testcase name="x"/><error message="setup crash"/></testsuite>'):
            with self.subTest(xml=xml):
                self.write("report.py", "import pathlib,sys\npathlib.Path(sys.argv[1]).write_text(" + repr(xml) + ")\n")
                data = runners.run(self.project, "python3 report.py {junit}")
                self.assertTrue(data["error"])


class GitConfiguration(ProjectCase):
    def test_req_13_submodule_missing_worktree_or_empty_gitdir_does_not_count_as_clean(self):
        sub = self.project / "sub"
        sub.mkdir()
        self.git("-C", "sub", "init", "-q")
        self.write("sub/file", "one")
        self.git("-C", "sub", "add", "file")
        self.git("-C", "sub", "commit", "-qm", "first")
        self.git("add", "sub")
        sub.rename(self.root / "parked")
        sub.mkdir()
        self.run_cli("fingerprint", ok=False)

    def test_req_13_global_autocrlf_matches_the_profile_git_add(self):
        config = self.write("global.config", "[core]\n\tautocrlf = input\n")
        config.rename(self.root / "global.config")
        self.env["GIT_CONFIG_GLOBAL"] = str(self.root / "global.config")
        self.write("data.txt", b"one\r\ntwo\r\n")
        output = json.loads(self.run_cli("fingerprint"))
        self.assertTrue(output["warnings"])
        self.commit()
        self.write("data.txt", b"one\ntwo\n")
        self.assertEqual(json.loads(self.run_cli("fingerprint"))["fingerprint"], output["fingerprint"])
