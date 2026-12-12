"""Runner probes using isolated synthetic project trees."""
import os
import sys

from coding_case import ProjectCase
import runners


class RunnerCase(ProjectCase):
    def setUp(self):
        super().setUp()
        self.write("tests/__init__.py", "")

    def run_tests(self, command="python3 -m unittest discover -s tests"):
        return runners.run(self.project, command)

    def test_req_14_junit_container_without_summary_requires_every_suite_to_be_complete(self):
        self.write("write.py", """import sys
from pathlib import Path
Path(sys.argv[1]).write_text(Path("fixture.xml").read_text())
""")
        for contents, valid in (
                ('<testsuite tests="1" failures="0"><testcase name="real"/></testsuite>', True),
                ('<testsuite><testcase name="partial"/></testsuite>', False),
                ('<testsuite tests="1"><testcase name="unknown" status="notrun"/></testsuite>', False),
                ('<testsuite tests="1"><testcase name="unknown" result="suppressed"/></testsuite>', False)):
            self.write("fixture.xml", '<testsuites name="tests">' + contents + '</testsuites>')
            result = self.run_tests("python3 write.py {junit}")
            self.assertEqual(not result["error"], valid, contents)

    def test_req_14_unittest_real_names_and_failure_message(self):
        self.write("tests/test_sample.py", """import unittest
class Sample(unittest.TestCase):
    def test_req_01_real(self):
        self.fail('expected detail')
    def test_req_02_ok(self):
        pass
""")
        result = self.run_tests()
        self.assertEqual(result["tests_run"], 2)
        self.assertEqual(len(result["tests_failed"]), 1)
        self.assertIn("test_req_01_real", result["tests_failed"][0])
        self.assertEqual(result["messages"], ["expected detail"])
        self.assertEqual(result["error"], "")
        self.assertEqual(result["files"][result["tests_failed"][0]], ["tests/test_sample.py"])

    def test_req_14_unittest_dynamic_and_renamed(self):
        self.write("tests/test_dynamic.py", """import unittest
class Sample(unittest.TestCase):
    pass
def make():
    def actual(self): self.fail('dynamic detail')
    return actual
setattr(Sample, 'test_req_03_new_name', make())
""")
        result = self.run_tests("python3 -m unittest discover -s tests -k req_03")
        self.assertEqual(result["tests_run"], 1)
        self.assertIn("test_req_03_new_name", result["names"][0])
        self.assertEqual(result["messages"], ["dynamic detail"])

    def test_req_14_unittest_skips_and_subtests(self):
        self.write("tests/test_sub.py", """import unittest
class Sample(unittest.TestCase):
    @unittest.skip('skip')
    def test_req_04_skip(self): pass
    def test_req_04_sub(self):
        for n in (1, 2):
            with self.subTest(n=n): self.assertEqual(n, 0, 'sub detail')
""")
        result = self.run_tests()
        self.assertEqual(result["tests_run"], 1)
        self.assertEqual(len(result["tests_failed"]), 2)
        self.assertEqual(len(result["messages"]), 2)
        self.assertNotIn("skip", " ".join(result["names"]))

    def test_req_14_discovery_import_failure_is_error(self):
        self.write("tests/test_bad.py", "raise RuntimeError('probe before tests')\n")
        result = self.run_tests()
        self.assertNotEqual(result["error"], "")
        self.assertEqual(result["tests_run"], 0)

    def test_req_14_empty_suite_is_error(self):
        result = self.run_tests()
        self.assertNotEqual(result["error"], "")

    def test_req_14_isolated_environment(self):
        self.write("tests/test_env.py", """import os, unittest
class Sample(unittest.TestCase):
    def test_req_05_env(self):
        self.assertNotIn('AIOS_SECRET_SENTINEL', os.environ)
        self.assertEqual(os.environ.get('GIT_CONFIG_GLOBAL'), os.devnull)
        self.assertNotIn('PYTHONPATH', os.environ)
""")
        os.environ["AIOS_SECRET_SENTINEL"] = "private"
        try:
            result = self.run_tests()
        finally:
            del os.environ["AIOS_SECRET_SENTINEL"]
        self.assertEqual(result["error"], "")
        self.assertEqual(result["exit_code"], 0)

    def test_req_14_junit_complete_failure_and_comment_not_test(self):
        self.write("tests/test_report.py", "# req_09_comment\n")
        self.write("emit.py", """import sys
from pathlib import Path
Path(sys.argv[1]).write_text('''<testsuite tests="2" failures="1" errors="0" skipped="0"><testcase classname="pkg.C" name="test_req_01_real" file="tests/test_report.py"><failure message="expected detail">source line</failure></testcase><testcase classname="pkg.C" name="test_req_02_ok" file="tests/test_report.py"/></testsuite>''')
sys.exit(1)
""")
        result = self.run_tests(f"{sys.executable} emit.py {{junit}}")
        self.assertEqual(result["tests_run"], 2)
        self.assertEqual(result["messages"], ["expected detail"])
        self.assertEqual(result["error"], "")
        self.assertNotIn("req_09_comment", " ".join(result["names"]))

    def test_req_14_junit_invalid_counts_and_exit_conflict(self):
        self.write("emit.py", """import sys
from pathlib import Path
Path(sys.argv[1]).write_text('<testsuite tests="2" failures="0"><testcase name="a"/></testsuite>')
""")
        self.assertNotEqual(self.run_tests(f"{sys.executable} emit.py {{junit}}")['error'], '')

    def test_req_14_composed_red_runs_all_then_aborted_part_errors(self):
        self.write("emit.py", """import sys
from pathlib import Path
mode, report = sys.argv[1:]
if mode != 'abort':
    Path(report).write_text('<testsuite tests="1" failures="1"><testcase name="test_req_01"><failure message="expected"/></testcase></testsuite>')
    sys.exit(1)
sys.exit(2)
""")
        command = f"{sys.executable} emit.py red {{junit}} && {sys.executable} emit.py abort {{junit}}"
        result = self.run_tests(command)
        self.assertEqual(result["tests_run"], 1)
        self.assertEqual(len(result["tests_failed"]), 1)
        self.assertNotEqual(result["error"], "")

    def test_req_14_junit_rejects_entity_and_missing_name(self):
        self.write("emit.py", """import sys
from pathlib import Path
Path(sys.argv[1]).write_text('<!DOCTYPE x [<!ENTITY x "danger">]><testsuite tests="1"><testcase name="&x;"/></testsuite>')
""")
        self.assertNotEqual(self.run_tests(f"{sys.executable} emit.py {{junit}}")['error'], '')

    def test_req_14_junit_red_still_runs_following_green_part(self):
        self.write("emit.py", """import sys
from pathlib import Path
mode, report, marker = sys.argv[1:]
Path(marker).write_text(mode)
if mode == 'red':
    Path(report).write_text('<testsuite tests="1" failures="1"><testcase name="test_req_01"><failure message="expected"/></testcase></testsuite>')
    sys.exit(1)
Path(report).write_text('<testsuite tests="1" failures="0"><testcase name="test_req_02"/></testsuite>')
""")
        command = f"{sys.executable} emit.py red {{junit}} first.txt && {sys.executable} emit.py green {{junit}} second.txt"
        result = self.run_tests(command)
        self.assertEqual(self.read("second.txt"), "green")
        self.assertEqual(result["tests_run"], 2)
        self.assertEqual(result["error"], "")
        self.assertEqual(result["messages"], ["expected"])

    def test_req_14_junit_exit_conflict(self):
        self.write("emit.py", """import sys
from pathlib import Path
Path(sys.argv[1]).write_text('<testsuite tests="1" failures="1"><testcase name="test_req_01"><failure message="expected"/></testcase></testsuite>')
""")
        self.assertNotEqual(self.run_tests(f"{sys.executable} emit.py {{junit}}")['error'], '')

    def test_req_14_only_skipped_tests_are_not_counted(self):
        self.write("tests/test_skip.py", """import unittest
class Sample(unittest.TestCase):
    @unittest.skip('skip')
    def test_req_01_skip(self): pass
""")
        result = self.run_tests()
        self.assertEqual(result["tests_run"], 0)
        self.assertNotEqual(result["error"], "")

    def test_req_14_junit_missing_name(self):
        self.write("emit.py", """import sys
from pathlib import Path
Path(sys.argv[1]).write_text('<testsuite tests="1"><testcase/></testsuite>')
""")
        self.assertNotEqual(self.run_tests(f"{sys.executable} emit.py {{junit}}")['error'], '')

    def test_req_14_unittest_discovery_without_package_marker(self):
        (self.project / "tests/__init__.py").unlink()
        self.write("tests/test_plain.py", """import unittest
class Sample(unittest.TestCase):
    def test_req_06_plain(self): pass
""")
        result = self.run_tests()
        self.assertEqual(result["tests_run"], 1)
        self.assertEqual(result["error"], "")

    def test_req_14_junit_root_summary_conflict(self):
        self.write("emit.py", """import sys
from pathlib import Path
Path(sys.argv[1]).write_text('<testsuites tests="2"><testsuite tests="1"><testcase name="test_req_01"/></testsuite></testsuites>')
""")
        self.assertNotEqual(self.run_tests(f"{sys.executable} emit.py {{junit}}")['error'], '')

    def test_req_14_unittest_req_in_class_or_file_does_not_count_as_name(self):
        self.write("tests/test_req_99_file.py", """import unittest
class Req_98_Class(unittest.TestCase):
    def test_plain(self): pass
""")
        result = self.run_tests()
        self.assertEqual(result["names"], ["test_plain"])
        self.assertEqual(result["files"]["test_plain"], ["tests/test_req_99_file.py"])

    def test_req_14_junit_classname_does_not_count_as_name(self):
        self.write("emit.py", """import sys
from pathlib import Path
Path(sys.argv[1]).write_text('<testsuite tests="1"><testcase classname="req_99_Class" name="test_plain"/></testsuite>')
""")
        result = self.run_tests(f"{sys.executable} emit.py {{junit}}")
        self.assertEqual(result["names"], ["test_plain"])

    def test_req_14_unittest_setup_class_abort_is_error_with_other_test(self):
        self.write("tests/test_setup.py", """import unittest
class A(unittest.TestCase):
    def test_req_01_ok(self): pass
class B(unittest.TestCase):
    @classmethod
    def setUpClass(cls): raise RuntimeError('class abort')
    def test_req_02_never(self): pass
""")
        result = self.run_tests()
        self.assertEqual(result["tests_run"], 1)
        self.assertNotEqual(result["error"], "")

    def test_req_14_unittest_unexpected_success_is_failure(self):
        self.write("tests/test_unexpected.py", """import unittest
class A(unittest.TestCase):
    @unittest.expectedFailure
    def test_req_01_now_works(self): pass
""")
        result = self.run_tests()
        self.assertEqual(result["tests_run"], 1)
        self.assertEqual(result["tests_failed"], ["test_req_01_now_works"])
        self.assertEqual(result["error"], "")
        self.assertNotEqual(result["exit_code"], 0)

    def test_req_14_second_part_abort_exit_code_is_kept(self):
        self.write("emit.py", """import sys
from pathlib import Path
if sys.argv[1] == 'ok':
    Path(sys.argv[2]).write_text('<testsuite tests="1"><testcase name="test_req_01"/></testsuite>')
else: sys.exit(7)
""")
        result = self.run_tests(f"{sys.executable} emit.py ok {{junit}} && {sys.executable} emit.py abort {{junit}}")
        self.assertEqual(result["exit_code"], 7)
        self.assertNotEqual(result["error"], "")

    def test_req_14_unittest_failfast_is_error(self):
        self.write("tests/test_fast.py", """import unittest
class A(unittest.TestCase):
    def test_req_01_fail(self): self.fail('expected')
    def test_req_02_never(self): pass
def load_tests(loader, tests, pattern):
    class FastSuite(unittest.TestSuite):
        def run(self, result, debug=False):
            result.failfast = True
            return super().run(result, debug)
    return FastSuite(tests)
""")
        result = self.run_tests()
        self.assertEqual(result["tests_run"], 1)
        self.assertNotEqual(result["error"], "")

    def test_req_14_same_test_name_keeps_files_from_multiple_parts(self):
        self.write("tests/one.py", "")
        self.write("tests/two.py", "")
        self.write("emit.py", """import sys
from pathlib import Path
filename, report = sys.argv[1:]
Path(report).write_text('<testsuite tests="1"><testcase name="test_req_01_same" file="tests/' + filename + '"/></testsuite>')
""")
        command = f"{sys.executable} emit.py one.py {{junit}} && {sys.executable} emit.py two.py {{junit}}"
        result = self.run_tests(command)
        self.assertEqual(result["files"]["test_req_01_same"], ["tests/one.py", "tests/two.py"])

    def test_req_14_subtest_parameter_does_not_add_requirement_name(self):
        self.write("tests/test_parameter.py", """import unittest
class A(unittest.TestCase):
    def test_plain(self):
        with self.subTest(req_99='only a parameter'):
            self.fail('expected')
""")
        result = self.run_tests()
        self.assertEqual(result["names"], ["test_plain"])
        self.assertEqual(result["tests_failed"], ["test_plain"])
